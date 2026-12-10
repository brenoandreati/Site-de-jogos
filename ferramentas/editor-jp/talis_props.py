# roda dentro do monta.py (usa words, acha, dur, vid, sp)
bl, pos = [], 0
for b in sp['blocos']:
    i = acha(b['at'], pos); pos = i
    o = dict(tipo=b['tipo'], de=round(max(0, words[i][0] - 0.08), 3))
    for k in ('icone', 'zoom', 'pb'):
        if b.get(k): o[k] = b[k]
    txt = []
    for at, peq, gde, gat in b['txt']:
        j = acha(at, i)
        x = dict(t=round(max(o['de'] + 0.03, words[j][0] - 0.05), 3))
        if peq: x['peq'] = peq
        if gde: x['gde'] = gde; x['gdeT'] = round(words[acha(gat, j)][0], 3)
        txt.append(x)
    o['txt'] = txt; bl.append(o)
for a, c in zip(bl, bl[1:]): a['ate'] = c['de']
fim = sp.get('cartela', 2.5)
bl[0]['de'] = 0; bl[-1]['ate'] = round(dur + fim, 3)
# cartela final sem fala: congela o último quadro por baixo (Talis desenha o card por cima)
json.dump(dict(dur=round(dur + fim, 3), video=f'jp/{vid}.mp4', blocos=bl, legTop=sp.get('legTop', 1250)), open(f'{S}/props_{vid}.json', 'w'), ensure_ascii=False)
card = sum(b['ate'] - b['de'] for b in bl if b['tipo'] != 'rosto')
print(vid, 'final', round(dur + fim, 1), 's | blocos', len(bl), '| card %', round(100 * card / (dur + fim)))
for b in bl: print('  ', round(b['de'], 1), round(b['ate'], 1), b['tipo'], b.get('pb', ''), ' | '.join((x.get('peq') or '') + ' ' + (x.get('gde') or '') for x in b['txt']))
