"""Xuri Fenton, ilustradora: lives3 = a perda (voz original com legenda), lives1 = a decisão (dublado em português)."""
PESSOA = dict(nome="Xuri Fenton", data="03/02/2026")
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “La IA me quitó mi trabajo así que ahora pinto cuadros”<br>Xuri Fenton, YouTube, 03/02/2026%s</div>'
FIM3 = '<div class=p>O QUE O SEU CLIENTE JÁ FAZ <span class=y>SOZINHO</span>, SEM PEDIR PARA VOCÊ?</div>' + CRED % ''
FIM1 = '<div class=p>O QUE VOCÊ FAZ QUE UMA IA <span class=y>NÃO FAZ</span> POR VOCÊ?</div>' + CRED % ' · dublado em português'
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, leg, **k: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=leg, **k)
D = lambda ini, fim, foco, frases, **k: dict(tipo="clip", ini=ini, fim=fim, foco=foco, dub=" ".join(frases), frases=frases, leg=[], **k)

VIDEOS = {
 "lives3": dict(fim=FIM3, cauda=3.5, manchete=["“A IA ME", "TIROU O", "TRABALHO”"],
  faixas=[(0, "", "ILUSTRADORA E A IA"), (2, "", "3 SINAIS ANTES"), (7, "", "O QUE FAZER HOJE")], blocos=[
  C(3.42, 10.0, .5, [(3.42, "Acho que chegamos ao ponto"), (4.7, "da história em que já não"), (5.6, "faz sentido desenhar."), (7.06, "E que o meu trabalho"), (7.66, "como ilustradora"), (8.64, "chegou ao fim.")]),
  N("Essa é a Xuri Fenton, ilustradora na Espanha. Ela fala do fim da profissão do jeito que era até agora. Não foi uma demissão: ela trabalha para clientes, e foram eles que mudaram. Olha o primeiro sinal que ela conta:",
    ("", "@10.3,14.5,.5", "ILUSTRADORA"), ("Ela fala do fim", "@36.5,41,.45"), ("Não foi", "card", "NÃO FOI", "DEMISSÃO"), ("ela trabalha", "@327.3,332.2,.45"), ("e foram eles", "card", "O CLIENTE", "MUDOU")),
  C(151.24, 156.42, .45, [(151.24, "E o cliente se diverte muito"), (153.1, "pedindo retratos ao ChatGPT"), (154.88, "e acha incríveis.")]),
  N("O cliente faz sozinho, e gosta. O segundo sinal é o preço. Escuta a conta dela:",
    ("", "@161.4,165.5,.32", "ELE FAZ", "SOZINHO"), ("O segundo sinal", "card", "SINAL 2", "O PREÇO")),
  C(712.88, 719.32, .5, [(712.88, "Porque uma ilustração minha"), (714.22, "custa 10 vezes mais"), (716.08, "do que a mensalidade"), (717.78, "para uma IA fazer.")], imagens=[(712.88, 115.2, 121.6, .35)]),
  N("O terceiro sinal está nas equipes. Ela conta que amigas de design e publicidade trabalhavam em times de dez pessoas. Hoje, com sorte, são três. E não é só a IA: ela também fala de gente que recebe menos para fazer o trabalho de cinco. Mesmo assim, a Xuri não ficou sem nenhum cliente. Ainda tem quem contrate, e ela brinca com o motivo:",
    ("", "card", "SINAL 3", "A EQUIPE", "ENCOLHE"), ("Ela conta que", "@678.5,683,.55"), ("trabalhavam", "card", "ERAM 10", "HOJE, 3"), ("E não é só", "@443.5,447,.35", "NÃO É", "SÓ A IA"), ("ela também fala", "@569.1,571.15,.5", "GANHA MENOS", "FAZ MAIS"), ("Mesmo assim", "@89,94,.25"), ("Ainda tem quem", "@895,899.5,.5", "AINDA", "CONTRATAM")),
  C(722.55, 728.1, .55, [(722.55, "Eu agradeço que ainda"), (723.5, "me contratem pela imagem."), (725.22, "Querem ficar bem"), (726.18, "diante do mundo?"), (727.1, "Me contratem, por favor.")], imagens=[(722.55, 299.0, 301.7, .5, 725.24)]),
  N("Agora, o que você pode fazer hoje. Um: pega um trabalho seu e pede igual para a IA, para ver até onde ela chega. Dois: anota o que só você entrega, como avisar o cliente quando a ideia não é boa. Três: manda essa lista para um cliente antigo e pergunta do que ele precisa. Tem curso grátis no inema ponto club, direto na internet. E me conta: o que o seu cliente já faz sozinho, sem pedir para você?",
    ("", "@755.4,759.5,.5"), ("Um", "card", "1", "TESTE A IA", "NO TRABALHO"), ("para ver até", "@304.5,308,.5"), ("Dois", "card", "2", "O QUE SÓ", "VOCÊ FAZ"), ("como avisar", "@864,868,.6"), ("Três", "card", "3", "CLIENTE", "ANTIGO"), ("e pergunta", "@97,101,.5"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "E O SEU", "CLIENTE?"), op="Agora"),
 ]),
 "lives1": dict(fim=FIM1, cauda=3.5, manchete=["“A IA TIROU", "O TRABALHO”", "ELA FOI", "PINTAR"],
  faixas=[(0, "", "A IA E A ILUSTRADORA"), (2, "", "A DECISÃO DELA"), (7, "", "FAÇA HOJE")], blocos=[
  D(68.28, 72.0, .5, ["A IA tirou o trabalho", "da gente, que vive", "de fazer desenhinhos."], imagem_desde=68.45, imagens=[(71.95, 76.05, 77.43, .39, 73.6)]),
  N("Quem diz isso é a Xuri Fenton, ilustradora na Espanha. Ela conta que o cliente agora pede a imagem para o ChatGPT. A IA não é o único aperto: ela também fala de pagamento menor e equipe reduzida. E ela não parou, ainda faz campanhas de marketing. Mas tomou uma decisão:",
    ("", "@49,53.1,.52", "XURI FENTON"), ("Ela conta", "@142.3,147,.5", "O CLIENTE", "PEDE À IA"), ("A IA não é", "card", "NÃO É", "SÓ A IA"), ("ela também fala", "@705.6,710,.45"), ("E ela não parou", "@644.3,647.7,.55", "ELA NÃO", "PAROU"), ("Mas tomou", "card", "ELA", "DECIDIU")),
  D(647.6, 657.0, .6, ["E por isso eu decidi ir,", "o mais rápido e direto possível,", "para o mundo da arte física."], imagens=[(647.6, 53.5, 59.0, .67)]),
  N("Tinta, pincel e quadro grande. O plano que ela contou em fevereiro era pintar pelo menos oito quadros até maio e fazer outra exposição. Era um plano, e o vídeo não mostra o resultado. E olha que curioso: a mesma IA já ajudou a Xuri em outra coisa:",
    ("", "@123.5,128.5,.3"), ("O plano que", "@133,135.9,.3"), ("oito quadros", "card", "8 QUADROS", "ATÉ MAIO"), ("e fazer outra", "@938.3,943,.5", "E OUTRA", "EXPOSIÇÃO"), ("Era um plano", "@875.5,880,.5", "É PLANO", "AINDA"), ("E olha", "card", "A MESMA IA", "AJUDOU")),
  D(498.12, 507.0, .7, ["Eu não entendo nada de código.", "Mas já consegui fazer coisas", "de código perguntando", "ao ChatGPT que código", "eu tenho que colar."], segura_de=506.98),
  N("Ela também teme que a IA tire da gente a capacidade de pensar. Eu concordo com o cuidado: usa a IA onde você trava, não no lugar da sua cabeça. E guarda a lição dela:",
    ("", "@169.7,173.9,.45", "O MEDO DELA"), ("Eu concordo", "card", "USE ONDE", "VOCÊ TRAVA"), ("não no lugar", "card", "NÃO NO LUGAR", "DA CABEÇA"), ("E guarda", "@83.7,87.2,.5"), op="Eu concordo"),
  D(826.0, 832.95, .55, ["Na era em que estamos,", "saber fazer trabalhos manuais", "tem muito mais poder", "e muito mais valor", "do que nunca."], imagem_desde=826.1),
  N("Você não precisa virar pintor. Começa hoje. Um: escreve o que as pessoas mais elogiam no que você faz. Dois: escolhe uma tarefa que te trava e pede para a IA explicar passo a passo. Três: confere antes de usar, porque ela erra com muita certeza. Tem curso grátis no inema ponto club, direto na internet. E me conta: o que você faz que uma IA não faz por você?",
    ("", "@780.6,783.3,.5"), ("Um", "card", "1", "SEU PONTO", "FORTE"), ("no que você faz", "@112.2,114.9,.3"), ("Dois", "card", "2", "PEÇA AJUDA", "À IA"), ("explicar passo", "@73.6,75.9,.45"), ("Três", "card", "3", "CONFIRA", "TUDO"), ("porque ela erra", "@422.8,426.2,.35"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "E VOCÊ?"), op="Você não precisa"),
 ]),
}
