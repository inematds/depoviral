"""Alexios Mateo, desenvolvedor de software. Original em espanhol, voz masculina: as duas versões com a voz original e legenda
em português (sem dublagem). Câmera parada; o único corte (1388,8 s) fica fora de tudo que é usado. Fora também: 745 a 752 s
(palavrão), a família e a nacionalidade."""
PESSOA = dict(nome="Alexios Mateo", data="06/10/2026")
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “La Inteligencia Artificial me dejó sin trabajo”<br>Alexios Mateo, YouTube, 06/10/2026</div>'
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
VIDEOS = {
 "lives3": dict(
  fim='<div class=p>QUAL DESSES SINAIS VOCÊ JÁ VIU NO <span class=y>SEU TRABALHO</span>?</div>' + CRED, cauda=3.5,
  manchete=["“A IA", "ME DEIXOU", "SEM TRABALHO”"],
  faixas=[(0, "", "DEMITIDO EM MINUTOS"), (1, "Se no seu", "OS SINAIS ANTES"), (7, "Agora, a minha", "O QUE FAZER HOJE")], blocos=[
  C(1202.7, 1206.28, .48, (1202.7, "Me demitiram por causa da IA."), (1204.6, "Não encontro outra explicação.")),
  N("Esse é o Alexios. Ele cria programas de computador e trabalhou mais de três anos, a distância, para a mesma empresa. Se no seu trabalho já mandaram usar IA, repara nos sinais que ele conta. No começo foi ótimo: ele resolvia tudo em poucas horas. Depois, usar IA virou regra. E a pressão?",
    ("", "@20.5,24.5,.49", "PROGRAMADOR"), ("e trabalhou mais", "card", "3 ANOS", "NA MESMA", "EMPRESA"), ("Se no seu", "@32.5,37,.49,1.25,20", "E NO SEU", "TRABALHO?"), ("No começo foi", "@364,368,.49", "POUCAS HORAS"), ("Depois, usar", "card", "USAR IA", "VIROU REGRA")),
  C(466.24, 476.78, .5, (466.24, "A pressão começou a crescer,"), (468.6, "a crescer e crescer."), (470.4, "No começo era fácil:"), (472.4, "você fazia a tarefa, cumpria o prazo."), (474.1, "Mas mal terminava"), (475.3, "e já tinha que fazer mais.")),
  N("Esse é o primeiro sinal: você termina antes e só ganha mais tarefa. O segundo: o trabalho muda. Pediram a ele um robô que conversa com os clientes, e ele conta que se complicou. O terceiro: o chefe pediu uma conversa, e adiou. A reunião durou uns três minutos, e o motivo que deram foi:",
    ("", "card", "SINAL 1", "MAIS RÁPIDO,", "MAIS TAREFA"), ("O segundo", "card", "SINAL 2", "O TRABALHO", "MUDA"), ("Pediram a ele", "@551,556,.49,1.25,20", "UM ROBÔ", "QUE CONVERSA"), ("e ele conta", "card", "E SE", "COMPLICOU"), ("O terceiro", "card", "SINAL 3", "A CONVERSA", "ADIADA"), ("A reunião durou", "@290,294,.49", "3 MINUTOS")),
  C(231.9, 236.52, .5, (231.9, "Estamos fazendo algumas mudanças."), (233.54, "Queremos que o pessoal trabalhe aqui,"), (235.6, "de forma presencial.")),
  N("E disseram que não era pelo desempenho dele. Quem culpa a IA é o Alexios. E ele também se culpa: diz que não soube se adaptar e talvez tenha falhado na comunicação. Na hora, foi assim:",
    ("", "card", "A EMPRESA:", "“NÃO É O", "DESEMPENHO”"), ("Quem culpa", "@1209.5,1213.5,.48", "ELE CULPA", "A IA"), ("E ele também", "@581,586,.49,1.25,20", "E TAMBÉM", "SE CULPA"), ("e talvez tenha", "card", "ADAPTAÇÃO", "E", "COMUNICAÇÃO")),
  C(247.15, 253.34, .5, (247.15, "Naquele momento eu queria chorar."), (248.9, "Sou sincero: quase desabei."), (251.3, "Mas me fiz de forte"), (252.44, "e baixei a cabeça.")),
  N("Agora, a minha opinião: não espere a reunião. Faça três coisas hoje. Um: anote o que mudou no seu trabalho desde que a IA chegou. Dois: se travou numa tarefa nova, avise cedo e peça ajuda. Três: deixe o currículo pronto. Já perdeu o emprego? Comece por ele. Tem curso grátis no inema ponto club, direto na internet. E me conta: qual desses sinais você já viu no seu trabalho?",
    ("", "card", "NÃO ESPERE", "A REUNIÃO"), ("Um: anote", "card", "1", "ANOTE O", "QUE MUDOU"), ("Dois: se travou", "card", "2", "PEÇA AJUDA", "CEDO"), ("Três: deixe", "card", "3", "CURRÍCULO", "PRONTO"), ("Já perdeu", "@924,928,.49,1.25,20", "COMECE", "POR ELE"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "QUAL SINAL", "VOCÊ VIU?"), op="Agora, a minha"),
 ]),
 "lives1": dict(
  fim='<div class=p>COM A IA, VOCÊ TRABALHA <span class=y>MENOS</span> OU <span class=y>MAIS</span>?</div>' + CRED, cauda=3.5,
  manchete=["ATÉ 12 HORAS", "POR DIA COM IA", "E FICOU SEM", "EMPREGO"],
  faixas=[(0, "", "SEM EMPREGO"), (1, "Até que pediram", "A IA NÃO DEU DESCANSO"), (7, "Para mim", "COMO USAR A SEU FAVOR")], blocos=[
  C(8.3, 12.42, .5, (8.3, "Faz uma semana"), (9.5, "que fiquei sem emprego."), (11.3, "É isso mesmo que vocês ouviram.")),
  N("O Alexios é programador e, no começo, se sentia poderoso com a IA. Ele conta que, antes, trabalhava oito horas sem parar. Com ela, resolvia as tarefas em poucas horas e sobrava tempo livre. Até que pediram a ele um robô para responder aos clientes. Aí a conta virou, e ele não esconde:",
    ("", "@53.5,57.5,.49", "PROGRAMADOR"), ("Ele conta que", "card", "ANTES:", "8 HORAS", "SEM PARAR"), ("Com ela, resolvia", "@374,378,.49,1.25,20", "SOBRAVA", "TEMPO"), ("Até que pediram", "card", "UM ROBÔ", "PARA OS", "CLIENTES"), ("Aí a conta", "@558,561,.49")),
  C(683.98, 690.12, .5, (683.98, "Não estou mentindo:"), (685.1, "cheguei a trabalhar 12 horas por dia."), (687.9, "Ficava até de madrugada trabalhando.")),
  N("Ele consertava uma coisa e estragava outra, e o programa foi virando remendo em cima de remendo. Quando veio a demissão, a empresa disse que não queria mais ninguém a distância, e que não era desempenho. O Alexios culpa a chegada da IA. Só que não culpa só ela:",
    ("", "@767.5,771.5,.49", "CONSERTA UMA,", "ESTRAGA OUTRA"), ("e o programa", "card", "REMENDO", "EM CIMA DE", "REMENDO"), ("Quando veio", "@829.5,833.5,.49,1.25,20", "A DEMISSÃO"), ("que não queria", "card", "A EMPRESA:", "SÓ TRABALHO", "PRESENCIAL"), ("O Alexios culpa", "@1212,1216,.48", "CULPA A IA,", "E NÃO SÓ ELA")),
  C(835.82, 841.42, .5, (835.82, "Mas eu acho que o grande culpado,"), (839.0, "neste caso, fui eu,"), (840.2, "por não saber me adaptar.")),
  N("É duro ouvir isso. Mas ele também mostra onde você continua fazendo falta. Para ele, depois que a IA faz o serviço, a sua tarefa é esta:",
    ("", "@849,852,.49"), ("onde você", "card", "ONDE VOCÊ", "FAZ FALTA"), ("Para ele, depois", "@1108,1112,.49,1.25,20", "A SUA TAREFA")),
  C(1124.24, 1128.58, .5, (1124.24, "Revisar o que ela fez."), (1125.3, "E, se tiver algo estranho,"), (1127.0, "aí entra a sua cabeça.")),
  N("Quando gravou, ele ainda não tinha proposta: mandava currículos e abriu um canal para contar a busca. Para mim, a lição é esta: a IA faz rápido, mas quem confere é você. Comece hoje. Um: peça a ela uma tarefa pequena, que você já domina. Dois: procure o erro antes de usar. Três: corrija uma coisa por vez e confira de novo. Tem curso grátis no inema ponto club, direto na internet. E me conta: com a IA, você trabalha menos ou mais?",
    ("", "@1165.8,1169.8,.49", "AINDA", "PROCURANDO"), ("e abriu um", "@1347.7,1352,.49,1.25,20", "ABRIU UM", "CANAL"), ("a IA faz rápido", "card", "A IA FAZ,", "VOCÊ", "CONFERE"), ("Um: peça", "card", "1", "UMA TAREFA", "PEQUENA"), ("Dois: procure", "card", "2", "PROCURE", "O ERRO"), ("Três: corrija", "card", "3", "UMA COISA", "POR VEZ"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "TRABALHA", "MENOS", "OU MAIS?"), op="Para mim"),
 ]),
}
if __name__ == "__main__":
    for k, v in VIDEOS.items():
        c = sum(len(b["fala"]) for b in v["blocos"] if b["tipo"] == "nei"); t = sum(b["fim"] - b["ini"] for b in v["blocos"] if b["tipo"] == "clip")
        print(k, c, "caracteres do Nei", round(c / 18), "s +", round(t, 1), "s de trechos =", round(c / 18 + t), "s")
        for b in v["blocos"]:
            if b["tipo"] != "nei": continue
            p = [b["fala"].find(x["de"]) for x in b["vis"]] + [len(b["fala"])]
            for x, a, z in zip(b["vis"], p, p[1:]):
                d = (z - a) / 18
                if x["img"][0] == "@": q = list(map(float, x["img"][1:].split(","))); s = f"cena {q[1] - q[0]:.1f}"
                else: s = "card"
                if not 1.5 <= d <= 4.3 or (x["img"][0] == "@" and d > q[1] - q[0]): print("  ver", x["de"], round(d, 1), s)
