"""Anya Nova: perda (lives3, voz original com legenda) e reação (lives1, dublado). clip = trecho do original; nei = fala do avatar.
Anya não marca gênero ao falar de si: nenhuma fala, legenda ou dublagem marca.
A função vem da descrição do vídeo (ref/info.json): "I worked in an analytical role"."""
PESSOA = dict(nome="Anya Nova", data="01/11/2026")
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
D = lambda ini, fim, foco, *frases: dict(tipo="clip", ini=ini, fim=fim, foco=foco, dub=" ".join(frases), frases=list(frases), leg=[])
# foco que acompanha o rosto sem degrau: pontos (segundos na tela, foco), ligados em linha reta (o motor usa como expressão do crop)
SEGUE = lambda *p: "".join(f"if(lt(t,{b}),{x}+({y - x:.4f})*(t-{a})/{b - a:.4f}," for (a, x), (b, y) in zip(p, p[1:])) + str(p[-1][1]) + ")" * (len(p) - 1)
F = lambda pergunta, extra="": f'<div class=p>{pergunta}</div><div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “AI took my job.”<br>Anya Nova, YouTube, 01/11/2026{extra}</div>'

VIDEOS = {
 "lives3": dict(
  fim=F('SE FALTASSEM <span class=y>DOIS DIAS</span> DE TRABALHO, O QUE VOCÊ FARIA PRIMEIRO?'), cauda=3.5,
  manchete=["“A IA", "TIROU MEU", "EMPREGO”"],
  faixas=[(0, "", "PERDEU A VAGA PARA A IA"), (3, "", "O SINAL NO TELEFONE"), (6, "", "O QUE FAZER HOJE")], blocos=[
  C(11.4, 18.1, .54, (11.4, "Eu falei que talvez fosse"), (13.6, "perder meu emprego para a IA."), (16.3, "E perdi.")),
  N("Anya Nova trabalhava com análise. Num vídeo anterior, já tinha contado que podia perder a vaga para a inteligência artificial. E aconteceu. Este depoimento é de uma quinta-feira. O último dia era a sexta. Olha o que restou de trabalho depois do aviso:",
    ("", "@433.6,435.6,.52", "TRABALHAVA", "COM ANÁLISE"), ("Num vídeo", "@119.5,123.5,.5", "JÁ TINHA", "AVISADO"), ("que podia", "@284.5,286.7,.5", "PODIA PERDER", "A VAGA"), ("E aconteceu", "card", "E", "ACONTECEU"), ("O último dia", "card", "ÚLTIMO DIA:", "SEXTA"), ("o que restou", "@405.1,407,.45", "O QUE RESTOU", "DE TRABALHO?")),
  C(197.25, 203.1, .53, (197.25, "Ainda tive que trabalhar,"), (198.8, "tanto faz,"), (200.1, "mas são só mais dois dias"), (202.2, "depois que me avisaram.")),
  N("Mais dois dias de trabalho, e acabou. O vídeo não explica como a IA entrou nessa função, então eu não vou inventar. Mas tem um sinal que Anya percebeu fora do trabalho, num telefonema:",
    ("", "card", "MAIS", "DOIS DIAS"), ("O vídeo não", "card", "O VÍDEO", "NÃO EXPLICA"), ("entrou nessa", "@287,290.4,.55"), ("Mas tem um", "card", "O SINAL", "FORA DO", "TRABALHO")),
  C(65.4, 71.1, .52, (65.4, "Precisei ligar para"), (66.2, "um escritório de advocacia"), (67.5, "e quem me atendeu"), (69.4, "foi um robô de IA.")),
  C(141.5, 150.8, .5, (141.5, "Aquilo era o emprego de alguém."), (143.3, "Uma pessoa na recepção,"), (145.2, "no atendimento,"), (148.7, "não tem emprego ali.")),
  N("Esse é o sinal que eu quero que você veja. Pra mim, a vaga começa a sumir antes da demissão. Começa quando a tarefa já sai sem ninguém. Então faz três coisas. Um: escreve as tarefas que você repete toda semana. Dois: testa uma delas numa IA e anota onde ela erra. Três: põe no currículo os problemas que você resolve, não só o nome do cargo. Se você já perdeu o emprego, começa pelo três.",
    ("", "@390,393.5,.4", "PRESTE", "ATENÇÃO"), ("Pra mim", "card", "ANTES DA", "DEMISSÃO"), ("Começa quando", "@264.6,266.8,.6", "A TAREFA SAI", "SEM NINGUÉM"), ("Um escreve", "card", "1", "LISTE O QUE", "VOCÊ REPETE"), ("Dois testa", "card", "2", "TESTE NA IA", "ANOTE OS ERROS"), ("Três põe", "card", "3", "CURRÍCULO", "NOVO"), ("que você resolve", "card", "MOSTRE", "O QUE VOCÊ", "RESOLVE"), ("Se você já", "@631.5,635,.7", "JÁ PERDEU?", "COMECE PELO 3"), op="Esse é o sinal"),
  N("Tem curso grátis no inema ponto club, direto na internet. E me conta: se te avisassem hoje que faltam dois dias de trabalho, o que você faria primeiro?",
    ("", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "E SE FOSSE", "COM VOCÊ?"), ("o que você", "card", "O QUE FARIA", "PRIMEIRO?")),
 ]),
 "lives1": dict(
  fim=F('VOCÊ <span class=y>EVITA</span> A IA OU JÁ USA NO TRABALHO?', " · dublado em português"), cauda=3.5,
  manchete=["PERDEU O", "EMPREGO E", "DIZ: “ODEIO", "A IA”"],
  faixas=[(0, "", "PERDEU A VAGA PARA A IA"), (4, "", "DÁ PARA FUGIR DA IA?"), (6, "Faz assim", "USE A SEU FAVOR")], blocos=[
  D(24.7, 28.8, .52, "Agora estou sem emprego,", "por tempo indeterminado."),
  D(83.3, 91.0, .53, "A IA está em todo lugar,", "e eu odeio isso.", "Odeio com todas as forças."),
  N("Anya Nova trabalhava com análise e conta que perdeu o emprego para a inteligência artificial. Antes mesmo da demissão, em casa já tinham parado de ver vídeo e ouvir música feita com IA. E depois dela, continua assim. Só que Anya sabe até onde essa escolha chega:",
    ("", "@434,436,.48"), ("e conta que", "card", "A VAGA", "FOI PRA IA"), ("Antes mesmo", "@397,400.5,.45", "NADA FEITO", "COM IA"), ("E depois dela", "@438,440.3,.48", "CONTINUA", "ASSIM"), ("Só que Anya", "@290.5,293.5,.4")),
  D(156.6, 167.1, .5, "Mas a maior parte do que envolve IA", "está fora do meu controle.", "Então não dá pra fazer muita coisa,", "mas vou fazer tudo o que eu puder."),
  N("Eu entendo a raiva. Mas aqui eu penso diferente. Você pode não gostar da IA e, mesmo assim, aprender a usar. Fugir da ferramenta não tira ela da empresa onde você trabalha. Agora, tem uma parte que eu assino embaixo:",
    ("", "@36,39,.52", "EU PENSO", "DIFERENTE"), ("Você pode não", "card", "NÃO GOSTA?", "APRENDA", "MESMO ASSIM"), ("Fugir da", "@279.5,283.8,.5", "FUGIR", "NÃO RESOLVE"), ("Agora tem uma", "@306.9,310.2,.5"), op="Eu entendo a raiva"),
  D(180.9, 190.5, .5, "Eu espero que a gente consiga manter", "a beleza humana da imperfeição:", "criar as próprias coisas,", "dividir com outras pessoas,", "e não com a IA."),
  N("É essa parte humana que você protege quando usa a IA do jeito certo. Faz assim hoje. Um: escolhe uma tarefa chata, que você repete toda semana. Dois: pede pra IA só o rascunho. Três: corrige e termina com o que só você sabe. A última palavra é sua. E Anya, como ficou? No último dia de trabalho, falou isto:",
    ("", "@450.6,455,.5", "A PARTE", "HUMANA"), ("Faz assim", "card", "1", "UMA TAREFA", "CHATA"), ("Dois pede", "card", "2", "IA FAZ O", "RASCUNHO"), ("Três corrige", "card", "3", "VOCÊ", "TERMINA"), ("E Anya", "@581,585,.6", "ÚLTIMO DIA"), op="É essa parte"),
  # imagem do trecho até 616,5 s, 1,24x mais lenta: depois disso a cabeça sobe e a etiqueta cobre os olhos
  dict(D(612.7, 615.2, .44, "Fora isso, eu estou bem.", "Vejo o futuro com otimismo."),
       imagens=[(612.7, 612.7, 616.5, "'" + SEGUE((0, .44), (.68, .475), (1.61, .385), (2.84, .46), (4.08, .625), (4.7, .63)) + "'", 617.4)]),
  N("Nesse vídeo ainda não tem emprego novo. Mas tem otimismo. Pra você, tem curso grátis no inema ponto club, direto na internet. E me conta: você evita a IA ou já usa no seu trabalho?",
    ("", "@631.5,635,.7", "AINDA SEM", "VAGA NOVA"), ("Pra você tem", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "VOCÊ EVITA", "OU JÁ USA?")),
 ]),
}
