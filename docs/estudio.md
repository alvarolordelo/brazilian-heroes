# BRH — Estúdio e produção interna

## BRH-001 V04 — Studio123 integral

Fundador avaliou positivamente a amostra studio123-loud-plus3 e solicitou versão integral. Geração ACE sessão 9b604707f35d466089d059fb075cc8db, 179,56 s em 128,75 s, seed 123, 167 BPM e Si bemol maior planejados, streaming, midpoint 16, letra completa com tags de arranjo e pedido de harmonias femininas. Preservados WAV original (-16 LUFS, -0,6 dBTP) e WAV com tratamento +3 dB (-13,1 LUFS, -1,2 dBTP) em L:/BrazilHeroes/Musicas. Conversão MP3 320 kbps, 44,1 kHz, estéreo, validada por decodificação. Script tools/studio123_full.py e recibo JSON local. Fundador disse que a música ficou boa e autorizou incluir V04 no GitHub privado. Não interpretar como confirmação da segunda voz ou autorização de lançamento público.

## V05 — hipótese de volume percebido nos áudios vocais (14/12/2026)

**Retorno adicional:** após a recomendação de ouvir V03-Luna-loud-plus3.wav, o fundador relatou que a introdução instrumental começa abafada. A melhora em studio42 +3 não deve ser generalizada para a V03. O abafamento percebido antes da entrada vocal indica que a presença da voz naquele instante não é condição necessária para o problema. Ainda pode haver influência do condicionamento global do arranjo vocal. Priorizar a comparação de 03-luna-estereo-original.wav com 04-luna-estereo-ampliado.wav em V04-Stereo-AB, já disponíveis e com loudness igualado, antes de repetir ganho ou EQ.

**Resultado auditivo positivo:** o fundador avaliou `studio42-loud-plus3.wav` e relatou que teve um bom resultado, em contraste com o studio42 original, anteriormente rejeitado por abafamento. Este é o primeiro tratamento de loudness da V05 com retorno positivo. Preservar como referência vocal candidata, sem ainda homologar o master ou concluir que o ganho sozinho explica a melhora (a versão inclui proteção de picos). Priorizar a audição de V03-Luna-loud-plus3.wav e a comparação com studio42-linear-plus1.wav.

Solicitação do fundador: elevar moderadamente o loudness dos renders com pedido de voz para verificar se a percepção de abafamento vem de uma redução de volume. Testes locais em `L:/BrazilHeroes/Benchmarks/V05-Loudness/`, reproduzíveis com [tools/loudness_probe.py](../tools/loudness_probe.py). Cinco arquivos completos com ganho nominal de +3 dB, PCM 48 kHz/24 bits estéreo, sem EQ nem modificação intencional de largura estéreo. Proteção de picos por limitador com oversampling 4x, teto -1,2 dB, sem makeup automático; medição EBU R128 após exportação. Além disso, studio42-linear-plus1.wav usa somente ganho linear +1 dB, sem limitador.

| Fonte | LUFS-I original | LUFS-I +3 dB | dBTP resultante | LUFS 0–15 s original | LUFS 15–30 s original |
|---|---:|---:|---:|---:|---:|
| V02 | -16,0 | -13,1 | -1,2 | -20,5 | -16,7 |
| V03 Luna | -16,0 | -13,0 | -1,2 | -20,9 | -17,8 |
| studio42 | -16,0 | -13,0 | -1,2 | -16,6 | -16,8 |
| studio123 | -16,0 | -13,0 | -1,2 | -16,7 | -16,4 |
| steps32 | -16,0 | -13,0 | -1,2 | -16,6 | -16,8 |

Referência .wav: -16,0 LUFS em 15 s. Whole aprovado instrumental: -16,4 LUFS nos primeiros 15 s e -16,7 nos 15 s seguintes. V02/V03 têm introduções mais baixas que a referência, mas studio42, rejeitado por abafamento, está próximo de whole nesse intervalo. Não há evidência de que o volume necessariamente diminua na entrada da voz: os intervalos medidos não foram anotados como vocais/instrumentais. Loudness igual não garante a mesma percepção de clareza.

Teste linear studio42: -15,0 LUFS, -1,5 dBTP. Comparar original, linear +1 e loud +3; comparar V03 original e V03-Luna-loud-plus3.wav. Os testes +3 incluem limitação de picos, portanto não isolam perfeitamente o ganho. Avaliação auditiva pendente; não elevar o volume de reprodução dos fones indiscriminadamente. Manifesto JSON local contém os filtros e resultados. Nenhum master foi modificado e nada publicado.

## Laboratório de qualidade — referência limpa e geração V04

### Estéreo e avaliação auditiva de whole.wav (14/12/2026)

O fundador aprovou a qualidade estéreo de whole.wav: instrumental claro, bateria no final, som presente nos dois ouvidos, sem voz audível. O pedido incluía Caio e Luna, mas a realização vocal falhou na audição relatada. Aprovação somente da qualidade sonora, não da música completa. Na comparação direta, rejeitou studio42.wav por apresentar abafamento desde o início. Ambos compartilham exatamente os mesmos 1.117 tokens musicais; a diferença de renderização (whole-song versus streaming) é uma pista experimental forte, sem ainda identificar qual componente do renderizador causa o problema.

Todos os WAVs examinados têm dois canais. Na medição de início em janelas de 10 ms acima de -50 dBFS RMS, os dois canais começam juntos na referência, V03 e whole. A diferença principal medida é a largura estéreo, não a ausência de um canal. Mid=(L+R)/2; Side=(L-R)/2.

| Arquivo | Correlação L/R primeiros 2 s | Side/Mid primeiros 2 s (dB) | Side/Mid primeiros 15 s (dB) |
|---|---:|---:|---:|
| .wav (referência) | 0,539 | -5,15 | -5,89 |
| V02 | 0,903 | -12,61 | -12,09 |
| V03 Luna | 0,840 | -10,33 | -13,02 |
| studio42.wav | 0,824 | -10,16 | -10,19 |
| whole.wav | 0,672 | -7,07 | -6,91 |
| gold45.wav | 1,000 (arredondado) | -37,84 | -7,74 |

Nos primeiros 15 s a diferença RMS L/R é de apenas 0,11 dB na referência, 0,23 dB na V03 e 0,06 dB em whole. A referência e whole têm maior energia lateral relativa. Largura estéreo não é, isoladamente, prova de qualidade.

Teste controlado de largura estéreo em `L:/BrazilHeroes/Benchmarks/V04-Stereo-AB/`: cinco WAVs de 15 s, 48 kHz/24 bits, todos medidos a -18 LUFS, sem EQ. Script [tools/stereo_probe.py](../tools/stereo_probe.py) e manifesto JSON local. 00 referência limpa; 01 whole original; 02 whole com Side reduzido pela metade (-6 dB); 03 Luna original; 04 Luna com Side dobrado (+6 dB). Mid preservado antes do ajuste de loudness. Picos verdadeiros respectivos -2,0, -4,5, -4,4, -2,2 e -3,0 dBTP. Comparar 01/02 e 03/04 para isolar a largura estéreo; não considerar o alargamento artificial uma solução aprovada. Próximo objetivo: reproduzir a clareza de whole com vocais efetivos de Caio e Luna.

**Decisão artística do fundador:** os quatro WAVs A/B/C/D da investigação V03 foram ouvidos rapidamente e todos continuam abafados. O primeiro áudio `L:/BrazilHeroes/Benchmarks/.wav` é a referência de clareza, volume percebido e definição dos instrumentos. Não tratar EQ, redução de bits ou aumento de volume como solução homologada.

### Diagnóstico

- Referência original: 15 s, 48 kHz/24 bits estéreo, seed 42, sessão `441e573c526942348ed26a3f11a6ad43`. SHA-256 `f7dd61d031c970d3bd427762c83c24289c2831f1f130e82ef13de73244ac7c38`, idêntico a `SMOKE-REPLICA-15s.wav`. Prompt original: Energetic melodic alternative rock, distorted electric guitars, driving bass, live drums, instrumental, 160 BPM. Plano: 167 BPM, Si bemol maior, guitarras entrelaçadas limpas/levemente chorused, arpejos, guitarra base overdriven e bateria precisa.
- Referência e V03 têm o mesmo formato e loudness integrado (-16 LUFS). A referência tem 43,93% da energia entre 20–250 Hz, 16,48% entre 2–4 kHz e correlação estéreo 0,590. V03: 53,94%, 6,25% e 0,881. A região 8–16 kHz é até mais forte na V03 (5,65% contra 0,68%); o problema não se resume à falta de agudos. São indicadores de balanço espectral e largura, não uma medida absoluta de qualidade.
- V02 nos primeiros 15 s: 18,86% de energia em 2–4 kHz; entre 30–45 s: 5,98%. V03 já começa com 10,70% e chega a 3,68% entre 75–90 s. A perda de presença ocorre durante a música, mas os arranjos e vocais também mudam; não atribuir causalidade somente ao streaming.
- Código instalado ACE em `6a0c54c`, sem alterações locais: LM 8-bit/vLLM, loop depth 2, DiT PyTorch CUDA, midpoint 16 intervalos (32 avaliações), guidance 1, streaming de 768 frames/30,72 s. O modelo planeja e cria tokens; DiT renderiza latentes; decoder sintetiza 48 kHz estéreo. A documentação oficial de prompting recomenda notas de arranjo nos tags da letra. A opção whole-song desliga streaming; API permite BPM, tonalidade, sampler, steps, CFG e sampling.
- Issue pública [#17](https://github.com/ACE-Music/ACE-Music-V1-Flash/issues/17) relata colapso de tokens em Windows/NVIDIA com INT8/streaming, sintoma diferente do abafamento. Nos checkpoints locais, V03 tem 4.493 tokens musicais com repetição consecutiva máxima de 2; referência 375 tokens e máximo de 1. Não há evidência desse colapso na V03.

### Seis novas gerações controladas

Pasta `L:/BrazilHeroes/Benchmarks/V04-Quality/`, WAVs completos, decodificados integralmente com FFmpeg, loudness medido -16 LUFS em todos. Cada WAV tem um JSON de recibo da API com sessão, parâmetros e duração do processo. Script versionado: [tools/quality_probe.py](../tools/quality_probe.py). Nenhum original substituído. Nenhum teste publicado externamente.

| Arquivo | Variação | Duração s | 2–4 kHz % | Correlação estéreo | Tempo s |
|---|---|---:|---:|---:|---:|
| studio42.wav | Prompt de estúdio, Caio/Luna, tags por seção, seed 42 | 44,68 | 5,61 | 0,787 | 30,20 |
| studio123.wav | Mesmo pedido, seed 123 | 45,00 | 5,36 | 0,857 | 30,17 |
| steps32.wav | studio42, midpoint 32 intervalos (64 avaliações) | 44,68 | 5,62 | 0,785 | 44,25 |
| gold45.wav | Prompt instrumental original, seed 42, 45 s solicitados | 44,80 | 9,20 | 0,794 | 30,31 |
| instrumental.wav | Prompt studio42 sem vocais/letra | 45,00 | 10,14 | 0,735 | 28,14 |
| whole.wav | studio42, renderização integral sem streaming | 44,68 | 7,46 | 0,655 | 24,12 |

Comparações controladas: studio42, steps32 e whole têm a mesma sequência de 1.117 tokens musicais quando comparados com studio42. Dobrar os intervalos do solver não alterou materialmente o balanço espectral; whole-song aumentou a presença medida e reduziu a correlação entre canais, com a mesma composição tokenizada. Isso merece audição prioritária, não prova melhora perceptiva. gold45 mudou tonalidade planejada (Dó sustenido maior), logo não é uma extensão literal do áudio de 15 s. A referência original continua superior no indicador de presença, sem que se possa extrapolar um resultado instrumental de 15 s para um dueto inteiro. Os novos testes aguardam audição humana.

### Caminho para padrão profissional

1. Aprovar a qualidade de origem em amostras curtas de estúdio (voz clara, guitarra definida, baixo sem excesso, bateria com ataque, estéreo consistente). Priorizar ouvir whole.wav, depois studio42.wav e instrumental.wav, comparando com .wav. Usar seleção de seeds, arranjos menos densos e tags de voz por seção. Preservar letra e referências originais; testar planejamento ABC quando a melodia precisar ser fixada.
2. Validar a opção whole-song em duração integral somente após verificar recursos: GPU observada ~13,7–14,1 GiB usados de 16 GiB com serviço residente. O teste de 45 s foi concluído; 180 s não foi homologado.
3. Isolar precisão do decoder com os mesmos latentes salvos (FP16 atual por padrão CUDA versus FP32, opção ACEMUSIC_DECODER_HALF=0) em ambiente separado quando houver memória. Testar precisão do LM e encoders de texto (ACEMUSIC_ENCODER_BITS=0/4/8) apenas com configuração controlada, sem reinstalar ou interromper o serviço atual sem necessidade. Não confundir quantização de modelos com resolução PCM.
4. Se o mix gerado continuar ruim, comparar MiniMax Music 3 já instalado e outros motores locais com a mesma letra e critérios. Depois de selecionar a melhor geração, avaliar separação de stems com [Demucs](https://github.com/facebookresearch/demucs) (vocais, baixo, bateria, outros), edição de mix e masterização própria. Separação estimada não equivale a multitrack original e pode acrescentar artefatos.
5. Avaliar automaticamente como auxílio, não substituição de audição: [AudioBox Aesthetics](https://github.com/facebookresearch/audiobox-aesthetics), Production Quality; [SongEval](https://huggingface.co/datasets/ASLP-lab/SongEval), estrutura e musicalidade. Verificar instalação/licença e comparar com o padrão BRH antes de selecionar por score.

Referências: [documentação e código do ACE](https://github.com/ACE-Music/ACE-Music-V1-Flash), [resultados e variações de benchmark](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md). A meta é produção profissional, não quantidade de faixas. Não considerar master aprovado antes de audição em fones, caixas e celular.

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

### Método de composição — melodia antes da letra

Direção aprovada pelo fundador em 14/12/2026, inspirada na técnica de adaptação ao português associada à Calcinha Preta: criar primeiro uma base instrumental e uma melodia vocal **originais**, depois encaixar o texto em português. Preservar a prosódia musical: acentos tônicos, número de sílabas cantadas, duração de vogais, respirações e rimas devem servir às frases melódicas. Usar vocalizações provisórias quando necessário. Validar a melodia e a interpretação antes da letra definitiva; confirmar que uma eventual regeneração preserva a melodia, sem presumir que a mesma seed assegure isso. Não reproduzir riffs, melodias, letras ou gravações de terceiros.

### BRH-002 — direção inicial

Na avaliação auditiva do fundador, BRH-001 ficou mais próxima da energia melódica de *Rewrite* do que da introdução de baixo de *Haruka Kanata*. Trata-se de uma percepção do fundador, não de uma comparação acústica medida. Para a segunda faixa, priorizar Ícaro: introdução com riff de baixo original, isolado, forte e definido; bateria e guitarras entram posteriormente. Primeiro teste instrumental local de cerca de 30 s; somente após sua aprovação desenvolver a melodia vocal e encaixar a letra. Não publicar amostras ou composição inédita sem autorização. Os parâmetros de geração e os candidatos ficam no ambiente local.

A ordem definitiva, a quantidade de faixas, a capa final e a data exata de lançamento serão definidas durante a produção. A arte acima é uma proposta visual provisória. Não há lançamento público confirmado.

Cinco personagens fictícios, com estética anime rock, paleta verde, amarelo, preto e creme e referências à bandeira brasileira nas roupas. Os nomes e a função da quinta integrante são propostas para aprovação. As identidades vocais ainda estão em desenvolvimento.

- [Letra integral de trabalho](../letras/BRH-001-v01.txt)
- [Página anterior completa (histórico)](https://github.com/alvarolordelo/brazilian-heroes/blob/d56c52ed1e7de23b3a982899e56085b20540d67f/README.md)
