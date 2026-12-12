E = lambda at, k, s: (at, k, s)
SPECS = {
'v1': dict(take='v1_c1', trocar={'Aguitar': 'Agatha'}, destaque='#FFFFFF', faixaCor='#000000', origem='50% 50%', minusc=True, lateral=True, largura=330, escala=0.52, faixa=[596, 1324], legY=1380, editY=820, seguirY=1400, zoom=1,
  seguir='me segue aqui', sfx=[('te salvar', 'whoosh')],
  blocos=[
    dict(tipo='edit', ate='te salvar', linhas=[E('meu irmão', 'peq', 'meu irmão,'), E('ninguém vai', 'enf', 'ninguém vai'), E('te salvar', 'fim', 'te salvar')]),
    dict(tipo='edit', ate='na sua vida', linhas=[E('mas é a', 'peq', 'mas é a'), E('melhor', 'enf', 'melhor'), E('notícia', 'fim', 'notícia')]),
    dict(tipo='edit', ate='é sua', segura=0.9, linhas=[E('a decisão', 'peq', 'a decisão'), E('é sua', 'fim', 'é sua')]),
    dict(tipo='edit', ate='desse valor', linhas=[E('eu tinha', 'peq', 'quando ela nasceu, eu tinha'), E('164', 'fim', 'R$ 164'), E('na minha conta', 'peq', 'na minha conta')]),
    dict(tipo='edit', ate='faz agora', linhas=[E('escolhe uma coisa', 'peq', 'escolhe uma coisa'), E('e faz', 'enf', 'e faz'), E('hoje', 'fim', 'hoje')]),
    dict(tipo='edit', ate='atrás dela', segura=0.7, linhas=[E('a vida que você', 'peq', 'a vida que você sonhou'), E('não vai até', 'enf', 'não vai até você'), E('ir atrás', 'fim', 'ir atrás dela')]),
  ]),
'v3': dict(take='v3_c1', destaque='#FFFFFF', escala=1.1, largura=920, origem='50% 50%', legY=1000, editY=430, seguirY=640, zoom=1, dividida=dict(corteY=150, titulo=['reação', '“trabalhar enquanto eles dormem”']), seguir='e se você concorda', sfx=[('16', 'whoosh')],
  blocos=[
    dict(tipo='edit', ate='eles dormem', segura=0.3, linhas=[E('trabalhar enquanto', 'peq', '“trabalhar enquanto'), E('eles dormem', 'gde', 'eles dormem”')]),
    dict(tipo='edit', ate='eu discordo', segura=0.8, linhas=[E('todo mundo', 'peq', 'Todo mundo compartilha essa frase.'), E('eu discordo', 'fim', 'Eu discordo.')]),
    dict(tipo='edit', ate='não funciona', linhas=[E('o dono de negócio', 'peq', 'cansado, o dono de negócio'), E('decide mal', 'gde', 'decide mal')]),
    dict(tipo='tela', ate='por dia', segura=0.5, linhas=[E('eu trabalhava', 'peq', 'eu trabalhava'), E('16', 'gde', '16, 18 horas'), E('por dia', 'peq', 'por dia')]),
    dict(tipo='edit', ate='tecnologia', segura=0.6, linhas=[E('foi criar', 'peq', 'Foi criar processos, otimizar, gerar eficiência,'), E('tecnologia', 'fim', 'tecnologia.')]),
    dict(tipo='edit', ate='ficar acordado', linhas=[E('então dorme', 'peq', 'então'), E('dorme', 'gde', 'dorme')]),
    dict(tipo='tela', ate='de você', segura=0.6, linhas=[E('monte o negócio', 'peq', 'monte o negócio que trabalha'), E('sem depender', 'fim', 'sem depender de você')]),
  ]),
'v4': dict(take='v4_c1', destaque='#FFFFFF', escala=0.72, origem='58% 38%', legY=1300, editY=250, zoom=1.08, sfx=[('menos contabilidade', 'whoosh')],
  blocos=[
    dict(tipo='edit', ate='para isso', segura=0.6, linhas=[E('um cara falou', 'peq', 'um cara falou:'), E('nasceu para', 'fim', '“nasceu pra isso”')]),
    dict(tipo='edit', ate='pronto meu irmão', linhas=[E('ninguém nasce', 'peq', 'ninguém'), E('nasce pronto', 'enf', 'nasce'), E('pronto', 'fim', 'pronto')]),
    dict(tipo='edit', ate='precisa conquistar', segura=0.6, linhas=[E('eu não conheço', 'peq', 'ninguém nasceu'), E('faixa preta', 'fim', 'faixa preta'), E('precisa conquistar', 'enf', 'precisa conquistar')]),
    dict(tipo='edit', ate='menos contabilidade', segura=0.9, linhas=[E('você pode trabalhar', 'peq', '“você pode trabalhar com qualquer coisa.'), E('menos contabilidade', 'fim', 'menos contabilidade”')]),
    dict(tipo='edit', ate='no tcc', segura=0.7, linhas=[E('eu me formo', 'peq', 'me formo em ciências contábeis'), E('tiro dez', 'fim', 'dez no TCC')]),
    dict(tipo='edit', ate='dedicação', segura=0.7, linhas=[E('você acha que foi', 'peq', 'você acha que foi'), E('talento', 'enf', 'talento?'), E('foi esforço', 'fim', 'esforço e dedicação')]),
    dict(tipo='edit', ate='scale business', segura=0.6, linhas=[E('quem dera', 'peq', 'quem dera existisse a'), E('scale business', 'fim', 'Scale Business')]),
    dict(tipo='edit', ate='dono de negócio', segura=0.6, linhas=[E('ninguém nasce pronto', 'peq', 'ninguém nasce pronto.'), E('nem faixa preta', 'enf', 'nem faixa preta,'), E('nem dono', 'fim', 'nem dono de negócio')]),
    dict(tipo='edit', ate='no direct', segura=1.2, linhas=[E('se você quer saber', 'peq', 'quer saber como funciona na prática?'), E('me chame', 'fim', 'me chame no Direct')]),
  ]),
}
X = lambda at, peq=None, gde=None, gat=None: (at, peq, gde, gat or at)
SPECS['v2'] = dict(take='v2_c1', comp='Talis', legTop=1250, blocos=[
  dict(tipo='rosto', at='meu irmão guarda', txt=[X('meu irmão guarda', 'Meu irmão,', 'guarda isso', 'guarda')]),
  dict(tipo='card', at='tudo que você adiar', icone='moeda', txt=[X('tudo que você adiar', 'Tudo que você adiar', 'cobra juros', 'cobra')]),
  dict(tipo='rosto', at='adiou o médico', zoom=True, txt=[X('adiou o médico', 'Adiou o médico?'), X('a conta da doença', 'A conta da doença e do hospital', 'volta', 'volta')]),
  dict(tipo='card', at='adiou aquela conversa', icone='coracao', txt=[X('adiou aquela conversa', 'Adiou aquela conversa difícil?'), X('só que ela', 'Ela volta, só que com', 'mágoa', 'mágoa')]),
  dict(tipo='rosto', at='adiou fazer uma reserva', txt=[X('adiou fazer uma reserva', 'Adiou a reserva financeira?'), X('a emergência', 'A emergência chega e você vende', 'casa, carro', 'casa')]),
  dict(tipo='card', at='e adiou organizar', icone='planilha', txt=[X('e adiou organizar', 'Adiou organizar a empresa?'), X('a conta chega', 'A conta chega', 'todo mês', 'todo')]),
  dict(tipo='rosto', at='quando você trabalha', zoom=True, txt=[X('quando você trabalha', 'Trabalha muito e continua com', 'pouco dinheiro', 'pouco')]),
  dict(tipo='card', at='a verdade é que', icone='balanca', txt=[X('a verdade é que', 'Não existe adiar nada', 'de graça', 'de graça')]),
  dict(tipo='rosto', at='tudo que você adiar cobra juros depois', pb=True, txt=[X('tudo que você adiar cobra juros depois', 'Tudo que você adiar cobra', 'juros', 'juros'), X('e essa conta', 'E essa conta', 'só cresce', 'só')]),
  dict(tipo='rosto', at='então já me segue', pb=True, txt=[X('então já me segue', 'Aqui eu não adio nada.')]),
  dict(tipo='final', at='eu entrego tudo', icone='pessoa', txt=[X('eu entrego tudo', 'Siga', '@jp.andradesilva', 'entrego')]),
])

SPECS['v2s'] = dict(take='v2_c1', destaque='#FFFFFF', origem='50% 50%', legY=1400, editY=300, zoom=1, blocos=[])
SPECS['v5'] = dict(take='v5_c1', natural=True, destaque='#FFFFFF', origem='50% 50%', legY=1380, editY=300, zoom=1, blocos=[],
  trocar={'Tade': 'Taj', 'caprichava': 'capixaba', 'meter': 'meteram'},
  fotos=[('chamavam até de taj', 2.8, 'img/taj.jpg', 'Foto: Yann / Wikimedia Commons, CC BY-SA 4.0')])
SPECS['v8'] = dict(take='v8_c1', natural=True, previa=True, destaque='#FFFFFF', origem='50% 50%', legY=1250, editY=300, zoom=1, pausa=0.9,
  pular=[(0, 19.85)], fim=46.4,
  blocos=[dict(tipo='tela', ate='800 reais', segura=0.4, linhas=[E('eu já ganhava', 'peq', 'eu já ganhava tanto'), E('eu saí pra', 'peq', 'e saí pra ganhar'), E('800 reais', 'gde', 'R$ 800')])])
