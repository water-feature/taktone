"""Export the Core linker contract directly from the supported stock recipes."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'taktone-core/internal'))
from convert import BASE, GUARD, PROFILES, EXPECTED, UPDATE_MAX
from mod_adapter import HOOK, RAM_LOW, RAM_HIGH


def spans(profile):
    path = ROOT / f'taktone-core/internal/patch-data-{profile.version}.json'
    recipe = json.loads(path.read_text())
    if recipe['source_sha256']['digitakt:3'] != profile.image_sha256:
        raise ValueError('Recipe base differs from stock profile')
    offset = 0
    changes = []
    for op in recipe['ops']:
        size = op['bytes']
        # The adapter relocates the appended payload. Protect in-place edits only.
        if offset < profile.image_bytes:
            if op.get('copy') != 'digitakt:3' or op.get('offset') != offset:
                changes.append([BASE + offset, min(size, profile.image_bytes - offset)])
        offset += size
    if offset != recipe['image_bytes'] or offset < profile.image_bytes:
        raise ValueError('Unexpected recipe size')
    return changes


def manifest():
    protected = {p.version: spans(p) for p in PROFILES}
    allowed = [span for span in next(iter(protected.values()))
               if HOOK <= span[0] and sum(span) <= HOOK + 6]
    if not allowed or any(not all(s in runs for s in allowed) for runs in protected.values()):
        raise ValueError('Review startup call compatibility')
    return dict(schema=1, digitone={'version': '1.43', 'sha256': EXPECTED['digitone']},
                digitakt={p.version: p.file_sha256 for p in PROFILES},
                spans=protected, guard=GUARD, allow=allowed, ram=[RAM_LOW, RAM_HIGH],
                update_max=UPDATE_MAX)


if __name__ == '__main__':
    print(json.dumps(manifest(), indent=2))
