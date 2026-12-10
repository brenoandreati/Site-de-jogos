import json, subprocess, sys
S='/tmp/claude-0/s/570397061298/scratchpad'
for vid, comp, idx in [('v1','JP',[0,3,5,'s']),('v2','Talis',[0,1,8,10]),('v3','JP',[0,1,3,'s']),('v4','JP',[3,4,5,8])]:
    p = json.load(open(f'{S}/props_{vid}.json')); ims = []
    for i in idx:
        if i == 's': t = p['seguir'] + 1.4
        else:
            b = p['blocos'][i]; last = b['linhas'][-1]['t'] if 'linhas' in b else max(x.get('gdeT', x['t']) for x in b['txt'])
            t = min(b['ate'] - 0.3, last + 0.8)
        o = f'{S}/teste/q_{vid}_{len(ims)}.png'
        subprocess.run(['npx','remotion','still','src/index.ts',comp,o,f'--props={S}/props_{vid}.json',f'--frame={int(t*30)}','--scale=0.5','--log=error'],cwd=f'{S}/rm',check=True)
        ims.append(o)
    a = sum([['-i', x] for x in ims], [])
    subprocess.run(['ffmpeg','-v','error','-y',*a,'-filter_complex',f'hstack={len(ims)},scale=1600:-1','-q:v','3',f'{S}/teste/quadros-{vid}.jpg'],check=True)
    print(vid, 'ok')
