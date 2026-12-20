"""Desenvolvedor de software do canal Unplanned and Unprepared. Original em inglês, voz masculina: as duas versões com a voz
original e legenda em português (sem dublagem). Corte único do original em 301,0 s (quadro preto de 297 a 304): nenhum trecho
ou cena cruza. De 359 a 432 s é a reunião (ele olha a tela; pode haver voz da empresa): nenhum trecho dali, só cena muda.
Sem trechos com palavrão nem de 463 a 482 s (fotos dos filhos)."""
PESSOA = dict(nome="Unplanned and Unprepared", data="23/08/2026")
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “I lost my job to AI... now what?”<br>Unplanned and Unprepared, YouTube, 23/08/2026</div>'
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
VIDEOS = {
 "lives3": dict(
  fim='<div class=p>QUAL SINAL VOCÊ JÁ ESTÁ VENDO NO <span class=y>SEU TRABALHO</span>?</div>' + CRED, cauda=3.5,
  manchete=["“PERDI MEU", "EMPREGO", "PARA A IA”"],
  faixas=[(0, "", "DESENVOLVEDOR NA MIRA"), (1, "", "OS SINAIS ANTES"), (7, "Agora, a minha", "O QUE FAZER HOJE")], blocos=[
  C(326.18, 334.15, .49, (326.18, "É basicamente um corte de pessoal."), (328.18, "Acho que vão cortar"), (329.74, "uns trinta empregos"), (332.66, "na empresa toda.")),
  N("Esse é um desenvolvedor de software. Ele tinha acabado de se mudar para uma casa nova. E conta que a empresa investiu pesado em inteligência artificial. Repara no que ele mesmo diz:",
    ("", "@104,107,.5", "DESENVOLVEDOR", "DE SOFTWARE"), ("Ele tinha acabado", "@8.5,11.5,.48", "CASA NOVA"), ("E conta que", "card", "A EMPRESA", "APOSTOU", "NA IA"), ("Repara no que", "@110,113,.51")),
  C(116.5, 122.4, .5, (116.5, "E a IA está fazendo boa parte"), (119.46, "do nosso trabalho agora."), (120.74, "Aumentou minha produtividade.")),
  N("Esse foi o primeiro sinal. O segundo: nos últimos meses, a empresa garantiu que nenhum funcionário efetivo corria risco. Só que, segundo ele:",
    ("", "card", "SINAL 1", "A IA FAZ", "O TRABALHO"), ("O segundo", "@140,143,.5", "SINAL 2"), ("a empresa garantiu", "card", "“NINGUÉM", "CORRE RISCO”"), ("Só que", "@156,159,.5")),
  C(149.2, 155.1, .51, (149.2, "Mas, umas semanas atrás,"), (152.2, "acho que três desenvolvedores"), (153.98, "foram cortados.")),
  N("O terceiro sinal veio por e-mail: um convite para conversar sobre mudanças na função dele, com o chefe de tecnologia e alguém do RH. Na reunião, a empresa falou em dificuldades econômicas, não em inteligência artificial. Quem liga a perda à IA é ele, no título. Ele também cita o mercado de trabalho ruim. Na descrição, ele conta: dois dias depois, a demissão foi confirmada. Antes da reunião, ele já dizia:",
    ("", "@41.8,44.8,.5", "SINAL 3", "O E-MAIL"), ("um convite", "@52,55,.55"), ("com o chefe", "@84,87,.5", "CHEFE", "E RH"), ("Na reunião", "@380,383,.52", "“DIFICULDADES", "ECONÔMICAS”"), ("não em inteligência", "card", "NÃO FALOU", "EM IA"), ("Quem liga", "card", "A IA ESTÁ", "NO TÍTULO"), ("Ele também", "@166,169,.5", "MERCADO", "DIFÍCIL"), ("Na descrição", "card", "NA DESCRIÇÃO:", "DEMISSÃO", "CONFIRMADA"), ("Antes da reunião", "@336,339,.47")),
  C(339.1, 346.54, .51, (339.1, "Queria que a gente não tivesse comprado aquela casa."), (341.1, "Se eu soubesse que isso ia acontecer,"), (344.2, "a gente não teria comprado a casa.")),
  N("Agora, a minha opinião: não espere o e-mail. Faça três coisas hoje. Um: anote os sinais que você já vê, como a empresa apostando em IA e colegas saindo. Dois: deixe o currículo em dia enquanto ainda tem emprego. Três: veja quais tarefas suas a IA já faz e aprenda o que vem depois delas. Tem curso grátis no inema ponto club, direto na internet. E me conta: qual sinal você já está vendo no seu trabalho?",
    ("", "card", "NÃO ESPERE", "O E-MAIL"), ("Um: anote", "card", "1", "ANOTE", "OS SINAIS"), ("como a empresa", "@20,23,.5"), ("Dois: deixe", "card", "2", "CURRÍCULO", "EM DIA"), ("enquanto ainda", "@240,243,.48"), ("Três: veja", "card", "3", "O QUE A IA", "JÁ FAZ"), ("e aprenda", "@92,95,.5", "APRENDA", "O PASSO SEGUINTE"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "QUAL SINAL", "VOCÊ VÊ?"), op="Agora, a minha"),
 ]),
 "lives1": dict(
  fim='<div class=p>SE VOCÊ TIVESSE QUE MUDAR DE ÁREA AMANHÃ, <span class=y>PARA ONDE</span> IRIA?</div>' + CRED, cauda=3.5,
  manchete=["SEM EMPREGO", "NA ERA DA IA.", "E AGORA?"],
  faixas=[(0, "", "ANTES DA REUNIÃO"), (1, "", "MAIS RÁPIDO COM IA"), (7, "Para mim", "USE A IA PARA VOCÊ")], blocos=[
  C(305.6, 314.5, .49, (305.6, "Faltam cinco minutos para a reunião,"), (309.5, "a reunião que vai decidir"), (311.62, "se eu tenho emprego ou não.")),
  N("Ele é desenvolvedor de software, e gravou isso minutos antes da reunião que ia decidir o emprego dele. Na empresa dele, a inteligência artificial já faz boa parte do trabalho. E olha o ganho que ele teve com isso:",
    ("", "@316,319,.48", "DESENVOLVEDOR", "DE SOFTWARE"), ("e gravou isso", "@320,323,.5", "MINUTOS", "ANTES"), ("Na empresa", "@60,63,.5", "A IA FAZ", "BOA PARTE"), ("E olha o ganho", "@28.5,31.5,.55")),
  C(122.38, 132.38, .51, (122.38, "O trabalho que eu fazia em duas semanas,"), (126.5, "agora acho que consigo fazer em dois dias."), (131.2, "Talvez três.")),
  N("Duas semanas de trabalho em dois ou três dias. E mesmo assim, a função dele foi apontada como em risco. A empresa falou em dificuldades econômicas, e ele também cita o mercado de trabalho ruim. Na descrição, ele conta: dois dias depois, a demissão foi confirmada. Antes da reunião, ele já temia demorar:",
    ("", "card", "DUAS SEMANAS", "EM DOIS", "DIAS"), ("E mesmo assim", "@376,379,.52", "FUNÇÃO", "EM RISCO"), ("A empresa falou", "card", "MOTIVO", "DA EMPRESA:", "ECONOMIA"), ("e ele também", "@166,169,.5", "MERCADO", "DIFÍCIL"), ("Na descrição", "card", "NA DESCRIÇÃO:", "DEMISSÃO", "CONFIRMADA"), ("Antes da reunião", "@212,215,.55")),
  C(224.32, 232.6, .48, (224.32, "Não sei o que fazer."), (225.74, "Conheço gente que passou"), (227.9, "por algo parecido"), (230.08, "e ficou uns seis meses sem emprego.")),
  N("Com uma casa recém-comprada para pagar, ele já pensava numa saída:",
    ("", "@14.5,17.5,.48", "CASA", "PARA PAGAR"), ("ele já pensava", "@268,271,.48")),
  C(260.44, 265.86, .49, (260.44, "Então talvez eu tenha que"), (263.08, "dar um jeito de mudar de carreira.")),
  N("Quando gravou, ele não sabia o que viria. Na descrição, diz que vai registrar a busca no canal. Para mim, a lição é esta: se com a IA dá para fazer em dois dias o que levava duas semanas, use ela também para você, não só para a empresa. Hoje, liste as tarefas do seu trabalho e marque as que a IA já faz. Depois, pergunte a ela que outras áreas usam o que você sabe. E converse com alguém dessa área antes de mudar qualquer coisa. Tem curso grátis no inema ponto club, direto na internet. E me conta: se você tivesse que mudar de área amanhã, para onde iria?",
    ("", "@284,287,.5", "AINDA SEM", "RESPOSTA"), ("Na descrição, diz", "@246.5,249.5,.47"), ("Para mim", "card", "A LIÇÃO"), ("se com a IA", "@344,347,.52"), ("use ela também", "card", "USE A IA", "PARA VOCÊ"), ("Hoje, liste", "card", "1", "LISTE AS", "TAREFAS"), ("e marque", "@400,403,.58", "O QUE A IA", "JÁ FAZ"), ("Depois, pergunte", "card", "2", "PERGUNTE", "PARA A IA"), ("E converse", "card", "3", "CONVERSE", "COM ALGUÉM"), ("antes de mudar", "@424,427,.56"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "PARA ONDE", "VOCÊ IRIA?"), op="Para mim"),
 ]),
}
if __name__ == "__main__":
    for k, v in VIDEOS.items():
        c = sum(len(b["fala"]) for b in v["blocos"] if b["tipo"] == "nei"); t = sum(b["fim"] - b["ini"] for b in v["blocos"] if b["tipo"] == "clip")
        print(k, c, "caracteres do Nei", round(c / 18), "s +", round(t, 1), "s de trechos =", round(c / 18 + t), "s")
