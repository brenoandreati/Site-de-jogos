# monta.py <id>: corta as pausas do take e gera props_<id>.json para a composição JP
import json, unicodedata, re, subprocess, sys, os
S = os.path.dirname(os.path.abspath(__file__))
def nrm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))
exec(open(f'{S}/specs.py', encoding='utf8').read())  # define SPECS
vid = sys.argv[1]; sp = SPECS[vid]
segs = json.load(open(f"{S}/brutos/aud/{sp['take']}.json"))
W = []
for w in (w for sg in segs for w in sg['w']):
    if w[2].strip() == '%' and W: W[-1] = [W[-1][0], w[1], W[-1][2].strip() + '%']  # "40" + "%" = "40%" (senão o corte come o "por cento")
    elif nrm(w[2]): W.append(list(w))
src = f"{S}/rm/public/jp/{sp['take']}.mp4"
dur0 = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
corte_fim = sp.get('fim')  # corta tudo depois deste tempo do bruto
# pausas > 0.35 s viram corte, com respiro de 0.15 s depois da palavra
pular = []
for a, b in zip(W, W[1:]):
    if b[0] - a[1] > sp.get('pausa', 0.35): pular.append((a[1] + 0.15, b[0] - 0.08))
if W[0][0] > 0.3: pular.insert(0, (0, W[0][0] - 0.1))
fim = min(dur0, (corte_fim or W[-1][1]) + 0.6)
for x in sp.get('pular', []): pular.append(tuple(x))
pular = sorted(pular)
keep, a = [], 0.0
for pa, pb in pular:
    if pa > a: keep.append((a, pa))
    a = max(a, pb)
keep.append((a, fim))
keep = [(round(x*30)/30, round(y*30)/30) for x, y in keep if y - x > 0.05]
def rm(t):
    o = 0
    for x, y in keep:
        if t < x: return o
        if t <= y: return o + t - x
        o += y - x
    return o
out = f"{S}/rm/public/jp/{vid}.mp4"
fc = ''.join(f'[0:v]trim={x:.4f}:{y:.4f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={x:.4f}:{y:.4f},asetpts=PTS-STARTPTS[a{i}];' for i, (x, y) in enumerate(keep))
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[v][a]'
if not os.path.exists(out) or '-f' in sys.argv:
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k',out],check=True)
dur = round(sum(y - x for x, y in keep), 3)
# palavras no tempo novo (só as que ficaram)
pulado = lambda t: not any(x - 0.01 <= t <= y + 0.01 for x, y in keep)
words = [[round(rm(w[0]),3), round(rm(w[1]),3), w[2].strip()] for w in W if not pulado((w[0]+w[1])/2) and (not corte_fim or w[0] < corte_fim)]
for a, b in sp.get('trocar', {}).items():
    for w in words: w[2] = w[2].replace(a, b)
N = [nrm(w[2]) for w in words]
def acha(frase, de=0):
    toks = [nrm(x) for x in frase.split()]
    for i in range(de, len(N) - len(toks) + 1):
        if N[i:i+len(toks)] == toks: return i
    raise SystemExit(f'nao achei "{frase}" depois de {de}: {N[de:de+20]}')
if sp.get('comp') == 'Talis':
    exec(open(f'{S}/talis_props.py', encoding='utf8').read()); raise SystemExit
blocos, pos = [], 0
for b in sp['blocos']:
    linhas = []
    i0 = acha(b['linhas'][0][0], pos)
    for at, k, s in b['linhas']:
        j = acha(at, i0); linhas.append(dict(t=words[j][0], k=k, s=s))
    j = acha(b['ate'], i0) + len(b['ate'].split()) - 1
    blocos.append(dict(tipo=b['tipo'], de=round(max(0, words[i0][0] - 0.12), 3), ate=round(words[j][1] + b.get('segura', 0.5), 3), linhas=linhas))
    pos = i0
for a, c in zip(blocos, blocos[1:]): a['ate'] = min(a['ate'], c['de'])
# planos: zoom alterna a cada corte de pausa que cai no início de frase
planos, z, ini = [[0, 1]], 1, 0
for x, y in keep[1:]:
    ini += 0
    t = rm(x)
    if t - planos[-1][0] > 2.5:
        z = sp.get('zoom', 1.1) if z == 1 else 1; planos.append([round(t, 3), z])
if sp.get('zoom') == 1: planos = [[0, 1]]
p = dict(dur=dur, video=f'jp/{vid}.mp4', words=words, planos=planos, origem=sp['origem'], blocos=blocos,
         legY=sp['legY'], editY=sp['editY'])
if sp.get('faixa'): p['faixa'] = sp['faixa']
for k in ('seguirY', 'destaque', 'escala', 'faixaCor', 'zoomBase', 'minusc', 'lateral', 'largura', 'dividida', 'natural', 'previa'):
    if sp.get(k): p[k] = sp[k]
if sp.get('fotos'): p['fotos'] = [[round(words[acha(at)][0] - 0.1, 3), d, src, cred] for at, d, src, cred in sp['fotos']]
sfx = []
if sp.get('seguir'):
    i = acha(sp['seguir']); p['seguir'] = round(words[i][0], 3)
    sfx += [[p['seguir'] + 0.9 - 0.03, 'clique', 0.1], [p['seguir'] + 1.02 - 0.03, 'clique', 0.1]]
for at, f in sp.get('sfx', []):
    i = acha(at); sfx.append([round(words[i][0] - 0.115, 3), f, 0.06])
p['sfx'] = sfx
json.dump(p, open(f'{S}/props_{vid}.json', 'w'), ensure_ascii=False)
print(vid, 'bruto', round(dur0, 1), '-> final', dur, 's', '| cortes', len(keep) - 1, '| planos', len(planos))
for b in blocos: print('  ', b['de'], b['ate'], b['tipo'], ' / '.join(l['s'] for l in b['linhas']))
