# AGENTS.md — Brazilian Heroes (BRH)

## Início de toda sessão
1. Leia este arquivo antes de trabalhar. Ele é o ponto de entrada; não releia todos os documentos nem repita tarefas concluídas.
2. Confira a branch `main`, o último commit e somente os arquivos pertinentes à solicitação. Se trabalhar no PC, verifique `git status` e sincronize sem sobrescrever alterações locais.
3. Consulte o estado atual abaixo. Diferencie aprovado, implementado, em teste e pendente. Nunca afirme que algo está salvo ou homologado sem verificar.
4. Execute a próxima tarefa solicitada, sem repetir testes/documentação já realizados. Registre novos resultados no arquivo adequado e atualize este estado apenas quando necessário.
5. Antes de concluir, confirme o commit/push e o resultado verificável. Informe bloqueios e testes pendentes.

## Identidade
- Nome: Brazilian Heroes; sigla BRH; banda virtual brasileira de rock alternativo com energia J-Rock, letras PT-BR.
- Referência de energia: Asian Kung-Fu Generation; criar música original, não reproduzir gravações alheias.
- Slogan: Hype Maximum. Volume Maximum.
- Primeiro single: BRH-001 — A Força pra Mudar. Álbum de estreia: BRH-A001 — Força e Coragem 2027.
- Formação atual: Caio (vocal/guitarra base), Dante (guitarra solo), Ícaro (baixo), Theo (bateria), Luna (vocal/guitarra de apoio). Nomes e funções são a formação de trabalho; não alterar arbitrariamente.
- Estética anime rock, verde/amarelo/preto/creme, motivos brasileiros nas roupas.

## Organização e regras
| Arquivo/pasta | Finalidade |
|---|---|
| README.md | Vitrine artística one-page: Singles, Álbuns, A banda, Videoclipes, Onde ouvir. Separar seções; evitar textos técnicos e navegação desnecessária. |
| docs/estudio.md | Dados técnicos, benchmarks, modelos, planejamento e distribuição. |
| videoclipes/README.md | Identidade e continuidade visual dos personagens; acervo e status das pranchas. |
| assets/avatares/ | Retratos originais dos cinco integrantes; preservar. |
| assets/personagens/ | Prancha coletiva V01 aprovada, cinco recortes individuais e manifesto de integridade; preservar como referência canônica. |
| audio/ | MP3 das demos e benchmarks existentes; não substituir sem aprovação. |
| letras/ | Letras versionadas. |
| index.html | Player HTML local; site não publicado. |

- Players no README: tabelas de faixas compactas, sem vídeo dentro de células. O botão `▶ Ouvir` aponta para a âncora interna (`#user-content-audicao-...`) de um painel `<details>` logo abaixo da tabela da própria seção. O painel inicialmente fechado contém player nativo (URL do anexo em linha própria) e letra de trabalho da faixa, além do link MP3. Usar IDs únicos por seção/faixa/versão; manter sumário clicável como alternativa caso o navegador não expanda ao navegar pela âncora. Não usar links raw MP3 como botão de audição. Validar renderização e testar expansão no navegador. Não confundir a reprodução confirmada do padrão anterior com a homologação do layout atual.
- O fundador autorizou tornar este repositório público em 14/12/2026, após adicionar a licença proprietária [BRH Proprietary License 1.0](LICENSE.md). Público não significa open source; GitHub permite visualização e forks de repositórios públicos. Não publicar novos materiais inéditos, masters, credenciais ou dados pessoais sem autorização. Sua Música: não distribuir novas versões sem autorização. Spotify ainda é destino planejado.
- Preservar referências anteriores, resultados negativos, arquivos originais e histórico. Documentação técnica fora da vitrine. Commits semânticos com escopo e detalhes quando necessário.
- Para videoclipes: usar referências canônicas aprovadas, preservar rosto, cabelo, roupa, acessórios, instrumento e lateralidade. Gerar vistas frente/perfil/costas, expressões e poses. Identificar variações como propostas, sem alterar o avatar original.

## Estado verificado — 14/12/2026
- [x] Repositório privado, discografia e avatares originais dos cinco integrantes.
- [x] Demos V01 e V02 do primeiro single, com MP3 e player nativo compacto. O usuário confirmou a reprodução no padrão anterior; layout com painel abaixo da tabela em teste no navegador.
- [x] README artístico separado em cinco seções; documentação técnica migrada (`37ddcfd`).
- [x] ACE Music V1 Flash operacional; V02 com recepção positiva. Consultar `docs/estudio.md` para métricas, demais modelos e pendências técnicas; não repetir benchmarks já registrados.
- [x] Guia de continuidade visual em `videoclipes/README.md`.
- [x] A primeira prancha coletiva gerada em 14/12/2026 (três painéis na primeira linha: Caio, Dante, Ícaro; dois na segunda: Theo, Luna) foi aprovada pelo fundador: “a 1 gerada ja ta perfeita”. Ela é a referência visual canônica V01. Não regenerar nem substituir sem autorização. As outras propostas não foram aprovadas.
- [x] Fichas de continuidade dos cinco integrantes documentadas e pacote V01 preparado (PNG original + cinco recortes). Manifesto de integridade em `assets/personagens/manifest.json`.
- [x] Seis PNGs do pacote `BRH-primeira-prancha-aprovada.zip` incorporados; hashes SHA-256 conferidos, manifesto atualizado e referências exibidas na seção da banda do README. Não regenerar a prancha aprovada.
- [x] BRH-001 V03 gerada no ACE Music com pedido de segunda voz feminina (Luna), seed 123, letra V01 preservada e duração real 179,72 s. Master WAV validado. A presença e qualidade da segunda voz precisam de audição humana; não declarar identidade vocal homologada. V02 preservada como referência.
- [x] Investigação do abafamento V03: saída nativa 48 kHz fixa; localizado PCM bruto antes da normalização/soft clipping. Quatro WAVs comparativos com loudness igualado a -18 LUFS em `L:/BrazilHeroes/Benchmarks/V03-Luna-AB/` (A original, B 44,1 kHz/16 bits, C PCM sem limitador, D PCM com EQ). Resultados e metodologia em `docs/estudio.md`; aguardar avaliação auditiva antes de escolher tratamento ou regenerar.
- [x] Fundador ouviu os quatro testes V03 e rejeitou todos por abafamento. Referência oficial de qualidade sonora: `L:/BrazilHeroes/Benchmarks/.wav` (15 s instrumental seed 42, 48 kHz/24 bits, réplica idêntica). Não repetir redução de resolução/EQ como suposta solução.
- [x] Seis amostras V04 de qualidade geradas, WAVs e recibos JSON em `L:/BrazilHeroes/Benchmarks/V04-Quality/`; script em `tools/quality_probe.py`. Whole-song de 45 s e comparação 16/32 intervalos concluídos com tokens musicais idênticos; análise e plano em `docs/estudio.md`. Priorizar audição de whole.wav versus studio42.wav e instrumental.wav. Nenhuma nova versão homologada; não publicar. Meta: som de estúdio, não qualidade de garagem.
- [x] Página de audição A Força pra Mudar no Sua Música informada pelo fundador em captura de tela: https://suamusica.com.br/alvarolordeloX/a-forca-pra-mudar. Player oficial topbar, ID 67739004: https://suamusica.com.br/embed/music/67739004/topbar/1/dark. Link integrado ao README; iframe no index.html local. Disponibilidade e funcionamento externo ainda não verificados independentemente. README GitHub não aceita iframe; preservar os players privados existentes. Não presumir publicação da V03.
- [ ] Aprovar versão final da música, repertório, identidade vocal, videoclipe.
- [ ] Validar a página e player do Sua Música; aprovar próximas versões e avaliar distribuição no Spotify.

- Avaliação auditiva V04: fundador aprovou qualidade estéreo de whole.wav, instrumental com bateria no final, porém sem voz audível; rejeitou studio42.wav por abafamento desde o início. Ambos têm tokens musicais idênticos, com renderização diferente. Priorizar whole-song sem presumir causalidade exclusiva da largura estéreo. Não homologar como single. Teste de largura estéreo isolada pronto em `L:/BrazilHeroes/Benchmarks/V04-Stereo-AB/`; comparar 01/02 e 03/04. Documentação em `docs/estudio.md`. Meta: manter clareza de whole com Caio e Luna cantando.

- [x] V05: teste de loudness dos renders vocais (+3 dB com proteção de picos; studio42 também +1 dB linear sem limitador), arquivos em `L:/BrazilHeroes/Benchmarks/V05-Loudness/`, medidas e script `tools/loudness_probe.py` documentados em `docs/estudio.md`. V03 tem introdução mais baixa, mas studio42 e whole têm volume inicial semelhante. A hipótese de queda de volume na entrada da voz não foi confirmada. Aguardar audição antes de aprovar.

- [x] Retorno auditivo positivo para `studio42-loud-plus3.wav` (V05, -13 LUFS, -1,2 dBTP); o studio42 original foi rejeitado. Preservar como referência vocal candidata; verificar V03 Luna +3 e ganho linear antes de fixar uma receita de masterização.

- V05: fundador relata introdução instrumental abafada na audição da Luna após teste +3 dB; não presumir que o loudness corrigiu V03. Próxima comparação: 03/04 em V04-Stereo-AB; depois buscar geração integral com vocais e introdução limpa.

- [x] V04 Studio123 integral gerada (seed 123, 167 BPM, 179,56 s, letra completa), master +3 dB em -13,1 LUFS e MP3 320 kbps. Fundador avaliou positivamente e autorizou incluir no GitHub privado; referência de audição V04 em Singles. Identidade vocal e lançamento público ainda não homologados.
- Próximo projeto: apresentação Beyond the Pixels, transformação dos avatares aprovados em pessoas fotorrealistas usando FreeVideo/MiniMax H3 local. Prova de conceito com Caio; manter identidade e usar V04 como trilha. Descarregar ACE Music antes de gerar imagens/vídeos.
- Beyond the Pixels (14/12/2026): `main` sincronizada no início (`62e146b`); visibilidade pública confirmada. Hashes da prancha coletiva V01 e recorte Caio conferidos. GPU RTX 5060 Ti com 1713/16311 MiB ocupados antes do teste; nenhum modelo de áudio listado. H3 Image INT8, VAE e encoder NVFP4 encontrados no NVMe. POC Caio com avatar original, 1024 × 1024, seed 42, seis passos; primeira tentativa falhou na verificação de kernels por raiz FreeVideo ausente no ambiente do processo. Segunda tentativa iniciada com `FREEVIDEO_HOME` apontando à instalação existente, sem reinstalação. Prompt, script e logs/recibos preservados localmente em `L:/BrazilHeroes/BeyondThePixels/Caio/POC01/`. Resultado ainda não homologado; não publicar ativos inéditos no repositório público nem iniciar transições antes da aprovação da imagem.
- [x] Caio POC01: segunda tentativa concluída com código 0, H3 Image local, seis passos, seed 42; saída real 2048 × 2048 (canvas automático apesar de 1024 × 1024 solicitado), 177,13 s; pico de alocação na difusão 12,22 GiB. PNG e comparativo preservados na pasta POC01; SHA-256 do PNG `c824dad8a70ab4bd9b05d08167560ae33d6e84fb2a5c7cd26930838dc19b29d8`. Revisão preliminar: composição, cabelo, figurino, microfone, guitarra e fundo brasileiro reconhecíveis; pequenas diferenças de expressão e inclinação do rosto. Aguardando aprovação visual do fundador; nenhum ativo inédito publicado. Próxima etapa somente após aprovação: transição anime → humano de Caio.

## Ambiente de trabalho
- Transition02 (14/12/2026): fundador concordou com a direção avatar → humano → atuação. Iniciado teste do segmento de atuação I2VA no H3 Video local, a partir exclusivamente do retrato POC01 aprovado, sem frame final fixo. Prompt solicita virar levemente o rosto, tocar um acorde, balançar a cabeça e elevar o olhar, preservando identidade e instrumento. Seed 42, 512 × 512, 4 s solicitados, passagem única, 8 steps padrão. Arquivos privados em `L:/BrazilHeroes/BeyondThePixels/Caio/Transition02/`. Renderização ainda não validada; montagem da transformação com a atuação permanece pendente.
- Direção artística adicional do fundador: finalizar a cena com a continuidade da ação do avatar; para Caio, tocar um acorde na guitarra e balançar a cabeça. Sorriso opcional, não requisito universal. Avaliar atuação, coerência instrumental e naturalidade do movimento, além da identidade e da transformação. Ainda não renderizado.
- Direção artística esclarecida pelo fundador após avaliar Transition01: o objetivo não é uma metamorfose necessariamente lenta ou linear. Começar com a imagem estática do avatar, transformar no humano reconhecível e terminar com atuação natural (por exemplo, um sorriso). Avaliar primeiro a sensação de que a imagem ganhou vida, identidade, fluidez e expressão final. A duração e a quantidade de keyframes são decisões de implementação, não critérios obrigatórios. O retrato humano POC01 é referência de identidade; não precisa ser o último quadro estático do vídeo. Antes de gerar Transition02, definir a sequência artística. A proposta anterior de três quadros intermediários não está aprovada.
- [x] Caio POC01 aprovado visualmente pelo fundador em 14/12/2026: “caio ficou perfeito”. Preservar o PNG aprovado e seu hash; não regenerar o retrato. Aprovação de identidade não implica autorização de publicação. Próxima etapa: vídeo FL2VA (primeiro e último frame), apenas Caio.
- Caio Transition01: teste local iniciado no FreeVideo H3 Video INT8 ConvRot com tarefa FL2VA, avatar original como primeiro frame e POC01 aprovado como último frame. Configuração de teste: 512 × 512, 5 s solicitados, seed 42, passagem única, câmera fixa; prompt, media.json, script e log em `L:/BrazilHeroes/BeyondThePixels/Caio/Transition01/`. Não é master; vídeo ainda em teste, sem autorização de publicação.
- [x] Caio Transition01 concluído em 14/12/2026: 8/8 passos, decodificação e exportação MP4 com código 0. FFprobe confirmou H.264, 512 × 512, 124 frames, 24 fps, 5,166667 s de vídeo e áudio AAC (5,175 s). SHA-256 `dda36b6775d521e519b2ce8a05daeb0826dcfcde6cc1a436e2ec7a5f27fc5d18`. Arquivo local `L:/BrazilHeroes/BeyondThePixels/Caio/Transition01/caio-transition01.mp4` aberto no PC para avaliação; aprovação visual da transição pendente. Não iniciar outros integrantes antes de validar o padrão.
- Avaliação visual autorizada pelo fundador: Transition01 aprovado tecnicamente, mas não aprovado como padrão cinematográfico. Inspeção dos 16 primeiros frames consecutivos e de amostras a cada 15 frames: frames 0 e 1 em anime, frame 2 já predominantemente humano (~0,083 s); os demais mantêm o retrato com movimento discreto. Identidade, guitarra, microfone e enquadramento bem preservados, porém a mudança de estilo é abrupta. Preservar POC01 e Transition01. Próximo teste proposto: FL2VA com três keyframes intermediários de transformação gradual, gerados no H3 Image, em aproximadamente 25%, 50% e 75% da duração; validar antes de aplicar a outros integrantes. Pranchas de inspeção locais `contact-sheet.jpg` e `early-frames.jpg` na pasta Transition01. Nenhuma publicação de mídia inédita.

PC Windows, checkout `L:/BrazilHeroes/repo`, produções em `L:/BrazilHeroes/`, modelos em `L:/ia/`. RTX 5060 Ti 16 GB. Usar os caminhos existentes; não reinstalar ou duplicar modelos sem necessidade. O ambiente local pode mudar: verificar antes de executar comandos.
