"""Takes the translations of OpenScreen for the texts that mean the same here: python tools/make_words.py PATH_TO_OPENSCREEN. A tool for the developer only."""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'assets', 'words'); os.makedirs(OUT, exist_ok=True)
SAME = json.load(open(os.path.join(HERE, 'same_words.json'), encoding='utf8'))
def flat(d, p=''):
    o = {}
    for k, v in d.items(): o.update(flat(v, p + k + '.') if isinstance(v, dict) else {p + k: v})
    return o
for folder in glob.glob(os.path.join(sys.argv[1], 'src', 'i18n', 'locales', '*')):
    name = os.path.basename(folder)
    if name == 'en' or not os.path.isdir(folder): continue
    all_ = {}
    for f in glob.glob(os.path.join(folder, '*.json')): all_.update({os.path.basename(f)[:-5] + ':' + k: v for k, v in flat(json.load(open(f, encoding='utf8'))).items()})
    with open(os.path.join(OUT, name + '.txt'), 'w', encoding='utf8', newline='\n') as o:
        for mine, key in SAME.items():
            if key in all_: o.write(mine + '\t' + all_[key].replace('\n', ' ') + '\n')
    print(name, sum(k in all_ for k in SAME.values()), 'of', len(SAME))
