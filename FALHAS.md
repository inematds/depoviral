# FALHAS

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-16 | a tradução EN veio com uma palavra em coreano no meio da frase | depois do `inema-traduz`, `grep -nP` por caracteres não latinos nas páginas en/ e es/ | infra |
| 2026-12-16 | guia prometia crédito e aviso "o tempo todo", música separada e omitia o inemavox | conferir cada promessa de tela contra `motor/palco.html` e os vídeos antes do revisor | prompt |
| 2026-12-16 | guia dizia que a manchete "A IA destruiu meu futuro" foi "tirada da boca dela"; é o título do vídeo da Emily, ela não fala a frase | conferir toda aspa do guia em `ref/tr/transcript.txt`; texto corrigido nas 3 línguas | prompt |
| 2026-12-14 | lives3: distribuição TikTok/Instagram parou com o token do `gh` vencido | `gh auth login` + `yt-pubx distribuir --canal lives3 <id>` | infra |
| 2026-12-13 | manchete cortada na borda: o texto foi medido antes de a fonte carregar | `render.mjs` espera `document.fonts.load('100px M')` e falha se não carregar | infra |
| 2026-12-13 | crédito "História de Emily Hong" sobre a opinião do Nei | rótulo ANÁLISE/OPINIÃO pelos cartões e por `op=` no roteiro | prompt |
| 2026-12-13 | legenda "inema ponto" no lugar de inema.club | troca de "inema ponto club" no alinhamento da legenda | prompt |
