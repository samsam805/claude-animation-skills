#!/usr/bin/env python3
"""/data-center-facts: spec.json -> a sourced explainer reel in the Data Center Facts look (silent; 1080x1920, or 1920x1080 with "size": "wide").

    python3 build.py <spec.json> [--snap 1.5,3.2]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import anim  # noqa: E402

DEFAULTS = {
    'scenes': None,
    'size': 'tall',
    'draft': '',
    'brand': {
        'name': 'American Data Center Facts',
        'by': 'by The Mohave Skeptic, a Mohave County resident',
        'link_label': 'Read the full story, with every source:',
        'link': 'themohaveskeptic.substack.com',
        'note': 'Made with AI assistance. No industry money.',
    },
}

ICONS = ['water', 'loop', 'fans', 'home', 'total']
SIZES = {'tall': (1080, 1920), 'wide': (1920, 1080)}

# scene type -> (default seconds, fields it can't do without)
SCENES = {
    'hook': (4.5, ['title']),
    'number': (5.0, ['title', 'value', 'unit', 'source']),
    'drop': (6.5, ['title', 'before', 'after', 'value', 'source']),
    'limits': (6.5, ['title', 'day', 'night', 'source']),
    'compare': (6.0, ['title', 'bars', 'source']),
    'checklist': (6.0, ['title', 'items', 'source']),
    'loops': (11.0, ['title', 'open', 'closed', 'source']),
    'inside': (12.0, ['title', 'steps', 'source']),
    'seasons': (11.0, ['title', 'cool', 'hot', 'note', 'source']),
    'tank': (7.0, ['title', 'unit', 'full', 'slice', 'source']),
    'chain': (12.0, ['title', 'parts', 'source']),
    'end': (4.0, []),
}


def length(scene):
    return float(scene.get('dur', SCENES[scene['type']][0]))


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def check(spec):
    if spec['size'] not in SIZES:
        sys.exit(f'spec: "size" is one of {", ".join(SIZES)}')
    scenes = spec['scenes']
    if not isinstance(scenes, list) or not scenes:
        sys.exit('spec: "scenes" needs at least one scene')
    for i, s in enumerate(scenes, 1):
        kind = s.get('type')
        if kind not in SCENES:
            sys.exit(f'spec: scene {i} has type {kind!r}; use one of {", ".join(SCENES)}')
        missing = [f for f in SCENES[kind][1] if s.get(f) in (None, '', [])]
        if missing:
            sys.exit(f'spec: scene {i} ({kind}) is missing {", ".join(missing)}')
        if not is_number(s.get('dur', 1)) or s.get('dur', 1) < 1:
            sys.exit(f'spec: scene {i} ({kind}): "dur" is seconds, 1 or more')
        if kind == 'drop':
            for f in ('before', 'after'):
                if not (isinstance(s[f], list) and len(s[f]) == 2 and all(map(is_number, s[f])) and s[f][0] <= s[f][1]):
                    sys.exit(f'spec: scene {i} (drop): "{f}" is a range, [low, high]')
        if kind == 'compare' and not all(is_number(b.get('value')) and b['value'] >= 0 for b in s['bars']):
            sys.exit(f'spec: scene {i} (compare): every bar needs a "value" of 0 or above')
        if kind == 'compare' and max(b['value'] for b in s['bars']) <= 0:
            sys.exit(f'spec: scene {i} (compare): at least one bar must be above 0')
        if kind == 'inside' and len(s['steps']) != 3:
            sys.exit(f'spec: scene {i} (inside): "steps" is 3 captions: campus, rack, chip')
        if kind == 'tank' and not (is_number(s['full'].get('value')) and is_number(s['slice'].get('value'))
                                   and 0 < s['slice']['value'] <= s['full']['value']):
            sys.exit(f'spec: scene {i} (tank): "slice" must be above 0 and no bigger than "full"')
        if kind == 'chain' and not all(p.get('icon') in ICONS and p.get('name') and p.get('rule') for p in s['parts']):
            sys.exit(f'spec: scene {i} (chain): every part needs a name, a rule and an icon ({", ".join(ICONS)})')
        for f in {'number': ['value'], 'drop': ['value'], 'limits': ['day', 'night']}.get(kind, []):
            if not is_number(s[f]):
                sys.exit(f'spec: scene {i} ({kind}): "{f}" must be a plain number')
        s['dur'] = length(s)
    spec['brand'] = {**DEFAULTS['brand'], **spec['brand']}


if __name__ == '__main__':
    anim.build(HERE / 'template.html', DEFAULTS, duration=lambda s: sum(map(length, s['scenes'])), check=check,
               size=lambda s: SIZES[s['size']])
