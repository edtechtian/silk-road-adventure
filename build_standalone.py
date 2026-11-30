"""Build a portable HTML game with all CSS, scripts, and SVG art embedded."""
from pathlib import Path
import base64
import json

root = Path(__file__).resolve().parent
html = (root / 'index.html').read_text()
html = html.replace('<link rel="stylesheet" href="styles.css">', '<style>\n' + (root / 'styles.css').read_text() + '\n</style>')
for name in ['content', 'core', 'app']:
    html = html.replace(f'  <script defer src="{name}.js"></script>\n', '')
assets = {p.stem: 'data:image/svg+xml;base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((root / 'assets').glob('*.svg'))}
scripts = '<script>window.SilkAssets=' + json.dumps(assets) + ';</script>\n'
for name in ['content', 'core', 'app']:
    scripts += '<script>\n' + (root / f'{name}.js').read_text().replace('</script', '<\\/script') + '\n</script>\n'
html = html.replace('</body>', scripts + '</body>')
target = root / 'Silk Road Adventure.html'
target.write_text(html)
print(f'Built {target.name} ({target.stat().st_size:,} bytes). No server or internet needed.')
