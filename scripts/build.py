"""Gera o pak da tradução a partir do jogo instalado.

Uso: python scripts/build.py "<pasta do jogo>" [saida.pak]

Lê o Game.locres em inglês de dentro do pakchunk0 do jogo, aplica traducao/ptbr.json
(número do texto -> texto em português) e grava zzz_TraducaoPTBR_P.pak.
Textos ausentes do JSON (nomes, latim, números) ficam como no original.
"""
import sys, os, json
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(base, 'scripts'))
import locres, pak, mkpak

LOCRES = 'ModernStoryteller01/Content/Localization/Game/en/Game.locres'

game = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(base, 'zzz_TraducaoPTBR_P.pak')
os.makedirs(os.path.join(base, 'ext'), exist_ok=True)
orig = os.path.join(base, 'ext', 'Game_en.locres')
src = pak.Pak(os.path.join(game, 'ModernStoryteller01/Content/Paks/pakchunk0-WindowsNoEditor.pak'))
open(orig, 'wb').write(src.read(LOCRES))

d = locres.read(orig)
S = list(d['strings'])
tr = json.load(open(os.path.join(base, 'traducao', 'ptbr.json'), encoding='utf-8'))
for k, v in tr.items():
    S[int(k)] = v
print(f'traduzidos {len(tr)} de {len(S)} textos')

tmp = os.path.join(base, 'ext', 'Game_ptbr.locres')
locres.write(tmp, d, S)
mkpak.build(out, [(LOCRES, open(tmp, 'rb').read())])
print('pak:', out, os.path.getsize(out), 'bytes')
