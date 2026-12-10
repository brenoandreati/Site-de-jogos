import json, unicodedata, re, subprocess, sys, os
S = os.path.dirname(os.path.abspath(__file__))
TR = json.load(open(f'{S}/trc.json'))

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

def R(at, txt, zoom=False): return dict(tipo='rosto', at=at, txt=txt, zoom=zoom)
def C(at, icone, txt, tipo='card'): return dict(tipo=tipo, at=at, icone=icone, txt=txt)
def X(at, peq=None, gde=None, gat=None, peq2=None): return dict(at=at, peq=peq, gde=gde, gat=gat or at, peq2=peq2)

GANCHO = {
 '2': [R('cliente comprou', [X('cliente comprou', 'O cliente comprou e', 'não pagou', 'nao pagou')]),
       C('mesmo assim', 'moeda', [X('mesmo assim', 'Mesmo assim, você tem que pagar a', 'comissão', 'comissao')])],
 '3': [R('mesmo que', [X('mesmo que', 'Mesmo que o cliente', 'não pague', 'nao pague')]),
       C('voce continua', 'moeda', [X('voce continua', 'Você continua tendo que pagar a', 'comissão', 'comissao')])],
}
CORPO = [
 R('e tem muito', [X('e tem muito', 'Tem muito dono que vai', 'surtar', 'surtar')], zoom=True),
 C('o tst', 'balanca', [X('o tst', 'Entendimento firme do', 'TST', 'tst'),
                       X('a empresa', 'A empresa não pode', 'descontar', 'descontar')]),
 R('mesmo que o cliente', [X('mesmo que o cliente', 'mesmo se o cliente cancelar ou', 'der calote', 'ou')]),
 R('o risco', [X('o risco', 'O risco do negócio é de', 'quem é dono', 'quem')]),
 C('trabalhei', 'pessoa', [X('trabalhei', 'Fui vendedor e', 'supervisor', 'supervisor'),
                          X('era salario', 'Era salário +', 'comissão', 'comissao')]),
 R('e o vendedor que vende', [X('e o vendedor que vende', 'Vendedor que vende e não recebe', 'desanima', 'desanima')], zoom=True),
 C('agora o dono', 'moeda', [X('agora o dono', 'Elogio de adulto é', 'Pix na conta', 'na conta')]),
 R('agora olhando', [X('agora olhando', 'Agora, olhando o lado do', 'dono', 'dono')]),
 C('se voce paga', 'caixa', [X('se voce paga', 'Pagou a comissão antes do dinheiro', 'entrar no caixa?', 'entrar')]),
 R('ai o problema', [X('ai o problema', 'O problema não é o TST.'), X('problema e como', 'É como você', 'estruturou', 'estruturou')], zoom=True),
 C('se o cliente cancelar', 'escudo', [X('se o cliente cancelar', 'Cliente cancelou ou não pagou?', 'você não perde', 'voce nao perde'),
                                       ]),
 R('agora se o vendedor', [X('agora se o vendedor', 'Parcela única: comissão sobre o', 'valor total', 'valor total')], zoom=True),
 C('mas so depois', 'caixa', [X('mas so depois', 'Mas só depois que', 'entrar no caixa', 'entrar')]),
 R('estrutura seu', [X('estrutura seu', 'Estrutura seu processo', 'comercial', 'comercial')], zoom=False),
 R('afinal', [X('afinal', 'Vender certo faz você', 'crescer e escalar', 'cresca')], zoom=True),
 C('entao clica', 'link', [X('entao clica', 'Clica no link da bio e conheça o', 'Scale Business', 'scale')]),
 R('nele voce', [X('nele voce', 'Gestão, marketing, growth e', 'IA', 'inteligencia')]),
 C('tudo 100', 'pin', [X('tudo 100', '100% prático e presencial em', 'Vitória e Vila Velha', 'vitoria', 'Link na bio')], tipo='final'),
]

for k in sys.argv[1:]:
    w = W(TR['c' + k])
    blocos = []
    for sp in GANCHO[k] + CORPO:
        i = w.find(sp['at'])
        b = dict(de=round(max(0, w.t(i) - 0.08), 3), tipo=sp['tipo'])
        if sp.get('icone'): b['icone'] = sp['icone']
        if sp.get('zoom'): b['zoom'] = True
        txt = []
        for x in sp['txt']:
            j = w.find(x['at'], avanca=False, de=i)
            o = dict(t=round(max(b['de'] + 0.03, w.t(j) - 0.05), 3))
            for y in ('peq', 'gde', 'peq2'):
                if x.get(y): o[y] = x[y]
            if x.get('gde'): o['gdeT'] = round(w.t(w.find(x['gat'], avanca=False, de=j)), 3)
            txt.append(o)
        b['txt'] = txt
        blocos.append(b)
    for a, c in zip(blocos, blocos[1:]): a['ate'] = c['de']
    dv = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{S}/rm/public/t5/c{k}.mp4'], capture_output=True, text=True).stdout)
    dur = round(max(dv, w.w[-1][1] + 0.7), 3)
    blocos[0]['de'] = 0; blocos[-1]['ate'] = dur
    json.dump(dict(dur=dur, video=f't5/c{k}.mp4', blocos=blocos, legTop=1380), open(f'{S}/props_talis{k}.json', 'w'), ensure_ascii=False)
    card = sum(b['ate'] - b['de'] for b in blocos if b['tipo'] != 'rosto')
    print(k, 'dur', dur, 'blocos', len(blocos), 'card %', round(100 * card / dur), 'maior', max(round(b['ate'] - b['de'], 1) for b in blocos))
    for b in blocos: print('  ', round(b['de'], 1), round(b['ate'], 1), b['tipo'], b.get('zoom', ''), ' | '.join((x.get('peq') or '') + ' ' + (x.get('gde') or '') for x in b['txt']))
