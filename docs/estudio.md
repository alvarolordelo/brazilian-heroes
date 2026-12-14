# BRH — Estúdio e produção interna

## BRH-001 V03 — investigação do abafamento

O fundador solicitou testar 44,1 kHz / 16 bits para melhorar a clareza da versão com Luna. O CLI instalado não oferece parâmetros de taxa de amostragem ou profundidade de bits. A inspeção de `source/acemusic/audio_output.py`, `timeline.py` e do decodificador confirmou saída nativa fixa de 48 kHz; o WAV de audição passa por normalização para -16 LUFS e soft clipping antes da quantização em 24 bits. Portanto, converter o WAV para 44,1 kHz / 16 bits é um teste de exportação, não uma nova geração nem redução do custo de inferência.

PCM bruto da sessão V03: `L:/ia/ACE-Music-V1-Flash/data/acemusic/outputs/versions/01d95f2ac28941b995b4f3286530d79c/audio.f32`, float32 estéreo 48 kHz, 69.012.480 bytes. Medido com FFmpeg ebur128: -13,6 LUFS, pico verdadeiro +2,3 dBTP (float, não implica clipping prévio). WAV original: -16,0 LUFS, -0,5 dBTP. Conversão simples para 44,1 kHz / 16 bits com SoX resampler e dither triangular: mesmos valores na precisão do relatório.

### Audição comparativa com volume igualado

Pasta local: `L:/BrazilHeroes/Benchmarks/V03-Luna-AB/`. Mesma interpretação, mesma duração (179,72 s), quatro arquivos WAV; nenhum áudio original foi substituído. Medidas EBU R128 com FFmpeg:

| Arquivo | Processamento | LUFS-I | dBTP |
|---|---|---:|---:|
| A-48k-24bit.wav | WAV exportado pelo ACE, ganho -2 dB | -18,0 | -2,5 |
| B-44k1-16bit.wav | A convertido para 44.100 Hz / 16 bits, SoX, dither triangular | -18,0 | -2,5 |
| C-raw-sem-limitador.wav | PCM bruto, ganho linear -4,4 dB; sem soft clipping do exportador | -18,0 | -2,1 |
| D-raw-EQ-claridade.wav | PCM bruto, EQ 350 Hz -2,5 dB (Q 0,8), 3 kHz +2 dB (Q 0,85), shelf 7,5 kHz +1,5 dB e ganho -4,7 dB | -18,0 | -2,3 |

Ouvir A/B para testar a hipótese de formato; A/C para investigar o processamento de exportação (inclui a filtragem do soft clipping); C/D para avaliar o EQ. A/B muda taxa e profundidade em conjunto; separar as duas variáveis se houver diferença perceptível. A igualdade de LUFS e picos não prova igualdade perceptiva. Não afirmar que o abafamento foi resolvido sem audição. Próximos testes, se necessário: geração com arranjo menos denso, harmonias femininas claras, ou renderização whole-song comparada à segmentada mantendo parâmetros. Não alterar a instalação do modelo nem o master original para forçar 44,1 kHz.

## BRH-001 — V03 / Luna (14/12/2026)

Objetivo: explorar o máximo da qualidade musical do ACE Music local, preservando a referência V02 e testando Luna como segunda voz.

- Motor: ACE Music V1 Flash, serviço residente, PyTorch CUDA / vLLM, seed 123, 180 s solicitados, mesma letra V01. Nova geração, não edição da faixa V02.
- Prompt: Energetic melodic alternative rock, distorted electric guitars, driving bass, live drums, male Brazilian Portuguese lead vocals, distinct female Brazilian Portuguese backing vocals harmonizing above the male lead in pre-choruses and choruses, male lead alone in verses, powerful mixed male and female harmonies in final chorus, live concert energy, clear punchy mix, 160 BPM.
- Sessão: `01d95f2ac28941b995b4f3286530d79c`. Plano: 162 BPM, Mi maior, 4/4, voz masculina principal, coros coletivos e voz feminina mais suave na ponte. O plano não garante fidelidade do áudio às instruções.
- Resultado: WAV PCM 24 bits, estéreo, 48 kHz, 179,72 s, 51.759.404 bytes; decodificação integral FFmpeg concluída sem erro. Tempo observado do processo: 131,245 s com serviço já carregado.
- Master: `L:/BrazilHeroes/Musicas/BRH-001-ACE-v03-Luna-seed123.wav`. Audição: [MP3 V03](../audio/BRH-001-ACE-v03.mp3). Player de audição privado na issue #1.
- Sem EQ ou masterização adicional no WAV. Comparar com V02: emoção, clareza da voz, harmonia feminina reconhecível, letra e energia de palco. Avaliação auditiva e aprovação pendentes. Não substituir a versão de referência.

Documentação de trabalho preservada da apresentação anterior. A página principal é dedicada à discografia e aos integrantes.

Nossa primeira composição completa nasceu no ACE Music V1 Flash, rodando diretamente em uma RTX 5060 Ti. A primeira amostra instrumental foi aprovada pelo fundador: **"IMPRESSIONANTE → REPETACULAR"**.

> **Audição V02:** o fundador destacou a sensação de uma apresentação ao vivo e a emoção da interpretação. Essa energia de palco passa a ser uma referência artística da BRH. A versão ainda é uma demo, não uma gravação de show real nem um master definitivo.

Clique em **▶ Ouvir** na linha da música para expandir o player. Pressione play e ative o som se necessário; recolha o player pelo mesmo botão. As cópias de audição são MP4 com forma de onda e áudio AAC; os MP3 originais permanecem disponíveis. Demos privadas, sem lançamento oficial. [Players alternativos na issue privada #1](https://github.com/alvarolordelo/brazilian-heroes/issues/1).

<img src="../assets/brh-001-waveform.png" alt="Forma de onda real da demo V01" width="100%" />

**Ficha da demo:** 176 BPM · Ré maior · vocal masculino em português solicitado · duas guitarras, baixo e bateria · melodia gerada originalmente, sem áudio de referência importado. Master de trabalho WAV estéreo, 48 kHz/24 bits. Os MP3 são cópias de audição.

## 05 / Estúdio local · tecnologia e benchmarks

| Modelo | Situação | Resultado |
| :--- | :--- | :--- |
| [ACE Music V1 Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash) | **Operacional no L:** | Instrumental e demo completa gerados |
| [MiniMax Music 3](https://huggingface.co/MiniMaxAI/MiniMax-Music3) | Instalado no L: | CUDA reconhecida; geração ainda não validada |
| SheetSage2 | Pendente | Experimentos com áudio de referência |

| Métrica ACE | Teste instrumental | Demo BRH-001 |
| :--- | ---: | ---: |
| Áudio gerado | 15,0 s | 179,84 s |
| Tempo após carregar modelos | ~12 s | 132,4 s |
| Formato master | WAV 48 kHz/24 bits estéreo | WAV 48 kHz/24 bits estéreo |
| VRAM ocupada após teste | ~13,39 GiB | Não medida |
| Inicialização a frio | 679,8 s | Serviço reutilizado |
| Validação | WAV integralmente legível | WAV integralmente legível |

**Hardware:** RTX 5060 Ti 16 GB · 32 GB RAM · Windows. Instalações em `L:/ia/`, produções em `L:/BrazilHeroes/`. O NVMe H: é reservado para modelos que se beneficiam dele; cópias antigas ainda aguardam remoção após homologação.

### Laboratório de qualidade BRH

O primeiro Smoke instrumental de 15 segundos é nosso padrão auditivo. A demo completa foi considerada abafada; retirar os vocais não resolveu sozinho. O novo instrumental de 30 segundos com seed 123 apresentou melhora auditiva significativa, mostrando que a duração, por si só, não determina a qualidade.

| Teste | Situação |
| :--- | :--- |
| [Smoke 15 s, seed 42](../audio/ace-smoke.mp3) | Referência; réplica com SHA-256 idêntico |
| [Smoke 30 s, seed 123](../audio/SMOKE-seed123-30s.mp3) | Melhora auditiva confirmada |
| [Smoke 60 s](../audio/SMOKE-seed123-60s.mp3) | Gerado; avaliação auditiva pendente |
| [Smoke 120 s](../audio/SMOKE-seed123-120s.mp3) | Gerado; avaliação auditiva pendente |
| [Smoke 180 s](../audio/SMOKE-seed123-180s.mp3) | Gerado; avaliação auditiva pendente |
| [BRH-001 V02, 180 s, seed 123](../audio/BRH-001-ACE-v02.mp3) | Audição positiva: atmosfera de show ao vivo; master pendente |

| Duração efetiva | Energia 2–4 kHz | Correlação estéreo |
| :--- | ---: | ---: |
| 30,00 s instrumental | 17,68% | 0,921 |
| 59,88 s instrumental | 13,15% | 0,803 |
| 119,64 s instrumental | 19,17% | 0,798 |
| 179,88 s instrumental | 13,10% | 0,863 |
| 179,92 s V02 vocal | 8,99% | 0,910 |

Os quatro novos WAVs foram lidos integralmente para análise espectral. A tonalidade e o arranjo variaram, e o teste vocal também alterou o prompt: os resultados não isolam completamente os fatores de qualidade. A proporção de energia em 2–4 kHz é um indicador de equilíbrio espectral, não uma medida definitiva de qualidade sonora.

Sem tratamento pós-produção nesta série: a prioridade é avaliar a qualidade nativa da geração.

## 06 / Onde ouvir · distribuição

| Canal | Destino | Status BRH |
| :--- | :--- | :--- |
| **Sua Música** | [Portal](https://suamusica.com.br/) · [Ajuda para artistas](https://insights.suamusica.com.br/sobre/central-de-ajuda/web/publicar-musicas-banda) | Perfil e publicação a preparar |
| **Spotify** | [Spotify for Artists](https://artists.spotify.com/get-started) · [Distribuidores](https://artists.spotify.com/pt/providers) | Distribuidor a escolher; perfil ainda não publicado |
| **Player BRH** | [Código da página one-page](../index.html) | Funcional localmente; publicação pendente |

**Estratégia de estreia:** concluir e aprovar o primeiro single, preparar master WAV, capa quadrada, créditos e metadados, confirmar direitos e termos dos modelos e das plataformas para conteúdo com IA, cadastrar a banda no Sua Música e selecionar uma distribuidora compatível para o Spotify. Informar o uso de IA quando exigido ou suportado. Publicar apenas obras e gravações autorizadas; manter benchmarks e demos no acervo privado. Os links para os perfis oficiais serão acrescentados quando estiverem ativos.

## 07 / Roadmap — da ideia ao palco

- [x] Definir nome, gênero e primeiro single
- [x] Criar GitHub privado da banda
- [x] Gerar conceitos visuais dos cinco integrantes
- [x] Instalar os dois modelos e copiar para L:
- [x] Validar primeiro som instrumental no ACE
- [x] Gerar a primeira demo completa em português (vocais solicitados)
- [ ] Avaliar letra, pronúncia, melodia e mixagem da demo
- [ ] Homologar a qualidade instrumental a 60, 120 e 180 segundos e repetir o teste com vocal
- [x] Incorporar os cinco avatares
- [ ] Aprovar nomes e funções dos integrantes
- [ ] Homologar geração musical do MiniMax e comparar desempenho
- [ ] Instalar SheetSage2 e testar referência de áudio autorizada
- [ ] Consolidar identidade vocal e instrumental da BRH
- [ ] Finalizar single, capa e videoclipe
- [ ] Verificar direitos de adaptação e condições de distribuição dos modelos antes do lançamento
- [x] Definir nome do álbum de estreia: Força e Coragem 2027
- [ ] Aprovar repertório e ordem das faixas do álbum
- [ ] Criar perfil artístico no Sua Música e publicar o single aprovado
- [ ] Selecionar distribuidora e lançar no Spotify
- [ ] Publicar a página oficial com player apenas para faixas liberadas

## Identidade e repertório

Referência de energia: **Asian Kung-Fu Generation**, especialmente *Haruka Kanata*. Guitarras entrelaçadas, baixo presente, bateria orgânica, versos urgentes e refrões que dão vontade de cantar junto. A meta é desenvolver uma identidade própria, não copiar gravações existentes.

A ordem definitiva, a quantidade de faixas, a capa final e a data exata de lançamento serão definidas durante a produção. A arte acima é uma proposta visual provisória. Não há lançamento público confirmado.

Cinco personagens fictícios, com estética anime rock, paleta verde, amarelo, preto e creme e referências à bandeira brasileira nas roupas. Os nomes e a função da quinta integrante são propostas para aprovação. As identidades vocais ainda estão em desenvolvimento.

- [Letra integral de trabalho](../letras/BRH-001-v01.txt)
- [Página anterior completa (histórico)](https://github.com/alvarolordelo/brazilian-heroes/blob/d56c52ed1e7de23b3a982899e56085b20540d67f/README.md)
