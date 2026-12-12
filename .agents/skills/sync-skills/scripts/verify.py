#!/usr/bin/env python3
"""Post-sync checks: frontmatter names, relative links, stray artifacts, and
references to tools or skills this prompt-only workspace does not ship.

Exits 1 when any problem is found.
"""
import importlib
import os
import pathlib
import re
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
root = pathlib.Path(subprocess.check_output(
    ['git', 'rev-parse', '--show-toplevel'], cwd=here, text=True).strip())
skip = {'.git', 'node_modules', '.claude'}
ok = True

# Frontmatter names must match their directories.
for p in sorted((root / '.agents/skills').glob('*/SKILL.md')):
    fm = re.match(r'\A---\s*\n(.*?)\n---(?:\n|$)', p.read_text(), re.DOTALL)
    if not fm:
        print(f'NO FRONTMATTER: {p.relative_to(root)}')
        ok = False
        continue
    name = re.search(r'^name:\s*(\S+)', fm.group(1), re.MULTILINE)
    if not name or name.group(1) != p.parent.name:
        print(f'NAME MISMATCH: {p.relative_to(root)}')
        ok = False
print('frontmatter ok' if ok else 'frontmatter problems above')


def raise_walk_error(error):
    raise error


def workspace_files(directory):
    """Prune private preferences, dependency trees and aliases before descent."""
    for current, dirs, files in os.walk(directory, onerror=raise_walk_error):
        folder = pathlib.Path(current)
        dirs[:] = [name for name in dirs if name not in skip
                   and folder / name != root / '.agents/local']
        if '__pycache__' in dirs:
            yield folder / '__pycache__'
            dirs.remove('__pycache__')
        for name in files:
            yield folder / name


# Relative links must resolve.
bad = []
stray = []
for doc in workspace_files(root):
    if doc.name in ('.DS_Store', '__pycache__') and root / '.agents' in doc.parents:
        stray.append(doc)
    if doc.suffix != '.md':
        continue
    if doc.is_symlink():
        target = doc.resolve()
        if not target.is_relative_to(root) or target.is_relative_to(root / '.agents/local'):
            bad.append(f'{doc.relative_to(root)} -> outside shared workspace')
            continue
    for n, line in enumerate(doc.read_text().splitlines(), 1):
        for raw in re.findall(r'\]\(([^)]+)\)', line):
            if '://' in raw or raw.startswith(('#', 'mailto:')):
                continue
            rel = raw.split('#')[0].strip('<>')
            if rel and not (doc.parent / rel).resolve().exists():
                bad.append(f'{doc.relative_to(root)}:{n} -> {raw}')
print(f'dangling links: {len(bad)}')
for b in bad:
    print(' ', b)

# No stray artifacts.
print(f'stray artifacts: {len(stray)}')
for s in stray:
    print(' ', s.relative_to(root))

# No references to tools or skills this workspace does not ship (see
# forbidden-refs.txt). A sync copies upstream wording verbatim, so scrub every
# hit listed here before reporting the sync as done.
sys.dont_write_bytecode = True  # keep the stray-artifact check clean
sys.path.insert(0, str(here))
leaks = importlib.import_module('leaks')

leak_hits = leaks.scan([root / '.agents' / 'skills'])
print(f'forbidden references: {len(leak_hits)}')
for h in leak_hits:
    print(' ', h)

raise SystemExit(0 if ok and not bad and not stray and not leak_hits else 1)
