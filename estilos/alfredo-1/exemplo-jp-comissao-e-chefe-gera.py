import json, unicodedata, re, subprocess, shutil, os
T = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(T, '..', 'breno_rm', 'public', 't4')
os.makedirs(PUB, exist_ok=True)
TR = json.load(open(f'{T}/trc.json'))

def nrm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))

class W:
    def __init__(self, w):
        self.w = [(a, b, nrm(s)) for a, b, s in w]
        self.w = [x for x in self.w if x[2]]
        self.i = 0
    def find(self, frase, avanca=True, de=None):
        toks = [nrm(x) for x in frase.split()]
        i0 = self.i if de is None else de
        for i in range(i0, len(self.w) - len(toks) + 1):
            if all(self.w[i + j][2] == toks[j] for j in range(len(toks))):
                if avanca: self.i = i
                return i
        raise SystemExit(f'nao achei "{frase}" depois de {i0}: {[x[2] for x in self.w[i0:i0+15]]}')
    def t(self, i): return self.w[i][0]
    def fim(self, frase, de):
        i = self.find(frase, avanca=False, de=de)
        return self.w[i + len(frase.split()) - 1][1]

def dur_de(k, w):
    dv = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{T}/c{k}/baixo.mp4'], capture_output=True, text=True).stdout)
    shutil.copy(f'{T}/c{k}/baixo.mp4', f'{PUB}/c{k}.mp4')
    return round(max(dv, w.w[-1][1] + 0.7), 3)

# ---------------- comissão (alfredo-1) ----------------
def gancho(k):
    if k == '2':
        return [dict(tipo='grande', at='o cliente', peq=('o cliente', 'O cliente comprou e'), gde=('nao pagou', 'não pagou'), ate='ne'),
                dict(tipo='pilula', at='mesmo assim', icone='moeda', titulo='Comissão do vendedor', texto=[('voce vai ter', 'Você paga mesmo assim')])]
    return [dict(tipo='grande', at='mesmo que', peq=('mesmo que', 'Mesmo que o cliente'), gde=('nao pague', 'não pague')),
            dict(tipo='pilula', at='voce continua', icone='moeda', titulo='Comissão do vendedor', texto=[('voce continua', 'Você paga mesmo assim')])]
COMISSAO = [
    dict(tipo='grande', at='e tem muito', peq=('e tem muito', 'Tem muito dono que vai'), gde=('surtar', 'surtar'), zoom=True),
    dict(tipo='cheia', at='o tst', peq=('o tst', 'Entendimento firme do'), gde=('tst', 'TST')),
    dict(tipo='pilula', at='a empresa', icone='balanca', titulo='Tribunal Superior do Trabalho', texto=[('a empresa', 'Não pode descontar a comissão,'), ('mesmo que o cliente', 'mesmo se o cliente cancelar ou der calote')]),
    dict(tipo='grande', at='o risco', peq=('o risco', 'O risco do negócio é de'), gde=('quem e dono', 'quem é dono')),
    dict(tipo='pilula', at='trabalhei', icone='pessoa', titulo='JP', texto=[('trabalhei', 'Fui vendedor e supervisor:'), ('era salario', 'salário + comissão')]),
    dict(tipo='grande', at='e o vendedor que vende', peq=('e o vendedor que vende', 'Vendedor que vende e não recebe'), gde=('desanima', 'desanima'), zoom=True),
    dict(tipo='cheia', at='agora o dono', peq=('agora o dono', 'Elogio de adulto é'), gde=('na conta', 'Pix na conta'), ateW='conta irmao'),
    dict(tipo='pilula', at='agora olhando', icone='alerta', titulo='O lado do dono', texto=[('se voce paga', 'Pagou antes do dinheiro'), ('entrar no caixa', 'entrar no caixa?')]),
    dict(tipo='grande', at='ai o problema', peq=('ai o problema', 'o problema não é o'), gde=('tst', 'TST'), ouro=False),
    dict(tipo='grande', at='o problema e como', peq=('o problema e como', 'O problema é como você'), gde=('estruturou', 'estruturou'), peq2=('essa comissao', 'essa comissão'), zoom=True),
    dict(tipo='pilula', at='se o cliente cancelar', icone='escudo', titulo='Estruturada certo', texto=[('se o cliente cancelar', 'Cliente cancelou ou não pagou?'), ('voce nao perde', 'você não perde esse valor')]),
    dict(tipo='pilula', at='agora se o vendedor', icone='caixa', titulo='Venda em parcela única', texto=[('agora se o vendedor', 'Comissão sobre o valor total,'), ('mas so depois', 'só depois que entrar no caixa')], ateW='no caixa'),
    dict(tipo='grande', at='estrutura seu', peq=('estrutura seu', 'Estrutura seu processo'), gde=('comercial', 'comercial')),
    dict(tipo='grande', at='afinal', peq=('afinal', 'Vender certo faz você'), gde=('cresca', 'crescer'), peq2=('com seguranca', 'e escalar com segurança')),
    dict(tipo='pilula', at='entao clica', icone='link', titulo='Scale Business', texto=[('entao clica', 'Clica no link da bio')], clique='clica'),
    dict(tipo='pilula', at='nele voce', icone='lista', titulo='Você aprende', texto=[('nele voce', 'Gestão, marketing, growth e IA')]),
    dict(tipo='pilula', at='tudo 100', icone='pin', titulo='100% prático e presencial', texto=[('tudo 100', 'Vitória e Vila Velha, ES')]),
]

def alfredo(k):
    w = W(TR['c' + k])
    cam, zooms, cliques = [], [], []
    for sp in gancho(k) + COMISSAO:
        i = w.find(sp['at'])
        c = dict(de=round(max(0, w.t(i) - 0.1), 3), tipo=sp['tipo'])
        for x in ('icone', 'titulo', 'ouro'):
            if x in sp: c[x] = sp[x]
        for x in ('peq', 'gde', 'peq2'):
            if x in sp: c[x] = [round(w.t(w.find(sp[x][0], avanca=False, de=i)), 3), sp[x][1]]
        if 'texto' in sp: c['texto'] = [[round(w.t(w.find(a, avanca=False, de=i)), 3), s] for a, s in sp['texto']]
        if 'ateW' in sp: c['ateFix'] = round(w.fim(sp['ateW'], i) + 0.35, 3)
        if sp.get('ate') : c['ateFix'] = round(w.fim(sp['ate'], i) + 0.3, 3)
        if 'clique' in sp: cliques.append(round(w.t(w.find(sp['clique'], avanca=False, de=i)), 3))
        c['_zoom'] = sp.get('zoom', False)
        cam.append(c)
    dur = dur_de(k, w)
    for a, b in zip(cam, cam[1:]): a['ate'] = min(a.pop('ateFix', 1e9), b['de'])
    cam[-1]['ate'] = dur; cam[-1].pop('ateFix', None)
    for c in cam:
        if c.pop('_zoom'): zooms.append([c['de'], c['ate']])
    json.dump(dict(dur=dur, video=f't4/c{k}.mp4', camadas=cam, zooms=zooms, cliques=cliques, topPil=1330, topGde=1290),
              open(f'{T}/props{k}.json', 'w'), ensure_ascii=False)
    print(k, 'dur', dur, 'camadas', len(cam), 'cheias', sum(c['tipo'] == 'cheia' for c in cam), 'maior', max(round(c['ate'] - c['de'], 2) for c in cam))

# ---------------- chefe (talis-1, poucos cards) ----------------
CHEFE = [
    dict(tipo='rosto', at='desculpe', txt=[dict(at='desculpe', peq='Alguém precisa saber', gde='a frase', gat='frase'),
                                           dict(at='que uma chefe', peq='que uma chefe me falou quando eu era', gde='moleque', gat='moleque')]),
    dict(tipo='card', icone='calc', at='quando eu tinha', txt=[dict(at='quando eu tinha', peq='Aos', cont=17, suf=' anos', cat='17'),
                                                             dict(at='eu trabalhava', peq='vendedor numa escola de', gde='informática', gat='informatica')]),
    dict(tipo='rosto', at='e uma vez', txt=[dict(at='e uma vez', peq='Matriculei uma', gde='contadora', gat='contadora'),
                                            dict(at='e no final', peq='ela me convidou pra um estágio no', gde='departamento pessoal', gat='departamento')]),
    dict(tipo='rosto', at='e eu lembro', txt=[dict(at='e eu lembro', peq='Fui todo', gde='empolgado', gat='empolgado'),
                                              dict(at='mas eu nunca', peq='mas pra mim aquilo era de', gde='outro mundo', gat='outro')]),
    dict(tipo='rosto', zoom=True, at='ela me chamou', txt=[dict(at='ela me chamou', peq='Ela me chamou na', gde='sala dela', gat='sala'),
                                                          dict(at='porque ela sim', peq='e me', gde='mandou embora', gat='mandou')]),
    dict(tipo='rosto', at='falou uma frase', txt=[dict(at='falou uma frase', peq='e falou uma frase que eu', gde='nunca esqueci', gat='nunca')]),
    dict(tipo='card', icone='porta', at='e ai no final', txt=[dict(at='joao paulo', peq='“Você pode trabalhar em qualquer coisa,', gde='menos contabilidade', gat='menos'),
                                                            dict(at='voce vende', peq='Você vende muito bem, mas pra contabilidade', gde='você não serve”', gat='nao serve')]),
    dict(tipo='rosto', zoom=True, at='so que anos', txt=[dict(at='so que anos', peq='Anos depois, me formei em', gde='Ciências Contábeis', gat='ciencias')]),
    dict(tipo='card', icone='planilha', at='e fui o unico', txt=[dict(at='e fui o unico', peq='O único aluno a tirar nota', cont=10, suf='', cat='10', peq2='no TCC')]),
    dict(tipo='rosto', at='sabe o que', txt=[dict(at='sabe o que', peq='Sabe o que eu aprendi?', gde='Ela estava certa', gat='ela estava'),
                                             dict(at='mas porque', peq='eu não tinha', gde='um motivo', gat='um motivo'),
                                             dict(at='entao eu estava', peq='eu estava muito', gde='confortável', gat='confortavel')]),
    dict(tipo='rosto', zoom=True, at='so que depois', txt=[dict(at='so que depois', peq='Depois daquela frase, passei a ter', gde='um motivo', gat='um motivo')]),
    dict(tipo='rosto', at='o fato', txt=[dict(at='o fato', peq='Aquela frase', gde='mexeu comigo', gat='mexeu'),
                                         dict(at='me fez ter', peq='me fez querer', gde='provar pra mim mesmo', gat='provar'),
                                         dict(at='so dependeria', peq='que só dependia', gde='de mim', gat='de mim')]),
    dict(tipo='card', icone='calc', at='o quem te', txt=[dict(at='quem te avalia', peq='Quem te avalia fala de quem você é', gde='hoje', gat='hoje'),
                                                       dict(at='nao ta falando', peq='não de quem você vai ser', gde='amanhã', gat='amanha')]),
    dict(tipo='rosto', zoom=True, at='agora volta', txt=[dict(at='agora volta', peq='Volta no começo, escuta a frase de novo', gde='', gat='escuta'),
                                                         dict(at='e prova', peq='e prova que ela tá', gde='errada', gat='errada')]),
]

def talis():
    w = W(TR['c1'])
    blocos = []
    for spec in CHEFE:
        i = w.find(spec['at'])
        b = dict(de=round(max(0, w.t(i) - 0.08), 3), tipo=spec['tipo'])
        for x in ('icone', 'zoom'):
            if x in spec: b[x] = spec[x]
        txt = []
        for x in spec['txt']:
            j = w.find(x['at'], avanca=False, de=i)
            o = dict(t=round(max(b['de'] + 0.03, w.t(j) - 0.05), 3))
            for y in ('peq', 'gde', 'peq2'):
                if x.get(y): o[y] = x[y]
            if x.get('gde'): o['gdeT'] = round(w.t(w.find(x['gat'], avanca=False, de=j)), 3)
            if 'cont' in x: o['cont'] = dict(n=x['cont'], suf=x['suf'], t0=round(w.t(w.find(x['cat'], avanca=False, de=j)), 3))
            txt.append(o)
        b['txt'] = txt
        blocos.append(b)
    # rosto longo: troca o zoom a cada frase (punch-in), sem precisar de card
    novo = []
    for b in blocos:
        if b['tipo'] != 'rosto' or len(b['txt']) < 2:
            novo.append(b); continue
        z = b.get('zoom', False)
        for n, x in enumerate(b['txt']):
            nb = dict(b, txt=[x], zoom=(z if n % 2 == 0 else not z))
            if n: nb['de'] = round(x['t'] - 0.03, 3)
            novo.append(nb)
    blocos = novo
    for a, c in zip(blocos, blocos[1:]): a['ate'] = c['de']
    dur = dur_de('1', w)
    blocos[0]['de'] = 0; blocos[-1]['ate'] = dur
    json.dump(dict(dur=dur, video='t4/c1.mp4', blocos=blocos), open(f'{T}/props1.json', 'w'), ensure_ascii=False)
    card = sum(b['ate'] - b['de'] for b in blocos if b['tipo'] != 'rosto')
    print('1 dur', dur, 'blocos', len(blocos), 'card %', round(100 * card / dur))
    for b in blocos: print(' ', round(b['de'], 1), round(b['ate'], 1), b['tipo'], b.get('zoom', ''), ' | '.join(x.get('peq', '') + ' ' + x.get('gde', '') for x in b['txt']))

talis()
alfredo('2'); alfredo('3')
