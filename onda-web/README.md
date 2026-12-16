# Onda · áudio e vídeo por link

Site em português publicado em **https://ondaittoux.online**, também acessível por **https://www.ondaittoux.online** e **https://onda-audio.vercel.app**, com extração por link usando yt-dlp, FFmpeg e Deno na Vercel. Exige uma conta Clerk para usar o estúdio e suas APIs. Não usa API paga de extração. O uso gratuito depende das cotas do plano Vercel Hobby; tráfego e processamento têm limites.

## Interface e player

A interface prioriza o link e o botão de download, com instruções curtas. Corte e ajustes, cookies, versões, agenda de atualização, gráficos e medições técnicas ficam em seções expansíveis. Estimativas aparecem depois da análise; alertas, falhas e recuperações pendentes continuam visíveis. A navegação segue a mesma ordem visual e de teclado e abre cada aba no topo. No celular, o histórico de desempenho usa cartões com rótulos, mantendo a tabela no computador.

O estúdio mantém a identidade azul e a logo fornecida, com sete abas: download, biblioteca, compatibilidade, desempenho, personalização, créditos e ajuda. A ordem do formulário é player, link, botão de download, seleção de áudio/vídeo e ajustes. O player começa oculto e entra com uma animação suave de ondas quando há uma prévia compatível. Fontes sem suporte ou com erro de mídia escondem o player e exibem o aviso junto ao link. Links reconhecidos podem usar incorporações oficiais de YouTube, TikTok, Vimeo, Dailymotion, Twitch, Facebook, Instagram e Bilibili. Outros links podem oferecer reprodução direta de mídia progressiva compatível com o navegador, com vídeo e áudio ou somente áudio.

Uma plataforma pode impedir incorporações, exigir uma sessão ou fornecer apenas faixas separadas/protegidas. Nesses casos, o site explica a indisponibilidade e mantém um link para a fonte. O catálogo de extratores não garante reprodução ou download de todos os conteúdos. Reprodução e download são operações distintas: um player oficial pode funcionar mesmo quando o servidor de extração está bloqueado. Prévia automática não envia os cookies opcionais do formulário; a tentativa explícita pode utilizá-los apenas durante aquela requisição. URLs extraídas de reprodução não ficam no histórico nem nas preferências.

A personalização oferece azul, ciano ou violeta, tema escuro/claro/do sistema, densidade, animações e abertura. Preferências, estado dos sons, abertura já vista, rascunho do formulário e os cinco links recentes são sincronizados automaticamente com a conta em Vercel Blob privado. O cache local usa um espaço separado por conta e preserva alterações pendentes; revisões e ETags impedem sobrescritas entre dispositivos. Dados anônimos anteriores não são importados automaticamente. A interface informa quando uma alteração ainda não foi salva na conta. Cookies de sessão ficam fora desses dados. O ícone e o texto do botão de som refletem o estado ligado/desligado. Movimento reduzido e economia de dados são respeitados.

A abertura fornecida tem 30 segundos, em H.264/AAC, com enquadramento quadrado completo e versões de 720 px para computador e 480 px para celular. O player ocupa a tela inteira no PC, celular e orientação horizontal, preservando a imagem com `object-fit: contain` e controles sobrepostos. Começa sem som, permite pular por botão ou Escape e aparece na primeira visita, conforme a preferência. Falha de carregamento libera a interface. O vídeo é pausado e descarregado ao sair da abertura ou iniciar uma operação. **Rever abertura** e as frases de apresentação ficam somente na ajuda.

A aba de créditos apresenta **Richard Ittou**, com a foto fornecida em preto e branco e ondas azuis animadas, além do [Instagram do criador](https://www.instagram.com/richard.ittou?stkn=c210bHhzdzJwcWg1).

## Login e dados da conta

A aplicação vinculada é `app_3KOHNQeDj1Txbu9tWmOsV6X8bUl`. O Clerk CLI autenticou e vinculou o projeto; a detecção automática não reconheceu FastAPI, então a integração segue os quickstarts oficiais de JavaScript e Python. O navegador carrega `@clerk/clerk-js` 6 e `@clerk/ui` 1 pelo Frontend API desta aplicação, com tradução oficial para português. O servidor usa `clerk-backend-api`, verifica assinatura, validade, emissor, sessão e origem autorizada e determina a conta pelo token, sem aceitar um identificador de usuário no corpo.

Somente a configuração pública de login e o health check são públicos. As operações do estúdio exigem `Authorization: Bearer <token de sessão>`. A aplicação inicia depois da verificação da sessão e da leitura dos dados da conta. Logout ou troca de usuário encerra requisições, mídias e dados ativos. Cookies fornecidos para plataformas externas e URLs temporárias do player não são sincronizados. Os arquivos de mídia baixados continuam no dispositivo, enquanto a conta guarda os links e ajustes.

A configuração inicial usa a instância **de desenvolvimento** escolhida pelo proprietário. A instância de produção do Clerk requer domínio próprio e DNS; chaves de desenvolvimento exibem essa condição no componente de acesso e têm limites específicos do Clerk. Não confunda uma publicação na Vercel com a ativação de uma instância de produção no Clerk.

Variáveis do servidor: `CLERK_SECRET_KEY`, `CLERK_PUBLISHABLE_KEY`, `CLERK_ALLOWED_ORIGINS`, `BLOB_READ_WRITE_TOKEN` e `ONDA_ACCOUNT_BLOB_STORE_ID`. O CI conserva as três origens públicas verificadas na configuração do Clerk, sem autorizar hosts por wildcard. Não coloque a chave secreta em JavaScript. O armazenamento é privado, com documentos de até 32 KB por conta, escrita condicional e erros de sincronização explícitos. No plano gratuito Blob Hobby há cotas de armazenamento e operações; exceder a cota pode deixar as mudanças pendentes, sem declarar uma gravação falsa.

Quando o arquivo está pronto, o botão vermelho de salvar aparece centralizado com fundo desfocado. Ao acioná-lo, a interface volta ao normal. O navegador inicia o download e controla o salvamento; não existe confirmação de conclusão da gravação no dispositivo. Escape fecha o destaque e permite reabri-lo.

## Extração e formatos

Áudio: **MP3, M4A, WAV, FLAC, OGG, OPUS, AAC e AIFF**. Vídeo: **MP4, WebM, MKV e MOV**. O backend utiliza o catálogo explícito dos extratores yt-dlp e links diretos de áudio/vídeo. Autenticação, região, DRM, mudanças da plataforma e bloqueios de IP continuam se aplicando. Playlists e transmissões ao vivo são rejeitadas.

Testes anteriores na Vercel confirmaram extração de TikTok e conversão de fontes diretas. O YouTube público usado como canário foi bloqueado pelo IP da Vercel; APIs públicas gratuitas pesquisadas também não forneceram áudio. Nenhuma API paga foi adicionada. Cookies opcionais não garantem a remoção desse bloqueio.

Limites de processamento:

- Áudio e vídeo: sem rejeição por duração e sem truncamento automático. Fontes finitas sem duração conhecida também são aceitas, até o fim do arquivo.
- Vídeo: origem e saída de até 4K (2160p), em horizontal até 3840×2160 e em vertical até 2160×3840, com saída de até 30 fps. Também é possível escolher 1440p (QHD).
- Os limites fixos de 128/100 MiB foram removidos. A rota da Vercel usa um orçamento conservador de 448 MiB para arquivos coexistentes e verifica o espaço livre real; entrada e saída têm tetos nominais de 1 GiB, condicionados a esse espaço. Um worker persistente opcional permite até 4 GiB de entrada/saída e 8 GiB de área de trabalho. [Configuração do worker](docs/WORKER.md).
- Prazo de trabalho: 240 segundos; prazo absoluto incluindo entrega: 290 segundos; espera do cliente: 315 segundos; Function: 300 segundos.
- Duas tarefas concorrentes por instância e uma por conta; consultas de metadados usam quatro slots separados. Fragmentos HLS/DASH podem ser transferidos com até quatro trabalhadores, compartilhando o mesmo orçamento de bytes e cancelamento.

A resolução nunca amplia a fonte. Fontes acima de 4K são recusadas; extratores podem escolher uma versão menor quando disponível. Downloads em 1440p e 2160p precisam de uma fonte nessa resolução e dependem do espaço disponível e de 240 segundos de processamento na rota Vercel; o serviço não promete converter arquivos 4K de qualquer tamanho. Faixas separadas de vídeo e áudio são baixadas em paralelo, com sessões isoladas e o mesmo limite agregado de bytes, e unidas localmente. A transferência HTTP nativa usa uma resposta integral por faixa, evitando conexões sequenciais e retomadas sem confirmação da identidade do arquivo. HLS e DASH mantêm até quatro fragmentos paralelos. FFmpeg recebe somente arquivos locais. Faixas compatíveis são copiadas para o contêiner de saída sem recodificação quando atendem aos ajustes escolhidos, preservando os pacotes e reduzindo o processamento. MP4 preserva H.264, HEVC, AV1 e VP9 compatíveis; MOV preserva H.264 e HEVC; WebM preserva VP8, VP9 e AV1. Também são preservadas fontes 4:2:0 de 10 bits quando compatíveis. A compatibilidade de reprodução depende do codec aceito pelo player do dispositivo. Quando uma conversão é necessária, o FFmpeg usa até dois workers, respeitando a cota de CPU detectada. Cortes precisos, normalização, mudanças de bitrate, rotação, resolução e codecs incompatíveis usam conversão. Áudio sem perda compatível preserva os samples originais; outras conversões sem perda geram estéreo 44,1 kHz/16 bits. Converter uma fonte comprimida não recupera dados perdidos. O limite por instância não substitui um limitador distribuído em instalações com tráfego elevado. A aceitação sem limite por duração não elimina os limites de tamanho e prazo da hospedagem.

## Ferramentas de mídia

- **Corte por tempo:** início e fim em segundos ou `mm:ss`/`hh:mm:ss`, dentro da duração da mídia, inclusive posições após uma hora.
- **Limpeza de metadados:** ligada por padrão; remove tags pessoais/de autoria, localização, capas/anexos e capítulos. Subtítulos não são incluídos. Campos técnicos gerados pelo contêiner/codificador podem permanecer. Textos e imagens presentes no conteúdo não são alterados.
- **Normalização:** filtro de volume com alvo de −16 LUFS, em uma passagem, quando solicitado. O resultado depende da fonte.
- **Vídeo sem áudio:** remove a faixa sonora; fontes silenciosas também são aceitas.
- **Resolução:** original limitada a 4K, 2160p (4K), 1440p (QHD), 1080p, 720p, 480p ou 360p. Em vertical, o lado curto define esses níveis; em horizontal, a altura. Proporção e orientação são preservadas.

Quando há recodificação, MP4, MKV e MOV usam H.264/AAC; WebM usa VP9/Opus. O caminho rápido pode preservar outros codecs compatíveis da origem. MKV/MOV podem exigir um reprodutor externo ao navegador, mesmo quando o arquivo é válido para salvar.

## Recuperação automática de downloads

O motor recupera falhas transitórias sem redefinir o prazo de 240 segundos nem o orçamento configurado de transferência acumulada. Até três tentativas podem reextrair URLs assinadas expiradas ou selecionar outra faixa nativa do mesmo conteúdo. A seleção prioriza a resolução e a compatibilidade solicitadas; se a fonte disponível for menor, a resposta informa a resolução real. O fallback YouTube usa os clientes padrão e `web_safari` somente depois de uma falha recuperável, conforme o [guia oficial de PO Token](https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide).

Arquivos diretos retomam com `Range` e `If-Range` somente quando ETag forte ou Last-Modified comprovadamente forte, URL, tamanho e intervalo confirmam a mesma representação. Para Last-Modified, a resposta precisa fornecer Date pelo menos 60 segundos posterior e não conter ETag; datas sem essa confirmação e ETags fracos exigem reinício. Caso a origem devolva um arquivo novo ou ignore a retomada, o parcial é descartado. As faixas HTTP extraídas de plataformas reiniciam em uma pasta isolada depois de uma interrupção; não reutilizam a retomada aproximada do HttpFD. Os bytes já consumidos continuam no orçamento. Conteúdo HTML, arquivos incompletos e fragmentos ausentes não são enviados como sucesso. Os protocolos continuam passando pelo transporte público validado; FFmpeg recebe apenas arquivos locais.

Se um contêiner rejeitar a cópia de uma faixa compatível, há uma tentativa de conversão com o mesmo arquivo local, sem baixá-lo novamente. Uma ocupação breve dos workers também é retentada antes de iniciar o processamento. A interface informa a recuperação bem-sucedida e mostra a resolução real junto ao botão de salvar. `/api/health` divulga a disponibilidade desse mecanismo.

Isso não garante qualquer download: login exigido pela origem, DRM, conteúdo removido, bloqueios de IP e limites reais permanecem impedimentos. A pesquisa não encontrou uma API pública gratuita universal autorizada: [Cobalt documenta que não há API hospedada pública disponível](https://github.com/imputnet/cobalt/blob/main/api/README.md), e instâncias públicas Piped/Invidious não forneceram streams utilizáveis nos testes. Não foram adicionados proxies públicos, serviços pagos ou envio de cookies para terceiros.

## Progresso, tamanho e validade da sessão

Os erros agora oferecem ações pelo código da falha: renovar cookies próprios, informar senha do vídeo, testar acesso, revisar formato/qualidade, selecionar um trecho ou revisar o link. Falhas temporárias oferecem uma tentativa manual com intervalo; restrições de acesso/DRM não oferecem repetição automática nem alternativas para contornar a proteção. Editar o formulário ou sair da conta invalida os botões anteriores.

O motor registra tempo monotônico acumulado em extração, transferência da fonte, conversão/ajustes e envio pelo servidor, incluindo tentativas repetidas sem contar duas vezes faixas paralelas. Os números chegam pelos eventos e ficam no histórico privado; registros antigos sem essa medição continuam válidos e mostram “Não medido”. A recepção no dispositivo é cronometrada separadamente pelo navegador e exibida após os dados reais chegarem. Esses tempos refletem as etapas reportadas, não uso de CPU; fila, verificação e outras esperas podem fazer o total diferir da soma.

A interface mostra extração, transferência da origem, conversão e entrega ao dispositivo usando eventos da requisição real. Arquivos preparados são recebidos em blocos e gravados em OPFS quando o navegador oferece suporte. O modo sem disco limita a memória a 100 MiB; navegadores sem OPFS devem usar o link direto do worker para arquivos maiores. O botão vermelho salva por File System Access quando disponível, com escrita em streaming; links convencionais continuam compatíveis. Links e arquivos temporários são isolados por conta e descartados após erro, cancelamento, troca de conta ou nova operação. Uma tarefa persistente pode ser acompanhada novamente pela conta após recarregar o site. Bytes, taxa de transferência e tempo de mídia processado são exibidos somente quando medidos; etapas sem um total conhecido permanecem indeterminadas. A entrega verifica tamanho, mensagem de conclusão e fim da conexão antes de liberar o botão de salvar. O servidor mantém a mesma autenticação, orçamento de bytes, prazo e limite de workers; cancelamento interrompe o processamento e limpa arquivos temporários.

“Analisar link” usa duração, taxas de bits, dimensões e tamanhos fornecidos pela origem para comparar qualidades e considerar cortes. As faixas de tamanho são aproximadas; o arquivo final depende dos codecs e ajustes. A fonte não é ampliada, e dados insuficientes não viram uma estimativa inventada. O tamanho conhecido da origem é identificado separadamente do tamanho final. Avisos ajudam a reconhecer uma saída próxima do orçamento temporário da rota atual.

A Central de Cookies mostra plataforma, próxima expiração, registros expirados e última validação de formato/escopo, sem nomes ou valores dos cookies. Lembretes de renovação aparecem quando a próxima expiração está em até 48 horas. Uma sessão pode ser encerrada pela plataforma antes dessa data. A última validação é vinculada ao conteúdo por SHA-256 e guardada apenas como metadados no cofre AES-GCM da própria conta; editar ou remover o conteúdo invalida essa informação. Ela não comprova que o provedor aceitará o login ou o download.

## Aplicativo instalável e acessibilidade

O manifesto permite instalar o Onda em navegadores compatíveis; a Ajuda oferece o botão nativo quando o navegador disponibiliza a instalação e instruções para iPhone/iPad. O ícone usa a logo original em PNG de 512 px. Entrar na conta e preparar arquivos continuam exigindo internet; offline há uma tela própria com opção de reconectar.

O service worker pré-carrega apenas os arquivos públicos da interface, com hashes SHA-256 verificados e uma versão derivada dos arquivos reais em cada build. Não armazena respostas de API, autenticação, cookies, URLs temporárias, arquivos baixados, abertura em vídeo ou serviços externos. Uma instalação interrompida/mista preserva o cache aprovado anterior. Atualizações ficam visíveis e dependem de confirmação; a interface bloqueia a ativação enquanto houver operação ativa ou arquivo pronto não salvo e sincroniza alterações da conta antes de recarregar. Outras abas não são recarregadas automaticamente.

A interface tem alvos de toque maiores, textos legíveis, foco visível, contraste revisto nos temas/cores, atalhos de teclado e estados acessíveis. O andamento indeterminado mantém a semântica de barra de progresso sem uma porcentagem fictícia; os anúncios falam das mudanças de etapa e de erros, sem anunciar cada pacote transferido. O CI de navegadores usa Axe 4.11.0 para regressões de WCAG A/AA. Testes automatizados e emulação de telas complementam, mas não substituem, uso com leitores de tela e aparelhos físicos.

## Central de Compatibilidade e AutoCura 3.0

A Central mostra as versões reais de yt-dlp, FFmpeg e Deno, extratores e limites. O teste manual permite selecionar qualquer extrator disponível ou mídia direta e inserir um link apropriado. Ele verifica **acesso aos metadados**, sem comprovar download completo, conversão ou autorização de direitos. O provedor escolhido é validado antes de acessar a fonte.

O painel mostra a última execução e seu link oficial, versões confirmadas dos componentes, mudanças entre publicações comprovadas, testes aprovados/bloqueados/falhos, recuperações pendentes e quarentena. Consultas indisponíveis e relatórios antigos são identificados sem declarar sucesso. A manutenção consulta evidências reais do GitHub e o relatório da execução. A existência de um workflow, um snapshot de build ou um secret não basta para declarar o AutoCura ativo: é necessária uma execução real bem-sucedida com o relatório correspondente. Consultas têm cache de cinco minutos e não iniciam atualizações a partir do navegador.

O AutoCura usa deploys imutáveis da Vercel, com `scripts/autocura.py` e o workflow `.github/workflows/onda-autocura.yml` na raiz do repositório.

1. Pesquisa atualizações dos componentes principais, incluindo yt-dlp, FFmpeg e Deno, e resolve as versões compatíveis de todas as dependências indiretas. Cada pacote é verificado e fixado por versão e SHA-256 antes de ser executado. A verificação diária também identifica atualizações compatíveis das dependências indiretas quando os componentes principais permanecem na mesma versão.
2. Constrói uma versão candidata completa sem trocar o domínio ativo.
3. Verifica ferramentas, canários YouTube e conversões de fontes próprias, cobrindo oito formatos de áudio, quatro de vídeo, corte, silêncio, normalização e remoção de metadados. A candidata também deve entregar o canário MP3 pelo protocolo com progresso, com etapas reais, tamanho exato e conclusão válida.
4. Transfere `onda-audio.vercel.app` e os espelhos `ondaittoux.online` / `www.ondaittoux.online` para o candidato aprovado e confirma a identidade da versão em cada endereço. Os domínios precisam pertencer ao projeto e compartilhar a mesma versão anterior antes da promoção; uma falha após a ativação restaura essa versão nos três endereços. O conjunto de domínios fica registrado no journal para a recuperação não depender de uma configuração posterior.
5. Persiste relatórios, estado, versões em quarentena e recuperação de uma promoção ou rollback manual interrompido no repositório e nos artefatos do workflow. O rollback manual também exige um journal durável antes de mudar domínios; sua recuperação conclui a operação uma vez, sem colocar a versão anterior em quarentena. Se o domínio já foi restaurado, conclui a recuperação sem repetir o rollback. Se outra publicação já assumiu o domínio, preserva essa publicação e registra a necessidade de revisar o journal, em vez de restaurar uma versão antiga sobre ela.

O workflow usa uma política de referência para o YouTube: um bloqueio de IP já existente e idêntico permanece registrado como bloqueado e pode permitir as demais atualizações verificadas. Um novo bloqueio, regressão de extração ou falha dos testes de conversão impede a promoção. O script isolado mantém a política estrita como padrão. A quarentena não confunde automaticamente todo erro de rede com uma versão incompatível.

### Configuração no GitHub

Repositório previsto: **https://github.com/RichardXLR/BraXYTDown**. O projeto desktop existente deve ser preservado. Publique os arquivos deste site em **`onda-web/`** e copie o modelo de workflow para **`.github/workflows/onda-autocura.yml` na raiz do repositório**. O modelo executa os comandos dentro de `onda-web/`; o workflow interno serve como modelo e não é descoberto pelo GitHub nessa subpasta.

Configure os secrets **`CLERK_SECRET_KEY`**, **`CLERK_PUBLISHABLE_KEY`**, **`CLERK_AUTOCURA_MACHINE_SECRET_KEY`** e as variables **`CLERK_AUTOCURA_SOURCE_MACHINE_ID`** / **`CLERK_AUTOCURA_TARGET_MACHINE_ID`**. O AutoCura usa uma identidade Clerk de máquina com tokens curtos, limitada aos canários próprios e metadados dos dois canários YouTube; ela não acessa contas. O workflow sincroniza a configuração do servidor somente após aprovar os testes e também exige a recusa de downloads anônimos. Configure o secret **`VERCEL_TOKEN`**, com acesso ao projeto Vercel, e permita escrita de conteúdo pelo `GITHUB_TOKEN` do workflow. O estado ativo depende de uma execução real bem-sucedida e de seu relatório persistido, além da configuração desse secret. A Central de Compatibilidade consulta essa evidência diretamente no GitHub.

O modelo já inclui os identificadores públicos do projeto e da equipe. Para outro projeto, substitua-os ou defina `VERCEL_PROJECT_ID`, `VERCEL_TEAM_ID` e `VERCEL_ORG_ID` como variables. Se a proteção do deploy exigir, configure também o secret `VERCEL_AUTOMATION_BYPASS_SECRET`. Os canários próprios `/canary.wav` e `/canary.mp4` são CC0 e usados por padrão; URLs públicas alternativas podem ser definidas em `AUTOCURA_AUDIO_CANARY_URL` e `AUTOCURA_VIDEO_CANARY_URL`. Para testar um download YouTube real, configure `AUTOCURA_YOUTUBE_AUDIO_CANARY_URL` com um vídeo curto próprio ou licenciado.

O **Onda AutoCura 3.0** roda quando o código da manutenção ou seus workflows mudam na `main`. A lista de caminhos em `onda-autocura.yml` exclui os relatórios e os arquivos de versões gerados pelo próprio processo. Cada execução mantém os testes de compatibilidade e a quarentena. O botão manual do Actions permite repetir a verificação com `release`. A verificação completa é diária às **05:23 UTC**. O workflow **Onda Component Watch** consulta novas versões a cada hora, no minuto **17**, e aciona a mesma publicação testada quando necessário. Os comandos manuais também permitem testar a versão ativa, fazer rollback e tentar novamente versões em quarentena. Git auto-deploy está desativado no `vercel.json` para impedir publicações que ignorem esses testes.

Antes de preparar uma publicação, o workflow consulta o estado do Blob de produção na Vercel. Com a suspensão por cota confirmada para o projeto, registra `deferred` no GitHub e mantém a publicação bloqueada. A execução da consulta pode concluir com sucesso mesmo quando a etapa de publicação foi adiada. Nenhuma versão foi aprovada nesse caso. O verificador por hora continua procurando atualizações e aguarda até 24 horas para repetir o acionamento. A verificação diária e os acionamentos por mudanças na `main` ou pelo botão manual consultam a Vercel novamente. Uma recuperação pendente sempre tem prioridade. Se a informação da cota estiver indisponível ou o serviço voltar, a publicação volta a exigir todos os testes reais da implantação, inclusive fila, armazenamento e integridade do ZIP.

Se a API do GitHub confirmar que a cota de consultas de releases do FFmpeg acabou, o AutoCura mantém a versão ativa apenas com manifesto válido e hashes do pacote e do executável. O relatório do verificador indica a consulta adiada. A próxima execução volta a consultar o GitHub. Erros de permissão, divergências de versão e falhas de integridade continuam impedindo a publicação.

O build `scripts/package_runtime.py` empacota Deno em `bin/deno` e cria `toolchain.json` com versões e SHA-256 dos executáveis. FFmpeg é empacotado separadamente a partir de uma release datada de FFmpeg-Builds/FFmpeg-Builds (distribuidor indicado por ffmpeg.org), somente da branch estável de manutenção. O arquivo `ffmpeg-runtime.json` fixa URL, versão, tamanho e hashes SHA-256 do arquivo e executável. O watcher acompanha o componente `ffmpeg-binary`, mesmo quando a versão do wrapper imageio-ffmpeg permanece igual. Builds de master e URLs mutáveis de latest são rejeitados. O binário é verificado e passa pelos testes reais de codecs, regressões e canários antes da promoção; rollback e quarentena continuam disponíveis. Uma camada de compatibilidade remove somente a tabela informativa DVB SDT/BAT de arquivos MPEG-TS locais para evitar uma falha do FFmpeg estático 7.0.2; os pacotes de áudio/vídeo são preservados. `/canary.ts` é uma fonte sintética CC0 para esse caminho.

## Sessão opcional e segurança

Em **Acesso à fonte**, o usuário pode importar ou arrastar cookies Netscape (TXT) ou JSON exportado pelo navegador (lista ou objeto com `cookies`). A validação autenticada informa quantidade utilizável, escopos ignorados e expiração, sem devolver nomes ou valores; ela valida o arquivo, sem afirmar que a plataforma aceitará a sessão. O site não lê cookies de outras abas, realiza login no YouTube nem remove limites da conta. Cookies têm limite de 64 KiB/300 entradas e são filtrados por domínios usando a Public Suffix List, enviados somente por HTTPS e mantidos em uma CookieJar exclusiva da requisição. Na rota Vercel, não são persistidos em disco, no histórico, em logs ou em banco. No modo worker, a solicitação é temporariamente criptografada no volume privado e apagada ao concluir, falhar ou cancelar. No dispositivo, o navegador salva automaticamente uma cópia cifrada em IndexedDB com AES-GCM, chave CryptoKey não exportável e espaço separado por conta Clerk. A cópia persiste até a remoção explícita (ou limpeza dos dados do navegador), inclusive depois do logout. Não é sincronizada com a nuvem. Essa proteção não impede acesso por código malicioso executado na mesma origem. Cookies particionados são ignorados para preservar sua separação. Arquivos diretos não recebem cookies de sessão. A interface mantém cookies salvos de outra plataforma, mas não os inclui nessa solicitação, evitando que uma sessão do Vimeo impeça baixar um link público de outra fonte. A verificação de segurança definitiva continua no servidor.

Outras opções incluem a **senha específica do vídeo** (até 256 caracteres, para plataformas que aceitam `--video-password`, como Vimeo) e a **identificação do navegador** (User-Agent de até 512 caracteres, incluindo preenchimento com o navegador atual). A senha de login de uma conta não é solicitada. Essas opções acompanham extração, teste e recuperação somente no pedido iniciado pelo usuário, sem entrar nas preferências, rascunho ou histórico. O player incorporado continua usando a sessão e os controles da própria plataforma; senhas não entram em URLs de iframe. A identificação afeta as requisições do serviço, preservando seu IP, e não controla os headers do player nativo do navegador. “Remover cookies” exclui a cópia local e limpa os campos. Logout e saída da página limpam a sessão em memória, mantendo a cópia cifrada dos cookies para a mesma conta; senha do vídeo e User-Agent não são persistidos. Falhas de armazenamento são exibidas e a sessão temporária continua utilizável.

A validação rejeita redes privadas, credenciais em URLs, portas não padrão e esquemas fora de HTTP/HTTPS. O transporte fixa o IP público validado e revalida redirecionamentos. FFmpeg tem protocolos e demuxers limitados. Diretórios temporários são apagados após transmissão, erro ou cancelamento. Arquivos podem exceder 4,5 MB porque as respostas são transmitidas em blocos. A política CSP limita incorporações aos hosts oficiais previstos e bloqueia objetos e captura de câmera/microfone.

## API

- `GET /api/health`: formatos, limites e capacidades de autenticação públicas.
- `GET /api/auth/config`: somente chave publicável e Frontend API.
- `GET /api/account/state`: dados da conta autenticada.
- `PUT /api/account/state`: `{ schema: 1, base_revision, state }`; conflito retorna 409.
- `GET /api/compatibility`: versões, extratores, configuração e canários.
- `GET /api/compatibility/providers`: catálogo completo para seleção de testes.
- `GET /api/maintenance`: estado confirmado da manutenção no GitHub.
- `POST /api/player`: `{ "url": "https://...", "cookies": "opcional, Netscape ou JSON", "video_password": "opcional", "user_agent": "opcional" }`; retorna uma prévia permitida ou sua indisponibilidade.
- `POST /api/inspect`: `{ "url": "https://...", "media_type": "video", "cookies": "opcional, Netscape ou JSON", "video_password": "opcional", "user_agent": "opcional" }`.
- `POST /api/session/validate`: `{ "url": "https://...", "cookies": "Netscape ou JSON" }`; exige uma sessão Clerk válida e devolve somente metadados da validação. As opções de senha/identificação também são aceitas em `/api/download` e `/api/compatibility/test`.
- `POST /api/compatibility/test`: os mesmos campos de inspeção, com `provider` opcional escolhido no catálogo.
- `POST /api/download`: áudio aceita `{ "url": "https://...", "format": "mp3", "quality": 192, "cookies": "opcional" }`.
- Vídeo aceita `{ "url": "https://...", "media_type": "video", "format": "mp4", "video_resolution": "720", "trim_start": 0, "trim_end": 30, "strip_metadata": true, "mute": false, "normalize_audio": false }`.

`media_type` aceita `audio` (padrão) ou `video`. Ferramentas também funcionam em áudio, exceto `mute` e resolução. Qualidades com perda: 128, 192, 256 ou 320 kbps; formatos sem perda aceitam `source`. Falhas de download usam `{ "error": "mensagem", "code": "categoria" }`. Testes manuais retornam `ok: false` e a categoria da falha quando o acesso não funciona.

## Desenvolvimento, validação e publicação

O ciclo de uma operação pertence à requisição que o iniciou: cancelamento, logout ou uma resposta atrasada não podem reabrir o player, substituir a operação seguinte nem exibir um arquivo antigo como pronto. A transferência verifica o tamanho recebido e libera o leitor da conexão, inclusive em falhas. No servidor, o fechamento da resposta libera arquivos e workers também quando a conexão falha antes do primeiro bloco; cancelamentos repetidos aguardam a interrupção do processamento antes da limpeza.

A sincronização da conta preserva revisões mais recentes e alterações pendentes quando respostas chegam fora de ordem. O logout aguarda as gravações e os cookies; se o SDK encerrar a sessão com uma alteração ainda não confirmada, somente o snapshot pendente da própria conta permanece neste dispositivo para reconciliação no próximo login dessa identidade. A memória é limpa e outra conta não herda esse snapshot. Snapshots já sincronizados são removidos no logout. Documentos persistidos incompletos são tratados como falha de armazenamento, sem substituir dados por valores padrão. O cofre local reconecta após fechamento ou atualização do IndexedDB e libera filas encerradas. Metadados de origem usam um buffer limitado a 16 MiB, com crescimento linear e interrupção dos sockets ao exceder o limite. Os testes de regressão exercitam esses casos com o código real do cliente e do servidor.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
python scripts/package_runtime.py
uvicorn app:app --host 0.0.0.0 --port 8000
```

O frontend usa HTML/CSS/JavaScript e não exige build Node. Verificações:

```sh
pytest -q
node --check public/account.js
node --check public/clerk-portuguese.js
node --check public/app.js
node --check public/ui.js
node --check public/intro.js
node --check public/player.js
```

Os testes usam transporte simulado e FFmpeg real para verificar SSRF, limites, formatos, corte, normalização, metadados, orientação de vídeo, streaming, transferências paralelas, cancelamento e isolamento de cookies. Testes de player cobrem fontes permitidas, incorporações e restrições; testes de manutenção exigem evidência correspondente do GitHub. Testes do AutoCura simulam promoção, rollback, quarentena e recuperação sem alterar produção. Fontes próprias/sintéticas não comprovam reprodução ou extração de cada rede social.

Importe na Vercel como FastAPI ou publique com `vercel deploy --prod` a partir da pasta do site. Não inclua `.venv`, `node_modules`, artefatos ou testes. O fluxo automático descrito acima é a opção para atualizar componentes com testes antes da promoção.

Use somente conteúdo próprio, em domínio público ou com autorização/licença para baixar. Um conteúdo publicamente acessível pode estar protegido por copyright.

## Referência e licenças

Os conceitos de AutoCura e sessão Netscape foram adaptados aos requisitos e à estrutura do ZIP BraXYTDown-main fornecido pelo usuário. O projeto original é desktop Windows/PySide6 e declara licença proprietária. Esta implementação web foi escrita separadamente e preserva o aplicativo e seus avisos no repositório.

As dependências mantêm suas licenças. Consulte `public/third-party-notices.txt` para os avisos e links de licença e código-fonte correspondente dos componentes utilizados, incluindo os binários FFmpeg.

## Modernização do pipeline

Veja o [relatório técnico e resultados reproduzíveis](docs/MODERNIZATION.md) e o [manual do worker](docs/WORKER.md). Nenhum servidor persistente ou armazenamento pago é criado automaticamente. Os testes locais de arquivos de mais de 1 GiB não representam uma garantia de processamento desse tamanho em Vercel Functions.

### Verificação antecipada de espaço

Antes de enviar uma tarefa para processamento, o frontend compara a faixa estimada do resultado com a capacidade de recebimento do navegador. A consulta de cota e a análise de metadados executam em paralelo. Metadados são reaproveitados por até 60 segundos somente para o mesmo link, tipo de mídia e configuração de acesso; o identificador SHA-256 da consulta fica apenas em memória. O caminho automático de análise tem orçamento de 10 segundos; falhas de metadados não impedem um download que a API consiga concluir. Cancelamento e logout interrompem a consulta e impedem o envio da tarefa.

`navigator.storage.estimate()` informa **a cota da origem**, não o espaço físico livre do dispositivo ou da pasta Downloads. Valores ausentes, inválidos, rejeitados ou consultas acima de 1,2 segundo são tratados como desconhecidos. A interface não promete espaço suficiente nesses casos. Com OPFS e cota conhecida, considera o uso existente e a reserva temporária de 16 MiB; a alternativa já existente em memória permanece limitada a 100 MiB. A capacidade de RAM livre não é inferida. Os limites atuais da rota e do armazenamento continuam válidos.

Se o mínimo estimado exceder a capacidade, solicita revisão; se somente o máximo exceder, informa o risco. O processamento ainda não foi iniciado. É possível rever qualidade, selecionar um trecho, liberar espaço e repetir, ou tentar explicitamente com a estimativa. Essa escolha vale para uma única tentativa com a mesma fonte, sessão e ajustes, sem persistir na conta. A confirmação do tamanho real e a checagem de cota antes de escrever o arquivo continuam no recebimento. Uma estimativa aprovada não garante espaço físico nem elimina o tratamento de falta de espaço.

Regressões reproduzíveis: `pytest tests/test_download_capacity.py tests/test_space_check_browser.py`. Os cenários de cota são controlados; valores de 500 MiB, 1 GiB e 2 GiB nos testes de política não representam gravação real desses arquivos ou validação da capacidade da Vercel. A matriz de navegadores cobre Chromium, Firefox e WebKit, com FFmpeg e transferência HTTP próprios nos fluxos permitidos.

### Criação resiliente de pacotes e uso de disco

A criação registra primeiro uma intenção sem credenciais e confirma a mensagem durável de limpeza antes de armazenar o pedido criptografado. Falhas de admissão liberam a vaga imediatamente; uma resposta perdida após a gravação é conciliada pelo estado persistido. Cada criação tem uma geração própria no publisher e nos consumidores, impedindo que mensagens antigas executem ou removam um pacote recriado com a mesma chave. A limpeza aguarda o prazo de invocações ativas antes de apagar os artefatos e remove a intenção por último. Mensagens anteriores à migração continuam compatíveis.

WAV PCM de 16 bits, na qualidade original e sem corte ou normalização, pode reaproveitar a fonte descartável da própria tarefa. A estrutura RIFF é validada e metadados são removidos por compactação em blocos de até 1 MiB, sem criar outra cópia completa. Checkpoints retomáveis preservam a conversão existente e sua fonte. Formatos ou estruturas não compatíveis passam pelo FFmpeg. Os limites reais de 448 MiB de workspace e 300 segundos por função permanecem; esta otimização não torna possível processar qualquer arquivo de 500 MiB ou 1 GiB nessa hospedagem.

O projeto Vercel tem `VERCEL_SUPPORT_LARGE_FUNCTIONS=1` no ambiente de produção. O builder deste projeto aplicava um limite legado de 225 MB ao pacote da função; o executável FFmpeg atualizado exige a opção oficial de [large functions](https://vercel.com/docs/functions/limitations#large-functions-beta). O deployment confirmou a habilitação e passou pelos canários. Isso amplia o pacote de código, sem ampliar o espaço temporário, a duração das tarefas ou a franquia mensal de uso. Nenhum serviço ou plano adicional foi contratado.

### Avisos de pacote pronto

Na fila, **Ativar avisos** registra este navegador para Web Push. A permissão é solicitada somente após o clique. O mesmo consumidor persistente envia o aviso quando o ZIP está pronto, inclusive sem uma página aberta; o sistema operacional/navegador deve permitir notificações. No iPhone/iPad, use o aplicativo instalado na tela inicial (iOS/iPadOS 16.4+). Um aviso dentro do Onda continua disponível sem essa permissão.

O envio usa RFC 8291 (`aes128gcm`) e RFC 8292 (VAPID), com `cryptography`, `PyJWT` e `httpx` já existentes. A chave VAPID é derivada com separação de domínio da chave segura de sessões; não há segredo adicional para configurar. Rotacionar `CLERK_SECRET_KEY` exige reativar os avisos nos dispositivos. As inscrições são cifradas em Blob privado, limitadas a oito dispositivos por conta e renovadas ao retornar ao site. Somente endpoints dos serviços push de Google, Mozilla, Apple e Microsoft são aceitos; redirecionamentos são proibidos e seus endereços não entram nos logs.

A notificação contém somente identificadores opacos e validade: não transmite nomes de mídia, links de origem, cookies nem endereços privados de arquivos. Vinculação única por dispositivo, marcador local e revogação no logout evitam avisos de outra conta. Clicar abre a fila; o arquivo exige a autenticação normal e nunca é salvo automaticamente. Recibos por dispositivo e tags evitam avisos repetidos. Erros transitórios são retomados pela fila nativa, sem repetir o processamento ou invalidar o ZIP; inscrições encerradas (404/410) são removidas.
