#!/usr/bin/env python3
"""README Oracle: score README quality without AI or APIs."""
import argparse, json, re
from pathlib import Path
CHECKS=[('title',10,lambda t:bool(re.search(r'^#\s+\S+',t,re.M)),'has H1 title'),('quickstart',15,lambda t:bool(re.search(r'(quick\s*start|installation|install)',t,re.I)),'has quick start/install section'),('usage',15,lambda t:bool(re.search(r'(usage|example|demo)',t,re.I)),'has usage/examples'),('code_blocks',10,lambda t:t.count('```')>=2,'has code block examples'),('features',10,lambda t:bool(re.search(r'(features|what it does|capabilities)',t,re.I)),'lists features'),('license',10,lambda t:bool(re.search(r'license',t,re.I)),'mentions license'),('links',5,lambda t:bool(re.search(r'\[[^\]]+\]\([^\)]+\)|https?://',t)),'has links'),('structure',10,lambda t:bool(re.search(r'(project structure|tree|directory)',t,re.I)),'explains structure'),('length',10,lambda t:len(t.split())>=250,'at least 250 words'),('badges',5,lambda t:bool(re.search(r'!\[[^\]]*\]\([^\)]*shield|badges?|img\.shields',t,re.I)),'has badges')]
def grade(score): return 'A' if score>=90 else 'B' if score>=75 else 'C' if score>=60 else 'D' if score>=40 else 'F'
def analyze(path):
    p=Path(path); p=p/'README.md' if p.is_dir() else p; text=p.read_text(encoding='utf-8',errors='ignore'); results=[]; total=0
    for key,pts,fn,desc in CHECKS:
        ok=fn(text); total+=pts if ok else 0; results.append({'check':key,'points':pts,'passed':ok,'description':desc})
    return {'path':str(p),'score':total,'grade':grade(total),'word_count':len(text.split()),'checks':results,'missing':[r['description'] for r in results if not r['passed']]}
def print_report(r):
    print('\n🔮 README Oracle'); print('='*54); print(f"File:  {r['path']}"); print(f"Score: {r['score']}/100  Grade: {r['grade']}  Words: {r['word_count']}"); print('-'*54)
    for c in r['checks']: print(f"{'✅' if c['passed'] else '❌'} {c['description']:<32} {c['points']:>2} pts")
    print('\nNext fixes:' if r['missing'] else '\nVerdict: publish-ready README.')
    for m in r['missing'][:5]: print(' - '+m)
def main():
    ap=argparse.ArgumentParser(description='README quality scorer for open-source projects.'); ap.add_argument('path',nargs='?',default='README.md'); ap.add_argument('--json',action='store_true'); args=ap.parse_args(); r=analyze(args.path); print(json.dumps(r,indent=2) if args.json else '',end='') if args.json else print_report(r)
if __name__=='__main__': main()
