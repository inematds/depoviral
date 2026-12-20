"""Alex Wei: redator freelancer que perdeu os pedidos de uma empresa para a IA. Original em inglês, voz masculina:
as duas versões com a voz original e legenda em português (sem dublagem).
Planos dele falando: 0–134,9 · 137,9–285,8 · 288,6–360,1 · 368–541,2 · 546,2–564,7 s. Nenhum trecho ou cena cruza um corte.
O original tem legenda em inglês embutida embaixo em todos os planos: não há cena sem ela.
Fora: 0–6 s (palavrão), 28–34 e 420–431 s ("fries in the bag"), 489–494 s ("your time has come, buddy")."""
PESSOA = dict(nome="Alex Wei", data="01/01/2025")
CRED = '<div class=i>inema.club</div><div class=g>curso grátis, direto na internet</div><div class=c>Trechos: “I Lost My Freelance Writing Job To AI.”<br>Alex Wei, YouTube, 01/01/2025</div>'
N = lambda t, *vis, op=None: dict(tipo="nei", fala=t, op=op, vis=[dict(de=a, img=b, txt=list(c)) for a, b, *c in vis])
C = lambda ini, fim, foco, *leg: dict(tipo="clip", ini=ini, fim=fim, foco=foco, leg=list(leg))
VIDEOS = {
 "lives3": dict(
  fim='<div class=p>ALGUM CLIENTE SEU JÁ <span class=y>FICOU QUIETO</span> ASSIM?</div>' + CRED, cauda=3.5,
  manchete=["“PERDI MEU", "TRABALHO DE", "REDATOR", "PARA A IA”"],
  faixas=[(0, "", "REDATOR SEM PEDIDOS"), (1, "E os sinais", "OS SINAIS ANTES"), (7, "Agora, a minha", "O QUE FAZER HOJE")], blocos=[
  C(22.90, 28.72, .49, (22.90, "E como mais eu posso dizer?"), (24.58, "Recentemente, perdi"), (25.66, "esse trabalho para a IA."), (26.84, "Na verdade, não fui demitido.")),
  N("O Alex é redator freelancer. Desde a faculdade, escrevia artigos de blog para uma empresa. Por ser freelancer, ninguém o demitiu: a empresa só parou de mandar trabalho. E os sinais vieram antes:",
    ("", "@12.2,15.2,.49", "REDATOR", "FREELANCER"), ("Desde a faculdade", "@17.1,20.1,.49", "ARTIGOS", "DE BLOG"), ("Por ser freelancer", "card", "NINGUÉM", "DEMITIU"), ("a empresa só", "@36.4,39.4,.49", "SEM NOVOS", "PEDIDOS"), ("E os sinais", "card", "OS SINAIS", "VIERAM ANTES")),
  C(43.48, 54.92, .49, (43.48, "Faz uns meses"), (44.08, "que não me passam nada."), (46.96, "Eles andam bem quietos,"), (48.42, "o que é estranho,"), (49.98, "porque eu costumava escrever"), (51.86, "uns três ou quatro"), (53.08, "artigos por mês.")),
  N("Não era a renda principal, mas era uma boa parte dela. E teve outro sinal, meses antes. No começo do ano, a empresa disse que muitas empresas já usavam inteligência artificial. E fez uma proposta:",
    ("", "@56.0,59.0,.49", "UMA BOA PARTE", "DA RENDA"), ("E teve outro", "card", "OUTRO SINAL", "MESES ANTES"), ("No começo do ano", "@172.2,175.2,.49"), ("E fez uma", "@187.4,190.4,.49", "UMA", "PROPOSTA")),
  C(178.14, 184.08, .49, (178.14, "Eles chegaram a me pedir"), (179.44, "para passar a fazer"), (180.32, "artigos gerados por IA,"), (182.32, "pagando bem menos.")),
  N("Ele não aceitou. Negociou e manteve o valor. Ele calcula que uns sessenta a setenta por cento dos artigos do blog eram dele. Depois de meses sem pedidos, foi olhar o blog:",
    ("", "@203.4,206.3,.49", "ELE", "NEGOCIOU"), ("Ele calcula", "@105.0,108.0,.49", "60 A 70%", "DOS ARTIGOS", "ERAM DELE"), ("Depois de meses", "@74.0,77.0,.49", "FOI OLHAR", "O BLOG")),
  C(147.20, 154.68, .49, (147.20, "Eles passaram de uns poucos"), (149.10, "posts por mês,"), (150.40, "talvez um por semana, no máximo,"), (151.90, "para, se não me engano,"), (153.32, "quatro numa semana só.")),
  N("E nenhum desses quatro era dele. A empresa não disse que era a inteligência artificial. Ele pensou em outras causas, como o fim de ano ou o próprio trabalho, mas o aviso de antes apontava para ela. Agora, a minha opinião: não espere o cliente sumir. Faça três coisas hoje. Um: anote quanto da sua renda vem de cada cliente. Dois: se um cliente ficar quieto, pergunte o que mudou. Três: se pedirem preço menor por causa da inteligência artificial, comece a buscar outro cliente. Tem curso grátis no inema ponto club, direto na internet. E me conta: algum cliente seu já ficou quieto assim?",
    ("", "card", "NENHUM", "ERA DELE"), ("A empresa não", "@160.1,163.1,.49", "NÃO DISSERAM", "QUE ERA IA"), ("Ele pensou", "@87.2,90.2,.49", "OUTRAS", "CAUSAS?"), ("mas o aviso", "@166.3,169.3,.49", "O AVISO", "VEIO ANTES"), ("Agora, a minha", "card", "NÃO ESPERE", "O CLIENTE", "SUMIR"), ("Um: anote", "card", "1", "RENDA POR", "CLIENTE"), ("Dois: se um", "card", "2", "PERGUNTE O", "QUE MUDOU"), ("Três: se pedirem", "card", "3", "BUSQUE OUTRO", "CLIENTE"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "ALGUM CLIENTE", "FICOU QUIETO?"), op="Agora, a minha"),
 ]),
 "lives1": dict(
  fim='<div class=p>QUE HISTÓRIA DO SEU TRABALHO <span class=y>SÓ VOCÊ</span> PODE CONTAR?</div>' + CRED, cauda=3.5,
  manchete=["TROCADO", "PELA IA, ELE", "APOSTA NO", "QUE É HUMANO"],
  faixas=[(0, "", "REDATOR TROCADO PELA IA"), (3, "E ele tirou", "A LIÇÃO DELE"), (7, "Para mim", "USE A IA A SEU FAVOR")], blocos=[
  C(24.48, 28.72, .49, (24.48, "Recentemente, perdi"), (25.66, "esse trabalho para a IA."), (26.84, "Na verdade, não fui demitido.")),
  N("O Alex é redator freelancer. E freelancer não é demitido: a empresa só para de mandar trabalho. Os três ou quatro artigos por mês sumiram. Depois, viu no blog uns quatro artigos numa semana, e nenhum era dele. Para ele, era a inteligência artificial. Mas ele mesmo já usava a ferramenta. Fazia o rascunho e pedia ao ChatGPT para corrigir o texto:",
    ("", "@256.0,259.0,.49", "REDATOR", "FREELANCER"), ("E freelancer", "@300.0,303.0,.49", "NÃO É", "DEMITIDO"), ("Os três", "card", "ACABARAM", "OS PEDIDOS"), ("Depois, viu", "@140.0,143.0,.49", "4 ARTIGOS", "NUMA SEMANA"), ("e nenhum", "card", "NENHUM", "ERA DELE"), ("Para ele, era", "@310.0,313.0,.49", "PARA ELE,", "ERA IA"), ("Mas ele mesmo", "card", "ELE TAMBÉM", "USAVA IA"), ("Fazia o rascunho", "@229.0,232.4,.49")),
  C(242.90, 248.84, .49, (242.90, "Então eu também usava IA"), (244.84, "em parte,"), (245.36, "porque me poupava tempo"), (247.06, "e deixava o texto"), (248.02, "bem melhor.")),
  N("Ela ajudava. Só que também escreve um artigo inteiro em segundos. Ele pensou em outros motivos, como o fim de ano. Mas a empresa já tinha avisado. No começo do ano, disse que muitas empresas usavam inteligência artificial e pediu artigos feitos com ela, pagando bem menos. Ele negociou e manteve o valor. E ele tirou uma lição:",
    ("", "@250.4,253.4,.49"), ("Só que também", "@260.9,263.9,.49", "UM ARTIGO", "EM SEGUNDOS"), ("Ele pensou", "@91.0,94.0,.49", "OUTROS", "MOTIVOS?"), ("Mas a empresa", "card", "A EMPRESA", "JÁ TINHA", "AVISADO"), ("No começo do ano", "@193.0,196.0,.49", "ARTIGOS COM IA", "POR BEM MENOS"), ("Ele negociou", "@209.0,212.0,.49", "ELE", "NEGOCIOU"), ("E ele tirou", "@502.2,505.2,.49")),
  C(508.60, 516.28, .49, (508.60, "A única forma de garantir"), (510.42, "que você não seja substituído,"), (512.32, "seja no que for,"), (513.52, "é se tornar"), (514.72, "insubstituível.")),
  N("Para ele, o caminho é conteúdo autêntico, como o canal no YouTube. Escuta:",
    ("", "@531.8,534.8,.49", "CONTEÚDO", "AUTÊNTICO"), ("Escuta", "@536.5,539.5,.49")),
  C(553.56, 564.30, .49, (553.56, "A IA não substitui"), (555.06, "a experiência humana."), (556.44, "Ela repete as tarefas"), (557.60, "que você faz,"), (558.78, "mas não repete"), (559.80, "o que você viveu"), (562.36, "nem as histórias"), (563.08, "que você tem para contar.")),
  N("Para mim, a lição é esta: deixe as tarefas para a inteligência artificial e guarde para você o que só você viveu. Faça três coisas hoje. Um: passe para ela uma tarefa chata, como ele fazia na revisão. Dois: anote uma história real do seu trabalho. Três: conte essa história num post. Tem curso grátis no inema ponto club, direto na internet. E me conta: que história do seu trabalho só você pode contar?",
    ("", "@380.0,383.0,.49"), ("deixe as tarefas", "card", "A IA NAS", "TAREFAS"), ("e guarde", "card", "VOCÊ NAS", "HISTÓRIAS"), ("Um: passe", "card", "1", "UMA TAREFA", "COM IA"), ("Dois: anote", "card", "2", "UMA HISTÓRIA", "REAL"), ("Três: conte", "card", "3", "CONTE NUM", "POST"), ("Tem curso", "card", "CURSO", "GRÁTIS", "INEMA.CLUB"), ("E me conta", "card", "QUE HISTÓRIA", "SÓ VOCÊ", "CONTA?"), op="Para mim"),
 ]),
}
if __name__ == "__main__":
    for k, v in VIDEOS.items():
        f = sum(len(b["fala"]) for b in v["blocos"] if b["tipo"] == "nei"); c = sum(b["fim"] - b["ini"] for b in v["blocos"] if b["tipo"] == "clip")
        print(k, f, "caracteres do Nei ≈", round(f / 18), "s +", round(c), "s de trechos =", round(f / 18 + c), "s")
