"""Keep the reusable insurance fragments in static HTML; no runtime JS required.

Run after changing a partial: python scripts/sync-insurance.py
Check without writing: python scripts/sync-insurance.py --check
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
def main():
    stale = []
    for page in sorted(ROOT.glob('*.html')):
        original = page.read_text(encoding='utf-8')
        result = original
        for name in ('badge', 'footer'):
            fragment = (ROOT / 'partials' / f'insurance-{name}.html').read_text(encoding='utf-8').strip()
            pattern = rf'<!-- insurance:{name}:start -->.*?<!-- insurance:{name}:end -->'
            result = re.sub(pattern, lambda _: f'<!-- insurance:{name}:start -->\n{fragment}\n<!-- insurance:{name}:end -->', result, flags=re.S)
        if original != result:
            stale.append(page.name)
            if '--check' not in sys.argv: page.write_text(result, encoding='utf-8')
    if '--check' in sys.argv and stale:
        print('Out-of-date insurance fragments: ' + ', '.join(stale)); return 1
    print('Insurance fragments are synchronized.' if not stale else f'Updated {len(stale)} pages.')
    return 0
if __name__ == '__main__': raise SystemExit(main())
