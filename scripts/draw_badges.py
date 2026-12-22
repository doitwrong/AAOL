#!/usr/bin/env python
"""draw_badges.py -- draw the small README badges as SVG files in assets/badges/.

No external service: they work offline and never phone home. Probably.

    python scripts/draw_badges.py                 # version from the latest git tag
    python scripts/draw_badges.py --version v1.1  # or say it yourself, before tagging

Run it before every release, so the version badge stops lying.
Standard library only.
"""
import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'badges'
LABEL_BG = '#555555'      # dark grey: white text 7.5:1
VALUE_BG = '#b5441f'      # towel orange, darkened: white text 5.3:1
BADGE_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="{label}: {value}">'
             '<title>{label}: {value}</title><clipPath id="r"><rect width="{w}" height="20" rx="3"/></clipPath>'
             '<g clip-path="url(#r)"><rect width="{lw}" height="20" fill="{lbg}"/>'
             '<rect x="{lw}" width="{vw}" height="20" fill="{vbg}"/></g>'
             '<g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11">'
             '<text x="{lx}" y="14">{label}</text><text x="{vx}" y="14">{value}</text></g></svg>\n')


def esc(text):
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def badge_svg(label, value):
    """A flat two-part badge (about 7 px per Verdana 11 px character)"""
    lw, vw = 7 * len(label) + 12, 7 * len(value) + 12
    return BADGE_SVG.format(w=lw + vw, lw=lw, vw=vw, lx=lw / 2, vx=lw + vw / 2, label=esc(label),
                            value=esc(value), lbg=LABEL_BG, vbg=VALUE_BG)


def latest_tag():
    try:
        return subprocess.run(['git', 'describe', '--tags', '--abbrev=0'], cwd=ROOT, capture_output=True,
                              text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return '?'


def badges(version):
    return {
        'version.svg': ('version', version),
        'license.svg': ('license', 'AAOL'),
        'panic.svg': ('panic', 'none'),
        'towel.svg': ('towel', 'required'),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=(__doc__ or '').split('\n')[0])
    ap.add_argument('--version', help='version to show (default: the latest git tag)')
    args = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (label, value) in badges(args.version or latest_tag()).items():
        (OUT / name).write_text(badge_svg(label, value), encoding='utf-8', newline='\n')
        print(f'{name}: {label} | {value}')


if __name__ == '__main__':
    main()
