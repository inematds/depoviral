"""Tradutora freelancer do canal Midlife Crisis Diaries (Reino Unido). Original em inglês, voz feminina.
lives3: voz original com legenda em português. lives1: dublado (voz genérica feminina) por cima do original baixinho.
Um plano só (jardim); cortes do original em 69,87 · 94,83 · 115,27 · 253,07 · 380,33 s: nenhum trecho ou cena cruza um deles."""
PESSOA = dict(nome="Midlife Crisis Diaries", data="27/02/2026")
TIT = "Trechos: “AI took my job as a translator. I'm starting over at 39”<br>Midlife Crisis Diaries, YouTube, 27/02/2026"
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>' + TIT
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
D = lambda ini, fim, foco, *frases: dict(tipo="clip", ini=ini, fim=fim, foco=foco, dub=" ".join(frases), frases=list(frases), leg=[])
VIDEOS = {
 "lives3": dict(
  fim='<div class=p>QUANTO DA SUA RENDA DEPENDE DE <span class=y>UM CLIENTE SÓ</span>?</div>' + CRED + '</div>', cauda=3.5,
  manchete=["“A IA", "TIROU MEU", "TRABALHO", "DE TRADUTORA”"],
  faixas=[(0, "", "TRADUTORA SEM CLIENTES"), (1, "E os sinais", "OS SINAIS ANTES"), (7, "Agora, a minha", "O QUE FAZER HOJE")], blocos=[
  C(2.30, 11.26, .5, (2.30, "Sou tradutora credenciada,"), (4.10, "com mais de 15 anos de experiência,"), (7.40, "e a IA tirou meu trabalho."), (9.44, "Tirou o meu sustento.")),
  N("Ela é tradutora, formada em Cambridge, e há mais de dez anos trabalha por conta própria, para agências. Ninguém demitiu essa tradutora: ela foi perdendo clientes. E os sinais vieram antes:",
    ("", "@17.9,21.9,.5", "TRADUTORA", "DE CAMBRIDGE"), ("e há mais", "@42.0,45.6,.5", "POR CONTA", "PRÓPRIA"), ("Ninguém demitiu", "@57.9,62.4,.5", "NINGUÉM DEMITIU", "PERDEU CLIENTES")),
  C(78.12, 85.68, .5, (78.12, "No começo foi devagar, aos poucos."), (80.90, "Alguns clientes começaram"), (82.40, "a me mandar menos trabalho"), (84.00, "e depois, nenhum.")),
  N("Um cliente avisou que estava testando inteligência artificial. Depois, outro trocou a tradução dela por tradução automática com IA. Era uns trinta por cento da renda. Até que, em fevereiro:",
    ("", "@86.1,89.1,.5", "SINAL 1", "TESTANDO IA"), ("Depois, outro", "@99.2,102.2,.5", "SINAL 2", "TROCOU POR IA"), ("Era uns trinta", "card", "30%", "DA RENDA")),
  C(122.24, 132.18, .5, (122.24, "Aquela agência de tradução"), (123.60, "era uns 80% da minha renda"), (126.50, "e, da noite pro dia,"), (128.70, "literalmente da noite pro dia,"), (130.30, "parei de receber trabalho.")),
  N("Ela escreveu para a agência, perguntando o que estava acontecendo. Olha a resposta:",
    ("", "@134.5,139.2,.5", "ELA", "PERGUNTOU")),
  C(142.82, 151.80, .5, (142.82, "Eles estavam automatizando"), (144.40, "a distribuição dos trabalhos"), (146.00, "e, por algum motivo,"), (148.10, "parei de receber trabalho."), (149.82, "O algoritmo não foi com a minha cara.")),
  N("Ela não sabe o que mudou do outro lado. A agência só disse que estava automatizando com inteligência artificial. Ela baixou o preço, como a agência sugeriu, e nada. E ela conta que a economia do Reino Unido também não ajuda quem procura emprego. Agora, a minha opinião: faça três coisas hoje. Um: anote quanto da sua renda vem de cada cliente. Dois: quando o trabalho diminuir, pergunte logo o que mudou. Três: faça uma tarefa sua com a inteligência artificial e veja onde ela erra. Tem curso grátis no inema ponto club, direto na internet. E me conta: quanto da sua renda depende de um cliente só?",
    ("", "@175.0,179.0,.5", "SEM SABER", "O QUE MUDOU"), ("A agência só", "card", "A AGÊNCIA", "AUTOMATIZOU", "COM IA"), ("Ela baixou", "@152.1,155.1,.5", "BAIXOU", "O PREÇO"), ("E ela conta", "@492.0,497.0,.47", "ECONOMIA", "FRACA"), ("Agora, a minha", "card", "MINHA", "OPINIÃO"), ("Um: anote", "card", "1", "QUANTO VEM", "DE CADA UM"), ("Dois: quando", "card", "2", "PERGUNTE", "LOGO"), ("Três: faça", "card", "3", "TESTE A IA", "NA SUA TAREFA"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "QUANTO DEPENDE", "DE UM SÓ?"), op="Agora, a minha"),
 ]),
 "lives1": dict(
  fim='<div class=p>O QUE <span class=y>SÓ VOCÊ</span> SABE ENSINAR?</div>' + CRED + ' · dublado em português</div>', cauda=3.5,
  manchete=["A IA LEVOU", "A RENDA DELA", "AOS 39"],
  faixas=[(0, "", "RECOMEÇAR DEPOIS DA IA"), (5, "", "O QUE ELA ESTÁ TENTANDO"), (7, "Para mim", "USE A IA A SEU FAVOR")], blocos=[
  D(7.52, 15.10, .5, "A IA tirou meu trabalho.", "A IA tirou meu sustento.", "E agora, aos trinta e nove anos,", "me vejo começando do zero."),
  N("Ela é tradutora, formada em Cambridge, e trabalhava por conta própria para agências. Um cliente trocou a tradução dela por IA. Na agência que pagava a maior parte da renda, a IA passou a distribuir os trabalhos e, por um motivo que ela não sabe, o trabalho parou de chegar. Mas olha o que ela pensa da IA:",
    ("", "@18.5,23.0,.5", "TRADUTORA"), ("Um cliente", "@103.0,106.0,.5", "TROCOU", "POR IA"), ("Na agência", "card", "80%", "DA RENDA"), ("a IA passou", "@140.0,142.8,.5", "A IA", "DISTRIBUI"), ("por um motivo", "@146.4,149.4,.5", "O TRABALHO", "PAROU"), ("Mas olha", "@250.0,252.9,.5")),
  D(254.66, 264.12, .48, "Acho que a inteligência artificial consegue fazer", "o meu trabalho melhor do que eu,", "em muitos aspectos.", "Ou talvez nem melhor,", "mas com certeza muito mais rápido", "e bem mais barato."),
  N("Ela não culpa a ferramenta. Ela entende a conta de quem contrata. E, com a renda perto de zero, decidiu não parar:",
    ("", "card", "ELA NÃO", "CULPA A IA"), ("Ela entende", "@279.0,282.0,.48", "A CONTA", "DA EMPRESA"), ("E, com a renda", "@411.2,414.0,.47")),
  D(415.20, 423.98, .47, "Eu me recuso a simplesmente", "me encolher e desistir.", "Isso nem é uma opção.", "Eu me recuso a ser vítima.", "Tenho que acreditar", "que vou achar um caminho."),
  N("Ela já mandou currículo para algumas vagas, mas conta que não está fácil, com muita gente procurando emprego. Então ela disse que ia apostar em criar conteúdo:",
    ("", "@486.8,489.8,.47", "MANDOU", "CURRÍCULO"), ("mas conta", "@492.0,495.0,.47", "NÃO ESTÁ", "FÁCIL"), ("Então ela", "@523.7,526.7,.47", "CRIAR", "CONTEÚDO")),
  D(527.96, 536.00, .47, "Eu tenho voz.", "Todo mundo tem.", "Eu tenho personalidade.", "Todo mundo tem.", "A inteligência artificial não copia isso.", "Assim espero."),
  N("Ela tem um canal que ensina pais a criar filhos em mais de uma língua. Em fevereiro, quando gravou, ela contava que o canal ainda não era monetizado. Para mim, a lição é esta: a IA faz a tarefa, mas a sua experiência e o seu jeito de explicar continuam seus. Use a IA a seu favor. Hoje, escreva uma coisa que você sabe ensinar. Depois, peça para a IA três ideias de vídeo curto sobre isso. Aí grave a primeira, com a sua voz. Tem curso grátis no inema ponto club, direto na internet. E me conta: o que só você sabe ensinar?",
    ("", "@536.4,539.4,.47", "UM CANAL", "PARA PAIS"), ("Em fevereiro", "@164.0,167.5,.5", "CANAL AINDA", "SEM RENDA"), ("Para mim", "card", "A IA FAZ", "A TAREFA"), ("mas a sua", "@541.3,544.3,.47", "A SUA", "EXPERIÊNCIA"), ("Use a IA", "card", "USE A IA", "A SEU FAVOR"), ("Hoje, escreva", "card", "1", "O QUE VOCÊ", "SABE ENSINAR"), ("Depois, peça", "card", "2", "3 IDEIAS", "COM A IA"), ("Aí grave", "card", "3", "GRAVE COM", "A SUA VOZ"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "O QUE SÓ", "VOCÊ ENSINA?"), op="Para mim"),
 ]),
}
if __name__ == "__main__":
    for k, v in VIDEOS.items():
        f = [b["fala"] for b in v["blocos"] if b["tipo"] == "nei"]; c = sum(b["fim"] - b["ini"] for b in v["blocos"] if b["tipo"] == "clip")
        print(k, sum(map(len, f)), "caracteres do Nei", [len(x) for x in f], round(sum(map(len, f)) / 18), "s +", round(c), "s de trechos =", round(sum(map(len, f)) / 18 + c), "s")
