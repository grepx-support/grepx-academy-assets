# grepx-academy-assets

Public social media assets for GrepX Academy (academy.grepx.co.in), rendered by Claude.

**Public repo. Never commit student data, names, photos, marks or contact details.**

## Layout
- `specs/<CODE>.json`: post spec (text and template choice).
- `render/`: renderer. `brand.py` tokens, `draw.py` primitives, `templates/` layouts, `cli.py` entry point.
- `img/<year>/<CODE>.jpg`: 1080 x 1350 still, used by Facebook and Instagram.
- `video/<year>/<CODE>.mp4`: optional 7 s animation.

## Render
```
pip install cairocffi pillow   # ffmpeg needed for --video
python -m render.cli specs/GXT-1214.json --video
```

Public image URL pattern:
`https://raw.githubusercontent.com/grepx-support/grepx-academy-assets/main/img/<year>/<CODE>.jpg`
