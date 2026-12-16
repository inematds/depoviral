# FALHAS

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-14 | lives3: distribuição TikTok/Instagram parou com o token do `gh` vencido | `gh auth login` + `yt-pubx distribuir --canal lives3 <id>` | infra |
| 2026-12-13 | manchete cortada na borda: o texto foi medido antes de a fonte carregar | `render.mjs` espera `document.fonts.load('100px M')` e falha se não carregar | infra |
| 2026-12-13 | crédito "História de Emily Hong" sobre a opinião do Nei | rótulo ANÁLISE/OPINIÃO pelos cartões e por `op=` no roteiro | prompt |
| 2026-12-13 | legenda "inema ponto" no lugar de inema.club | troca de "inema ponto club" no alinhamento da legenda | prompt |
