"""Vlog do Editor, editor de vídeo. Original em português: as duas versões com a voz original e a frase dele na legenda.
Câmera parada; saltos de corte em 4,63 · 11,0 · 14,6 · 28,7 · 35,1 · 45,4 · 49,9 · 592,1 s. O nome dele só aparece na fala
(o Whisper pode errar): usa-se o nome do canal. Os trechos param antes dos palavrões (o áudio foi medido: pausas em 463,2 e 551,55 s)."""
PESSOA = dict(nome="Vlog do Editor", data="08/12/2026")
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “EDITOR DE VIDEO: ME TROCARAM por uma IA... E AGORA?”<br>Vlog do Editor, YouTube, 08/12/2026</div>'
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
VIDEOS = {
 "lives3": dict(
  fim='<div class=p>SE O SEU CONTRATO ACABASSE HOJE, <span class=y>PARA QUEM VOCÊ LIGARIA</span>?</div>' + CRED, cauda=3.5,
  manchete=["“ME TROCARAM", "POR UMA IA...", "E AGORA?”"],
  faixas=[(0, "", "PERDEU O TRABALHO"), (1, "Se a IA", "OS SINAIS ANTES"), (7, "Agora, a minha", "O QUE FAZER HOJE")], blocos=[
  C(0.0, 4.45, [(0.0, .48), (3.8, .54)], (0.0, "É isso aí, fui demitido"), (1.48, "da empresa que eu trabalhava"), (2.42, "há quase dois anos"), (3.28, "por conta de IA.")),
  N("Ele é editor de vídeo, do canal Vlog do Editor. Se a IA já entrou no seu trabalho, repara nos sinais que ele conta. No começo, tudo o que ele fazia na empresa era maravilhoso. Aí a IA foi chegando no setor dele. E ele percebeu:",
    ("", "@14.8,18.4,.44", "EDITOR", "DE VÍDEO"), ("Se a IA", "card", "A IA JÁ", "ENTROU NO", "SEU TRABALHO?"), ("No começo", "card", "NO COMEÇO:", "TUDO", "MARAVILHOSO"), ("Aí a IA", "@87,91,.41", "A IA", "FOI CHEGANDO")),
  C(160.96, 165.66, .4, (160.96, "Isso aqui que está acontecendo"), (162.48, "aqui dentro não vai dar bom."), (164.0, "Isso vai ser problema.")),
  N("Esse é o primeiro sinal: a sensação de que vem problema. O segundo: um monte de vídeo passou a ir direto para a IA e já saía editado. Ele achava malfeito. Mas a ordem vinha de cima e, quando falava, se sentia o chato da sala. O terceiro pega muita gente boa: depender de uma empresa só. Olha o que ele fez nesses dois anos:",
    ("", "card", "SINAL 1", "VOCÊ SENTE", "O PROBLEMA"), ("O segundo", "card", "SINAL 2", "A IA JÁ FAZ", "O SERVIÇO"), ("Ele achava", "@193,196.5,.41"), ("quando falava", "card", "“O CHATO", "DA SALA”"), ("O terceiro", "card", "SINAL", "3"), ("depender de", "@175,179,.37", "UMA EMPRESA", "SÓ")),
  C(120.34, 130.7, [(120.34, .34), (122.98, .4), (127.4, .43)], (120.34, "Nesses dois anos eu me fechei"), (122.1, "um pouco com o mercado."), (123.1, "Então, assim, eu parei"), (124.3, "de ficar pegando trabalho,"), (125.6, "parei de ficar atendendo"), (126.7, "até outros produtores."), (127.9, "Eu tenho a minha produtora,"), (129.2, "ficou na geladeira.")),
  N("Aí chegou a hora de renovar o contrato:", ("", "@249,253,.4", "FIM DE ANO")),
  C(288.56, 298.7, [(288.56, .42), (292.6, .37)], (288.56, "Quando chegou agora o final do ano,"), (290.6, "geralmente é quando a gente"), (291.55, "renova o contrato,"), (293.4, "e aí veio o aperto de mão do tipo:"), (296.0, "é isso aí,"), (296.9, "não vamos mais renovar.")),
  N("Quem liga isso à IA é ele: concluiu que a empresa não quis mais pagar um editor caro. Agora, a minha opinião: não espere o aperto de mão. Faça três coisas hoje. Um: anote quais tarefas suas a IA já faz aí dentro. Dois: retome o contato com um antigo cliente ou colega. Três: separe três bons trabalhos para mostrar. Tem curso grátis no inema ponto club, direto na internet. E me conta: se o seu contrato acabasse hoje, para quem você ligaria primeiro?",
    ("", "@312,315.5,.36", "A CONCLUSÃO", "É DELE"), ("que a empresa", "card", "PARA QUE", "PAGAR UM", "EDITOR?"), ("Agora, a minha", "card", "NÃO ESPERE", "O APERTO", "DE MÃO"), ("Um: anote", "card", "1", "O QUE A IA", "JÁ FAZ"), ("Dois: retome", "card", "2", "RETOME UM", "CONTATO"), ("Três: separe", "card", "3", "TRABALHOS", "PARA MOSTRAR"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "PARA QUEM", "VOCÊ", "LIGARIA?"), op="Agora, a minha"),
 ]),
 "lives1": dict(
  fim='<div class=p>O QUE VOCÊ <span class=y>NÃO DEIXARIA</span> A IA FAZER POR VOCÊ?</div>' + CRED, cauda=3.5,
  manchete=["“A IA LEVOU", "O MEU TRAMPO”", "E ELE AINDA", "USA IA"],
  faixas=[(0, "", "PERDEU, MAS NÃO PAROU"), (3, "E mesmo assim", "COMO ELE USA A IA"), (7, "Para mim", "COMO USAR A SEU FAVOR")], blocos=[
  C(46.1, 52.06, [(46.1, .4), (49.93, .39), (50.7, .44)], (46.1, "A IA levou o meu trampo,"), (48.4, "mas..."), (49.9, "eu estou muito tranquilo,"), (51.2, "estou muito bem.")),
  N("Ele é editor de vídeo, do canal Vlog do Editor, e perdeu o trabalho numa empresa depois de quase dois anos. Você esperaria que ele fugisse da IA, né? Só que a crítica dele é outra: o jeito como a empresa usava.",
    ("", "@73,77,.42", "EDITOR", "DE VÍDEO"), ("e perdeu o", "card", "QUASE 2 ANOS", "NA MESMA", "EMPRESA"), ("Você esperaria", "@397,401,.45", "FUGIR", "DA IA?"), ("Só que a", "card", "O PROBLEMA:", "O JEITO", "DE USAR")),
  C(267.66, 279.65, [(267.66, .37), (271.5, .41), (274.8, .47), (276.8, .54)], (267.66, "Mas usando assim"), (268.5, "não é como a gente usa aqui,"), (269.78, "que é uma ferramenta pra ajudar,"), (272.2, "otimizar, auxiliar."), (273.9, "É realmente jogando pra IA"), (277.0, "e a IA devolve um vídeo"), (278.38, "pronto, editado.")),
  N("Ele conta que, na maioria das vezes, o vídeo saía estranho. No fim do ano, o contrato não foi renovado, e ele concluiu que a empresa não quis mais pagar um editor caro. Essa leitura é dele. E mesmo assim, ele usa a IA na edição. Ele cita o Claude, que é uma IA, e o MCP, a ponte que liga a IA a outros programas:",
    ("", "@214,218,.47", "SAÍA", "ESTRANHO"), ("No fim do ano", "card", "CONTRATO", "NÃO", "RENOVADO"), ("e ele concluiu", "@353,356,.38"), ("não quis mais", "card", "A CONCLUSÃO", "É DELE"), ("E mesmo assim", "card", "ELE AINDA", "USA IA"), ("Ele cita", "@102.8,105.4,.42", "ELE CITA", "O CLAUDE"), ("e o MCP", "card", "MCP: LIGA", "A IA A OUTROS", "PROGRAMAS")),
  C(546.28, 551.55, .3, (546.28, "Agente de edição ajuda muito."), (548.3, "Eu uso o Claude aqui com o MCP"), (550.5, "pra legendar.")),
  N("Percebe a diferença? A IA ajuda no caminho. Montar o vídeo ainda é o prazer dele. E ele conta que andava infeliz no setor de marketing. Por isso, vê a saída como um reencontro:",
    ("", "card", "A IA", "AJUDA"), ("Montar o vídeo", "@439,443,.36", "ELE MONTA"), ("E ele conta", "@368,372,.38", "INFELIZ", "NO MARKETING"), ("Por isso", "card", "UM", "REENCONTRO")),
  C(456.34, 463.2, .34, (456.34, "Então, eu me reencontrei."), (458.48, "Falei: cara, eu vou fazer"), (460.04, "o que eu gosto de fazer."), (461.3, "Eu gosto de trabalhar com vídeo.")),
  N("O plano dele agora é focar no canal. Se vai dar certo, ainda não dá para saber. Para mim, a lição é esta: não entregue o trabalho inteiro para a IA. Comece hoje. Um: escolha uma tarefa que você repete toda semana. Dois: peça à IA só essa parte. Três: confira tudo e dê você o acabamento. Tem curso grátis no inema ponto club, direto na internet. E me conta: o que você não deixaria a IA fazer por você?",
    ("", "@597.7,601.7,.36", "FOCO", "NO CANAL"), ("Se vai dar", "card", "AINDA NÃO", "DÁ PARA", "SABER"), ("Para mim", "card", "MINHA", "OPINIÃO"), ("não entregue o", "card", "NÃO ENTREGUE", "O TRABALHO", "INTEIRO"), ("Um: escolha", "card", "1", "UMA TAREFA", "REPETIDA"), ("Dois: peça", "card", "2", "SÓ ESSA", "PARTE"), ("Três: confira", "card", "3", "VOCÊ DÁ O", "ACABAMENTO"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "O QUE VOCÊ", "NÃO", "DEIXARIA?"), op="Para mim"),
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
