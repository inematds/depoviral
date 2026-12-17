O vídeo `{{VIDEO}}` da edição `{{EDICAO}}` foi reprovado. O avatar e a dublagem JÁ ESTÃO GRAVADOS: não mude nenhuma palavra de `fala` nem de `dub`.

Em `{{EDICAO}}/roteiro.py` você pode mudar só: manchete, faixas, `vis` (cena `@` ou `card`), `leg`, `frases` (mesma soma), `foco`, `imagens`, `ini`/`fim` dos trechos, `fim`, `op`. Se o defeito for de título ou descrição, mude `pub.json`. Só o que os defeitos pedem.

Defeitos:
{{DEFEITOS}}

Olhe `rev/{{VIDEO}}-inicio.jpg`, `rev/{{VIDEO}}-folha*.jpg`, `{{VIDEO}}.montar.log`, `ref/fr/mapa*.jpg` e `ref/cortes.txt`. `motor/montar.py` mostra como cada campo é usado. Não rode render, não publique, não faça commit.
Termine rodando: `python3 -c "import sys;from pathlib import Path;sys.path.insert(0,'diario');import depoviral as d;print(d.validar(Path('{{EDICAO}}')) or 'OK')"`
