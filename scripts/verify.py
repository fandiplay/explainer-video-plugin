#!/usr/bin/env python3
import pathlib,sys
root=pathlib.Path(__file__).resolve().parent.parent
styles=list((root/'styles').glob('*.html'))
req=['SKILL.md','scripts/render.py','scripts/align_vo.py','engine/three.module.js',
     'core/runtime/stage.js','styles/INDEX.md']
missing=[p for p in req if not (root/p).exists()]
bad=[str(p.relative_to(root)) for p in root.rglob('*')
     if 'node_modules' in p.parts or 'tts' in p.name.lower() or 'thumbnail' in p.name.lower()]
refs=[str(p.relative_to(root)) for p in root.rglob('*.html')
      if 'node_modules' in p.read_text(errors='ignore')]
if missing or bad or refs or len(styles)<100:
    print('PACK GAGAL',missing,bad,refs[:5],len(styles));sys.exit(1)
print(f'PACK OK ({len(styles)} styles, tanpa node_modules, tanpa TTS bawaan)')
