"""A bounded, machine-only round trip through the queue, Blob, FFmpeg and ZIP.

The two short, public tones fit in one worker invocation. Persist the intent,
lease, private artifacts and result, without creating account history or
writing per-second progress for a browser that does not exist.
"""
import asyncio
import os
from pathlib import Path
import tempfile
import time
import uuid

from . import batches
from .auth import CANONICAL_ORIGIN
from .batch_store import DEPLOYMENT, batch_path
from .batch_worker import BatchGuard, budget, file_digest, pack, prepare_download, update_owned
from .resources import MiB, ResourcePolicy, register_workspace, release_workspace
from .security import AudioError

TONE = CANONICAL_ORIGIN + '/canary.wav'
SOURCES = (TONE, TONE + '?onda-batch-canary=2')
TTL = 900
# Admission + intent + lease + two MP3s + ZIP + receipt + GC budget release,
# plus the two writes of the independent queue probe. Never bill a user slot.
RESERVATION = 10


async def enqueue(store, owner, deployment):
    if not DEPLOYMENT.fullmatch(deployment or '') or not batches.enabled():
        raise AudioError('A fila não está configurada.', 'batch_not_configured', 503)
    batch, generation = uuid.uuid4().hex, uuid.uuid4().hex
    created = time.time()
    expires = created + TTL
    value = {
        'schema': 1, 'id': batch, 'owner': owner, 'generation': generation,
        'canaryDeployment': deployment, 'status': 'queued', 'cursor': 0,
        'created': created, 'expires': expires, 'lease': None, 'file': None,
        'items': [{'status': 'queued', 'media_type': 'audio', 'format': 'mp3',
                   'title': f'Onda {i + 1}'} for i in range(len(SOURCES))],
        'artifacts': [],
    }
    # The cleanup message must be durable even if a later write is interrupted.
    try:
        await batches.schedule_cleanup(owner, batch, TTL, generation=generation)
        await asyncio.to_thread(budget, store, owner + ':' + batch, 2 * MiB, expires,
                                operations=RESERVATION, canary=True)
        await asyncio.to_thread(store.write, batch_path(owner, batch), value)
        await batches.dispatch(owner, batch, 0, generation=generation)
    except AudioError:
        raise
    except Exception:
        raise AudioError('A fila não aceitou o teste.', 'queue_unavailable', 503) from None
    return value


def consume(store, intent):
    """One native delivery, fenced by deployment, generation and a private lease."""
    from .index import DownloadInput

    if intent['canaryDeployment'] != os.environ.get('VERCEL_DEPLOYMENT_ID'):
        return
    owner, batch = intent['owner'], intent['id']
    token = uuid.uuid4().hex
    paths = [batch_path(owner, batch, f'media_{token}_{i}.bin') for i in range(len(SOURCES))]
    paths.append(batch_path(owner, batch, f'zip_{token}.zip'))

    def claim(row):
        if (not row or row.get('generation') != intent['generation']
                or row.get('canaryDeployment') != intent['canaryDeployment']
                or row['status'] != 'queued' or row['expires'] <= time.time()):
            return None
        row.update(status='running', lease={'token': token, 'until': time.time() + 240},
                   artifacts=paths)
        return row

    value = store.mutate(batch_path(owner, batch), claim)
    if not value or (value.get('lease') or {}).get('token') != token:
        return
    policy = ResourcePolicy.from_environment()
    with tempfile.TemporaryDirectory(prefix='onda-canary-') as temp:
        root = Path(temp)
        guard = BatchGuard(store, owner, batch, token, seconds=150, maximum_bytes=2 * MiB,
                           resource_policy=policy, workspace=root)
        register_workspace(root)
        try:
            total = 0
            for i, url in enumerate(SOURCES):
                guard.check()
                directory = root / str(i)
                directory.mkdir()
                data = DownloadInput(url=url, media_type='audio', format='mp3', quality='128',
                                     trim_start=0.2, trim_end=0.8)
                target, _ = prepare_download(url, directory, data.format, data.quality, guard,
                                             settings=data.settings(), session=data.session_options())
                total += target.stat().st_size
                if total > MiB:
                    raise AudioError('Áudio de teste muito grande.', 'batch_canary_invalid', 413)
                artifact = store.put_file(paths[i], target, check=guard.check)
                artifact['sha256'] = file_digest(target, guard.check)
                value['items'][i].update(status='ready', result=artifact, size=artifact['size'])
            target = pack(store, value, guard, root)
            if target.stat().st_size > MiB:
                raise AudioError('ZIP de teste muito grande.', 'batch_canary_invalid', 413)
            package = store.put_file(paths[-1], target, mime='application/zip', check=guard.check)
            package.update(sha256=file_digest(target, guard.check), name='Onda.zip')
            value.update(status='ready', cursor=len(SOURCES), file=package)
        except Exception as error:
            value['status'] = 'failed'
            value['code'] = error.code if isinstance(error, AudioError) else 'batch_processing_failed'
        finally:
            guard.abort()
            release_workspace(root)
    value['lease'] = None
    update_owned(store, owner, batch, token, lambda row: value)
