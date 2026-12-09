import json, sys, unicodedata, re, subprocess, shutil, os
T = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(T, '..', 'breno_rm', 'public', 't3')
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
        raise SystemExit(f'nao achei "{frase}" depois de {i0}: {[x[2] for x in self.w[i0:i0+12]]}')
    def t(self, i): return self.w[i][0]

INTRO = {
 '1': [dict(tipo='rosto', at='faltam', txt=[dict(at='faltam', peq='Faltam poucos dias pro', gde='Natal', gat='natal')]),
       dict(tipo='card', icone='presente', at='experimenta', txt=[dict(at='experimenta', peq='Experimenta sumir até lá e faz essas', cont=10, suf=' coisas', cat='10'),
                                                                 dict(at='topa', gde='topa?', gat='topa')])],
 '2': [dict(tipo='rosto', at='poucos', txt=[dict(at='poucos', peq='Poucos dias pra fechar um ano', gde='diferente', gat='diferente')]),
       dict(tipo='rosto', zoom=True, at='topa', txt=[dict(at='topa', gde='Topa?', gat='topa')])],
 '3': [dict(tipo='card', icone='calendario', at='seu', txt=[dict(at='seu', peq='Seu', cont=2027, suf='', cat='2027', ano=True),
                                                            dict(at='comeca', peq='começa', gde='hoje', gat='hoje'),
                                                            dict(at='nao em', peq='não em', gde='janeiro', gat='janeiro')])],
}
INTRO['4'] = INTRO['3']
MIOLO = [
 dict(tipo='card', icone='halter', at='1 treina', txt=[dict(at='1 treina', peq='1. Treina', gde='todos os dias', gat='todos'),
                                                     dict(at='mesmo', peq='mesmo que seja', cont=20, suf=' minutos', cat='20')]),
 dict(tipo='rosto', at='2 dorme', txt=[dict(at='2 dorme', peq='2. Dorme antes da', gde='meia-noite', gat='meia')]),
 dict(tipo='card', icone='gota', at='3 bebe', txt=[dict(at='3 bebe', peq='3. Bebe', cont=3, suf=' litros', cat='3 litros', peq2='de água por dia')]),
 dict(tipo='card', icone='hamburguer', at='4 fast', txt=[dict(at='4 fast', peq='4. Fast food?', gde='1 vez', gat='uma'),
                                                       dict(at='no maximo', peq='no máximo a cada', cont=15, suf=' dias', cat='15')]),
 dict(tipo='rosto', at='na minha agenda', txt=[dict(at='na minha agenda', peq='Na minha agenda tem que entrar', gde='saúde', gat='saude')]),
 dict(tipo='rosto', zoom=True, at='treino e', txt=[dict(at='treino e', peq='Treino e alimentação são', gde='inegociáveis', gat='inegociaveis')]),
 dict(tipo='card', icone='coracao', at='porque se', txt=[dict(at='porque se', peq='Se eu não cuidar de', gde='mim', gat='mim'),
                                                       dict(at='eu nao vou', peq='não vou conseguir cuidar de', gde='ninguém', gat='ninguem')]),
 dict(tipo='rosto', at='5 toma', txt=[dict(at='5 toma', peq='5. Toma café com a sua família', gde='sem pressa', gat='sem')]),
 dict(tipo='card', icone='livro', at='6', txt=[dict(at='6', peq='6. Lê', cont=3, suf=' páginas', cat='3 paginas', peq2='por dia')]),
 dict(tipo='rosto', at='7 anota', txt=[dict(at='7 anota', peq='7. Anota tudo que você', gde='gasta', gat='gasta')]),
 dict(tipo='rosto', zoom=True, at='tudo mesmo', txt=[dict(at='tudo mesmo', peq='tudo', gde='mesmo', gat='mesmo')]),
 dict(tipo='card', icone='alvo', at='8', txt=[dict(at='8', peq='8. Prioriza um problema que você tá', gde='empurrando', gat='empurrando'),
                                            dict(at='e resolve', peq='e', gde='resolve ele', gat='resolve')]),
 dict(tipo='rosto', at='9 manda', txt=[dict(at='9 manda', peq='9. Manda mensagem pra quem te', gde='ajudou', gat='ajudou'),
                                       dict(at='e agradece', peq='e', gde='agradece', gat='agradece')]),
 dict(tipo='card', icone='papel', at='10 escreve', txt=[dict(at='10 escreve', peq='10. Escreve num papel o que você quer pra', gde='2027', gat='2027'),
                                                      dict(at='e o', peq='e o', gde='porquê', gat='porque')]),
 dict(tipo='rosto', at='coloca', txt=[dict(at='coloca', peq='Coloca num lugar bem', gde='visível', gat='visivel'),
                                      dict(at='que voce consiga', peq='que você consiga ver', gde='todos os dias', gat='todos')]),
 dict(tipo='rosto', zoom=True, at='seu 2027', txt=[dict(at='seu 2027', peq='Seu 2027 começa', gde='hoje', gat='hoje'),
                                                   dict(at='nao em', peq='não em', gde='janeiro', gat='janeiro')]),
]
FIM = {
 '1': [dict(tipo='rosto', at='dia 1', txt=[dict(at='dia 1', peq='Dia 1 você', gde='me conta', gat='me conta')]),
       dict(tipo='card', icone='msg', at='comenta', txt=[dict(at='comenta', peq='Comenta o', gde='desafio', gat='desafio', peq2='e me segue'),
                                                       dict(at='porque eu', peq='porque eu vou te', gde='cobrar', gat='cobrar')])],
 '2': [dict(tipo='card', icone='msg', at='marca', txt=[dict(at='marca', peq='Marca nos comentários quem vai fazer esse desafio', gde='com você', gat='com voce')])],
 '4': [dict(tipo='card', icone='calendario', at='salva', txt=[dict(at='salva', peq='Salva e confere no', gde='dia 1º', gat='dia', peq2='quantas você cumpriu')])],
}
FIM['3'] = FIM['2']

for k in '1234':
    w = W(TR['c' + k])
    blocos = []
    for spec in INTRO[k] + MIOLO + FIM[k]:
        i = w.find(spec['at'])
        b = dict(de=round(max(0, w.t(i) - 0.08), 3), tipo=spec['tipo'])
        for x in ('icone', 'zoom'):
            if x in spec: b[x] = spec[x]
        txt = []
        for x in spec['txt']:
            j = w.find(x['at'], avanca=False, de=i)
            o = dict(t=round(max(b['de'] + 0.03, w.t(j) - 0.05), 3))
            for y in ('peq', 'gde', 'peq2'):
                if y in x: o[y] = x[y]
            if 'gat' in x: o['gdeT'] = round(w.t(w.find(x['gat'], avanca=False, de=j)), 3)
            if 'cont' in x: o['cont'] = dict(n=x['cont'], suf=x['suf'], t0=round(w.t(w.find(x['cat'], avanca=False, de=j)), 3), **({'ano': True} if x.get('ano') else {}))
            txt.append(o)
        b['txt'] = txt
        blocos.append(b)
    for a, c in zip(blocos, blocos[1:]): a['ate'] = c['de']
    dv = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{T}/c{k}/baixo.mp4'], capture_output=True, text=True).stdout)
    dur = round(max(dv, w.w[-1][1] + 0.7), 3)
    blocos[0]['de'] = 0
    blocos[-1]['ate'] = dur
    shutil.copy(f'{T}/c{k}/baixo.mp4', f'{PUB}/c{k}.mp4')
    json.dump(dict(dur=dur, video=f't3/c{k}.mp4', blocos=blocos), open(f'{T}/props{k}.json', 'w'), ensure_ascii=False)
    card = sum(b['ate'] - b['de'] for b in blocos if b['tipo'] != 'rosto')
    print(k, 'dur', dur, 'blocos', len(blocos), 'card %', round(100 * card / dur), 'maior bloco', max(round(b['ate'] - b['de'], 2) for b in blocos))
