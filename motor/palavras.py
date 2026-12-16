"""palavras.py <audio|video> <saida.json> [idioma]: tempo de cada palavra (Whisper do inemavox)."""
import json, os, sys
from pathlib import Path
os.environ["CS_LANG"] = sys.argv[3] if len(sys.argv) > 3 else "pt"
sys.path.insert(0, str(Path(__file__).parent))
import whisper
o = Path(sys.argv[2])
w = whisper.transcrever(sys.argv[1], o.parent / (o.stem + "_w"), palavras=True)
o.write_text(json.dumps(w, ensure_ascii=False))
print(len(w), "palavras", o)
