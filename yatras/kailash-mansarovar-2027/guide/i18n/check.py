# python3 check.py <lang> <chunk>  : merges parts/<lang>_<chunk>_*.json and reports missing/extra keys
import json,sys,glob
lang,c=sys.argv[1],sys.argv[2]
src=json.load(open(f'chunks/c{c}.json')); got={}
for f in sorted(glob.glob(f'parts/{lang}_{c}_*.json')): got.update(json.load(open(f)))
miss=[s for s in src if not got.get(s)]; extra=[k for k in got if k not in set(src)]
print(f'{lang} c{c}: {len(src)-len(miss)}/{len(src)} done, {len(miss)} missing, {len(extra)} extra keys')
for s in miss[:15]: print('MISSING:',s[:100])
for s in extra[:10]: print('EXTRA (key not exact):',s[:100])
