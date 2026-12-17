# PLAYBOOK — depoviral, da pasta vazia ao primeiro vídeo publicado

Para quem quer reconstruir o motor ou adaptar a outro depoimento. Cada passo diz o que criar, o comando e como conferir.

```
depoviral/
├── motor/        montar.py · palco.html · render.mjs · palavras.py · whisper.py · dublar.sh
├── heygen/       heygen-studio.mjs · heygen-estudio-baixar.mjs · heygen-perfil.mjs · heygen-login.mjs
├── bin/          enviar_bot_v3.mjs
├── assets/       trilha.mp3
├── ref/          vídeo de origem + transcrição (fora do git)
└── edicoes/<data>-<slug>/   BRIEF.md · roteiro.py · avatar/ · dub/
```

```mermaid
flowchart LR
  A[link do depoimento] --> B[baixar + transcrever]
  B --> C[tempo de cada palavra]
  C --> D[BRIEF + roteiro.py]
  D --> E{revisor do roteiro}
  E -->|ok| F[avatar HeyGen]
  E -->|ok| G[dublagem local]
  F --> H[montar.py]
  G --> H
  H --> I{revisor do vídeo}
  I -->|ok| J[bot v3 + yt-pubx]
```

## 1. Base

```bash
mkdir depoviral && cd depoviral && git init
mkdir -p motor heygen bin assets ref edicoes
npm i playwright && npx playwright install chromium
```
Conferir: `ffmpeg -version`, `node -v` (20+), `python3 -c "import yaml"`.

## 2. Origem

```bash
python3 ~/projetos/inemavox/baixar_v1.py --url "<link>" --outdir ref --quality 1080p
python3 ~/projetos/inemavox/transcrever_v1.py --in ref/video.mp4 --outdir ref/tr --whisper-model large-v3
CS_LANG=es python3 motor/palavras.py ref/video.mp4 ref/palavras.json es
```
Conferir: `ref/tr/transcript.txt` legível; nomes e siglas corrigidos à mão no BRIEF (o Whisper escreveu "la guía" no lugar de "la IA").

## 3. Escolher trechos e cenas

- Folha a cada 2 s: `ffmpeg -i ref/video.mp4 -vf "fps=1/2,scale=200:-1,drawtext=text='%{eif\:n*2\:d}':fontsize=22:fontcolor=yellow,tile=11x10" ref/fr/mapa%d.jpg`
- Cortes: `ffmpeg -i ref/video.mp4 -vf "scale=320:-1,select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*"`
- Trecho bom = a pessoa falando para a câmera, frase completa, 4 a 12 s. Cena boa para o comentário = a pessoa sem falar (andando, pensativa, trabalhando).

## 4. Roteiro (`edicoes/<slug>/roteiro.py`)

Blocos em ordem:
- `dict(tipo="clip", ini, fim, foco, leg=[(t, "legenda pt")], imagens=[(de, src_ini, src_fim, foco, ate)], dub="texto pt", frases=[...])`
- `N("fala do Nei", ("palavra que aciona", "imagem", "RÓTULO", "LINHA 2"), op="palavra")`. Imagem = `@ini,fim,foco[,zoom,y]` (cena muda do original), `card` (letra gigante), `relogio` ou um nome em `img/`.
- Por vídeo: `manchete=[linhas]`, `faixas=[(bloco, palavra, texto)]`, `fim` (cartão final), `cauda`.

Revisor do roteiro: agente novo com persona leiga + transcrição para conferir fatos.

## 5. Avatar, dublagem e montagem

```bash
echo "pedido do Nei" > edicoes/<slug>/avatar/APROVADO_HEYGEN
cd heygen && DISPLAY=:99 node heygen-studio.mjs --titulo DEPOVIRAL-<slug> --fala-arquivo ../edicoes/<slug>/avatar/<v>.txt --perfil ~/.cache/inemaccbot/perfil-heygen --template TEMPLATE-AVATAR16
node heygen-estudio-baixar.mjs --id <id> --saida ../edicoes/<slug>/avatar/<v>.mp4 --minutos 170 --intervalo 60
cd .. && motor/dublar.sh edicoes/<slug>          # só se houver dub
python3 motor/montar.py edicoes/<slug> <v> --quadros 0.05,3,10   # prévia
python3 motor/montar.py edicoes/<slug> <v>                       # vídeo
```
Conferir: folha de quadros a cada 2 s; volume `ffmpeg -af ebur128` perto de −14 LUFS; manchete inteira (o render recusa se a fonte não carregar).

## 6. Entregar e publicar

```bash
node bin/enviar_bot_v3.mjs edicoes/<slug>/<v>.mp4 "legenda"
yt-pubx publicar edicoes/<slug>/<v>.mp4 --canal <canal> --title "..." --description "$(cat descricao.txt)" --dry-run
yt-pubx publicar edicoes/<slug>/<v>.mp4 --canal <canal> --plano <plano.json>
```

## 7. Automatizar (um caso por dia)

- `diario/depoviral.py` junta os passos 2 a 6. Estado em `diario/casos.json`; cada passo pronto deixa arquivo na edição, então retomar pula o que já existe.
- Cada edição guarda a sua origem em `edicoes/<slug>/ref/` e declara `PESSOA = dict(nome=…, data=…)` no `roteiro.py`; o motor usa isso no crédito.
- As instruções de cada etapa de IA ficam em `diario/prompts/`; motor e modelo em `diario/ia.yaml`.
- `validar()` barra, sem IA, fala que não está na transcrição, visual fora da fala, duração e descrição sem crédito.
- Timers em `systemd/`: 20:30 produz, 12h às 15h confere.

Conferir: `python3 -m unittest diario/testes/test_diario.py` e `systemctl --user list-timers | grep depoviral`.

## Testes

| Teste | Comando | Esperado |
|---|---|---|
| alinhamento do avatar | `montar.py` | sai com "REPROVOU" se menos de 85% das palavras batem |
| visual fora da fala | `montar.py` | "REPROVOU: '<palavra>' não está na fala" |
| fonte | `render.mjs` | erro "fonte da manchete não carregou" |
| frases da dublagem | `montar.py` | "REPROVOU: 'frases' não somam a dublagem" |

## Lições (das revisões e do Nei, 13–14/12/2026)

- Manchete pequena foi o maior problema: letras que ocupam a largura da tela.
- Imagens geradas não ajudam; a pessoa real, sim.
- Faixa fixa no miolo ajuda quem chega no meio.
- Medir a fonte antes de encaixar o texto (a manchete saiu cortada uma vez).
- Não deixar o crédito da pessoa sobre a opinião do Nei.
