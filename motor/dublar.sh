#!/usr/bin/env bash
# dublar.sh <edição> [pasta, padrão dub]: dub/segs.json → dub/seg_000N.wav (Chatterbox local, voz bella) + tempo das palavras
set -e; R="$(cd "$(dirname "$0")" && pwd)"; cd "$1/${2:-dub}"
~/projetos/wifi/scripts/gpu-fila depoviral-voz -- ~/miniconda3/envs/chatterbox/bin/python3 ~/projetos/inemavox/chatterbox_tts_worker.py --segments-json segs.json --workdir . --lang pt --ref "${VOZ:-$HOME/projetos/timesmkt3/media/voice-refs/bella.wav}" --output-json res.json --cfg-weight 0.5 --exaggeration 0.6 > tts.log 2>&1
n=1; for f in seg_0*.wav; do python3 "$R/palavras.py" $f p$n.json pt; python3 -c "import json;print(' '.join(x['word'].strip() for x in json.load(open('p$n.json'))))"; n=$((n+1)); done
