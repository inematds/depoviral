# depoviral

[![depoviral](guia/assets/banner.jpg)](https://inematds.github.io/depoviral/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O depoviral transforma o depoimento real de uma pessoa, publicado na internet, num vídeo vertical de react de 1 a 3 minutos. A própria pessoa aparece falando, com a voz original e legenda em português, ou dublada em português com aviso na tela. O avatar do Nei comenta a história, e o vídeo abre com uma manchete enorme, tirada da frase ou do título mais forte dela. Serve para quem quer fazer vídeos que prendem a partir de histórias reais, sem gravar a si mesmo. O depoimento nunca é inventado: cada fala tem o link e o segundo do original.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/depoviral/guia/**

## 🎬 Vídeos feitos com o depoviral

| Vídeo | Canal | Link |
|---|---|---|
| "A IA destruiu meu futuro" (curto, 58 s) | INEMA FTD (lives3) | https://www.youtube.com/watch?v=E8Fvu1GKbuU |
| "A IA destruiu meu futuro": 3 sinais (2min35) | INEMA FTD (lives3) | https://www.youtube.com/watch?v=ajjtAqAT9ps |
| Demitida pela IA, mas agora empreendedora (1min17, dublado) | INEMA TDS (lives1) | https://www.youtube.com/watch?v=zKZDv3Xsmtc |

<!-- casos:inicio -->

| Caso do dia | Canal | Link |
|---|---|---|
| A IA tirou o emprego de Anya: depois do aviso, só mais dois dias de trabalho | INEMA FTD (lives3) | https://www.youtube.com/watch?v=PiQ3eqIO7Cg |
| Perdeu o emprego e diz que odeia a IA. Dá para fugir dela? | INEMA TDS (lives1) | https://www.youtube.com/watch?v=r0i5rRyu1mo |
| “A IA me tirou o trabalho”: os 3 sinais que esta ilustradora conta | INEMA FTD (lives3) | https://www.youtube.com/watch?v=fsm2pTuepxg |
| “A IA tirou o trabalho”: a ilustradora que decidiu ir para a tinta e o pincel | INEMA TDS (lives1) | https://www.youtube.com/watch?v=D80Z1wt9q4w |
| “Me trocaram por uma IA”: os sinais que este editor viu antes de perder o trabalho | INEMA FTD (lives3) | https://www.youtube.com/watch?v=81VuVB8RuGg |
| “A IA levou o meu trampo”: ele é editor de vídeo e continua usando IA | INEMA TDS (lives1) | https://www.youtube.com/watch?v=_xWz3Ki0PCE |
| “A IA me deixou sem trabalho”: os três sinais que vieram antes da demissão | INEMA FTD (lives3) | https://www.youtube.com/watch?v=K73dBo7lx_4 |
| Com a IA, ele chegou a trabalhar 12 horas por dia. E ficou sem emprego | INEMA TDS (lives1) | https://www.youtube.com/watch?v=-7qVipnGmus |
| “Perdi meu trabalho de redator para a IA”: os sinais que vieram meses antes | INEMA FTD (lives3) | https://www.youtube.com/watch?v=EulOkghDVlo |
| Trocado pela IA, o redator aposta no que nenhuma ferramenta copia | INEMA TDS (lives1) | https://www.youtube.com/watch?v=YHsbSZzDhSs |
| “Perdi meu emprego para a IA”: os três sinais que o desenvolvedor viu antes do corte | INEMA FTD (lives3) | https://www.youtube.com/watch?v=chiexElOS4w |
| Com a IA, ele fazia duas semanas de trabalho em dois dias. E ficou sem emprego | INEMA TDS (lives1) | https://www.youtube.com/watch?v=mFJr5sW0xUI |
| “A IA tirou meu trabalho”: os sinais que a tradutora viu antes de a renda quase zerar | INEMA FTD (lives3) | https://www.youtube.com/watch?v=NZw-UV_ihoI |
| Sem renda aos 39, a tradutora não culpa a IA e decidiu apostar na própria voz | INEMA TDS (lives1) | https://www.youtube.com/watch?v=O8EKSOQltkw |
| “Perdi meu emprego para IA”: os sinais que o editor de vídeo viu antes da demissão | INEMA FTD (lives3) | https://www.youtube.com/watch?v=oaKvHSmZvRg |
| Ele foi substituído pela IA, mas já tinha um plano B pronto | INEMA TDS (lives1) | https://www.youtube.com/watch?v=4tjGLd_SjkE |
<!-- casos:fim -->

Depoimento de origem: Emily Hong, ["La IA destruyó mi futuro en China, y la de muchos jóvenes"](https://www.youtube.com/watch?v=l6BXssmS9p0) (585 mil visualizações em 3 dias, cerca de 8 vezes a mediana do canal).

## Peça para a sua IA

> Use o projeto https://github.com/inematds/depoviral para fazer um vídeo de react de 1 minuto sobre este depoimento: <link>. Mostre primeiro o roteiro com os trechos literais e a manchete, e só gere o avatar depois do meu OK.

## O formato (o que deu certo)

- **Manchete gigante no primeiro quadro**, com a frase ou o título forte da própria pessoa, entre aspas ("A IA DESTRUIU MEU FUTURO"). Cada linha ocupa a largura da tela e a última vem numa faixa amarela.
- **Abertura como a do original**: perda na primeira frase, com o rosto da pessoa.
- **Faixa fixa no topo** depois da manchete, que muda por parte ("SINAL 1 DE 3", "O RECOMEÇO DELA", "O QUE VOCÊ PODE FAZER").
- **Imagem real da pessoa** enquanto o Nei comenta, e cartões de letra gigante para os passos. Imagem gerada por IA não entra no lugar da pessoa.
- **Crédito conforme quem fala**: "EMILY HONG · vídeo original no YouTube" quando a pessoa fala (com "dublado em português" se houver dublagem), "História de Emily Hong" quando o avatar conta a história, e "OPINIÃO" ou "ANÁLISE · Nei Maldaner" quando ele opina.

## Travas

- Depoimento real, com link, data e trecho literal (`BRIEF.md` de cada edição). O que a pessoa afirma é atribuído a ela.
- Nunca gerar o rosto da pessoa por IA, clonar a voz dela nem mexer nos lábios. Dublagem é voz genérica por cima do original baixinho, avisada na tela e na descrição.
- Revisor independente no roteiro e no vídeo antes de publicar.
- A duração alvo é cerca de 1 minuto (ou até 3 no longo), mas não reprova.

## Quanto custa

O guia e o kit são gratuitos. Você paga a assinatura do Claude Code ou do Codex e a do HeyGen, que faz o avatar: confira os preços nos sites oficiais. Transcrever, dublar e montar roda no seu computador com placa de vídeo, sem cobrança por uso.

- **🧠 IA:** Escolhe trechos, escreve o roteiro e revisa texto e vídeo. Isso gasta o limite da sua assinatura do Claude Code ou do Codex.
- **⚙️ Programa, sem IA:** Baixa o depoimento, transcreve, faz a voz da dublagem e monta o vídeo no seu computador, sem gastar o limite da assinatura.
- **🔌 Serviço externo:** HeyGen: o avatar é criado no estúdio, pela assinatura paga. A chave da API só consulta e baixa o vídeo. O envio ao Telegram é opcional.

## O que vem no kit

Este kit serve para transformar um depoimento real do YouTube num vídeo vertical de react, com a pessoa falando e o seu avatar comentando, sem você gravar. Para isso, você recebe:

**As peças principais**

- **[Montador do vídeo](motor/montar.py)**: junta trechos do depoimento, avatar, legenda e som num vídeo vertical, e para se o avatar não falou o roteiro.
- **[Palco da tela](motor/palco.html)**: desenha a manchete gigante, a faixa do topo, o crédito, os cartões e as legendas do vídeo.
- **[Marcador de palavras](motor/palavras.py)**: anota o segundo em que cada palavra foi dita, com a transcrição feita no seu computador.
- **[Dublagem em português](motor/dublar.sh)**: grava as falas traduzidas com a voz de referência que você indicar, usando o inemavox no seu computador.
- **[Envio e download do avatar](heygen)**: manda a fala ao estúdio do HeyGen, na sua conta, e baixa o vídeo do avatar quando fica pronto.
- **[Prompts de escolha, roteiro e revisão](diario/prompts)**: orienta a IA a escolher o caso, escrever o roteiro, revisar texto e vídeo e corrigir o visual.
- **[Produção de um caso por dia](diario/depoviral.py)**: busca um caso, confere as falas na transcrição e produz duas versões; pede adaptação aos seus canais.

**O que vem junto**

- **[Playbook](PLAYBOOK.md)**: mostra como construir o projeto da pasta vazia ao vídeo publicado, com o que conferir nos passos.
- **[Projetos de exemplo](edicoes)**: mostra casos já feitos, com fatos, roteiro e fala do avatar, para usar de modelo; os vídeos prontos não vêm junto.
- **[Testes da produção diária](diario/testes/test_diario.py)**: confere se o programa barra fala inventada, segundo errado, falta de crédito e título repetido.
- **[Agendadores para Linux](systemd)**: liga a produção todo dia à noite e a conferência dos vídeos publicados no começo da tarde.
- **[Trilha e envio ao Telegram](bin/enviar_bot_v3.mjs)**: traz a música de fundo e um programa que envia o vídeo a um chat do Telegram por meio de um bot; o bot não vem no kit.

---

## O processo, do início ao fim

🧠 = sessão com o Nei · ⚙️ = script · 🤖 = revisor `claude -p`/agente novo

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Pedido | o Nei manda o link do depoimento, o canal e o formato (curto, longo, dublado) | Nei |
| 2 | Baixar e transcrever | `python3 ~/projetos/inemavox/baixar_v1.py --url <link> --outdir ref --quality 1080p` e `transcrever_v1.py --in ref/video.mp4 --outdir ref/tr --whisper-model large-v3` | ⚙️ |
| 3 | Tempo de cada palavra | `CS_LANG=es python3 motor/palavras.py ref/video.mp4 ref/palavras.json es` | ⚙️ |
| 4 | Mapa de cenas | `ffmpeg -i ref/video.mp4 -vf "fps=1/2,scale=200:-1,tile=11x10" ref/fr/mapa%d.jpg` e `select='gt(scene,0.25)'` para os cortes; escolher trechos em que a pessoa fala para a câmera | 🧠 |
| 5 | Brief e roteiro | `edicoes/<data>-<slug>/BRIEF.md` (chamada + fatos com segundo) e `roteiro.py` (blocos `clip` e `nei`, visuais, faixas, manchete) | 🧠 |
| 6 | Revisor do roteiro | agente novo com persona leiga confere gancho, fatos e frases; corrigir antes do avatar | 🤖 |
| 7 | Avatar do Nei | `avatar/APROVADO_HEYGEN` + `node heygen/heygen-studio.mjs --titulo DEPOVIRAL-<slug> --fala-arquivo avatar/<video>.txt --perfil ~/.cache/inemaccbot/perfil-heygen --template TEMPLATE-AVATAR16` (tela `:99`) e `heygen-estudio-baixar.mjs --id <id> --saida avatar/<video>.mp4` | ⚙️ |
| 8 | Dublagem (opcional) | `dub/segs.json` + `motor/dublar.sh edicoes/<slug>` (Chatterbox local, voz `bella`) | ⚙️ |
| 9 | Montagem | `python3 motor/montar.py edicoes/<slug> <video>` (prévia: `--quadros 0.05,3,10`) → `edicoes/<slug>/<video>.mp4` | ⚙️ |
| 10 | Revisor do vídeo | folha de quadros (`ffmpeg … tile`) + agente novo; reprovou → corrige e pede só a conferência | 🤖 |
| 11 | Bot v3 | `node bin/enviar_bot_v3.mjs <mp4> "<legenda>"` | ⚙️ |
| 12 | Publicar | `yt-pubx publicar <mp4> --canal <canal> --title … --description … --dry-run`, depois `--plano <plano.json>`; o canal distribui no TikTok/Instagram pelo Metricool quando configurado (`yt-pubx distribuir --canal <canal> <id>` retoma) | ⚙️ |

## O processo diário (automático)

Pedido do Nei em 17/12/2026: um caso novo por dia, duas versões, meio-dia. 🤖 = `claude -p` pela assinatura, um contexto novo por etapa (`diario/ia.yaml`).

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Começar | `depoviral-diario.timer`, 20:30 → `python3 diario/depoviral.py` | ⚙️ |
| 2 | Escolher o caso | próximo da fila em `diario/casos.json`; fila vazia → busca pública do YouTube (sem API) e escolha de depoimentos em primeira pessoa; ninguém se repete | ⚙️ 🤖 |
| 3 | Preparar | baixa, transcreve, tempo das palavras, mapa de quadros | ⚙️ |
| 4 | Roteiro das duas versões | `lives3` conta a perda, `lives1` conta a virada ou a lição | 🤖 |
| 5 | Conferir a verdade | cada fala citada tem de existir na transcrição, perto do segundo indicado; crédito e link na descrição | ⚙️ |
| 6 | Revisor do roteiro | compara com o depoimento inteiro; outra causa além da IA tem de ser dita | 🤖 |
| 7 | Avatar, dublagem e montagem | estúdio HeyGen; dublagem só de voz feminina em inglês ou espanhol (a voz genérica é feminina); os outros ficam com a voz original e legenda | ⚙️ |
| 8 | Revisor do vídeo | reprovou → corrige só o visual, a fala gravada não muda | 🤖 |
| 9 | Marcar | entra no [yt-pub-x3](https://github.com/inematds/yt-pub-x3) com hora marcada: 12:00, `lives1` e `lives3` | ⚙️ |
| 10 | Depois de publicar | `depoviral-conferir.timer` (12h às 15h) põe os links nestes READMEs e no guia | ⚙️ |

Caso que não passa é descartado e a rodada tenta o seguinte (até 3). Sem vídeo aprovado, nada é publicado e o bot v3 recebe "Falhou". Acompanhar: painel do x3 → **Geração** → Depoviral.

```bash
python3 diario/depoviral.py --status          # estado de cada caso
python3 diario/depoviral.py --buscar          # o que a busca traz hoje
python3 diario/depoviral.py --caso <ID>       # produz ou retoma um caso
python3 -m unittest diario/testes/test_diario.py
cp systemd/depoviral-* ~/.config/systemd/user/ && systemctl --user daemon-reload
systemctl --user enable --now depoviral-diario.timer depoviral-conferir.timer
```

## Instalação técnica

**Pré-requisitos (Linux):** Python 3.10+, Node 20+ com Playwright (Chromium), ffmpeg, o [inemavox](https://github.com/inematds/inemavox) em `~/projetos/inemavox` (Whisper local e Chatterbox), um arquivo de voz para a dublagem (variável `VOZ`; o padrão aponta para o computador do autor), conta HeyGen com o estúdio logado (perfil do navegador), e o `yt-pubx` para publicar. A fonte Montserrat Black fica em `~/.local/share/fonts/`.

| Arquivo | O que faz |
|---|---|
| `motor/montar.py` | lê `roteiro.py`, alinha a fala do avatar ao roteiro, corta trechos e cenas do original, monta `cena.js`, renderiza e mixa o som (−14 LUFS) |
| `motor/palco.html` | o palco 1080×1920: manchete com encaixe automático, faixa fixa, crédito, cartões, relógio, legendas |
| `motor/render.mjs` | renderiza o palco quadro a quadro (Playwright) para mp4 |
| `motor/palavras.py`, `motor/whisper.py` | tempo de cada palavra pelo Whisper local |
| `motor/dublar.sh` | dublagem local (Chatterbox) |
| `heygen/` | envio e download do avatar pelo estúdio HeyGen |
| `bin/enviar_bot_v3.mjs` | manda o mp4 ao bot v3 |
| `edicoes/<data>-<slug>/` | `BRIEF.md`, `roteiro.py`, falas do avatar e da dublagem |

O vídeo de referência (`ref/`) e as mídias geradas ficam fora do git.

**Teste rápido:** `python3 motor/montar.py edicoes/2026-12-13-emily curto --quadros 0.05,5,30` gera três quadros em `edicoes/2026-12-13-emily/quadros/` (precisa de `ref/video.mp4` e `avatar/curto.mp4`).

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md).

## Licença

MIT. O depoimento de cada edição pertence ao seu autor; o depoviral só cita trechos com crédito e link.

Feito no [INEMA.CLUB](https://inema.club).
