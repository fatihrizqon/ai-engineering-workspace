"""Offline checks for the workspace's restricted Markdown and adapter formats."""
import json
import re
import sys
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'adapters'))
from render import outputs


def check(condition, message):
    if not condition:
        raise SystemExit(f'FAIL {message}')


skills = list(root.glob('skills/*/SKILL.md'))
roles = list(root.glob('agents/*.md'))
flows = list(root.glob('workflows/*.md'))
check(len(skills) >= 19 and len(roles) >= 10 and len(flows) >= 15, 'catalog incomplete')
names = {p.parent.name for p in skills}
for path in skills:
    name = path.parent.name
    check(re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) and len(name) <= 64, path)
    body = path.read_text()
    check(re.match(r'^---\nname: ' + name + r'\ndescription: Use to [^\n:#]{1,1017}\n---\n', body), path)
    check(all(item in body for item in ('**Example**', '**Validate**', 'https://')), path)
for path in roles:
    refs = re.search(r'Use relevant skills from (.+)\.', path.read_text())
    check(refs and set(refs[1].split(', ')) <= names, path)
for path in flows:
    check(all(x in path.read_text() for x in ('Requires ', 'Deliver ', 'Verify ', 'SKILL.md')), path)
for directory in ('templates', 'docs', 'instructions', 'workflows', 'integrations', 'evaluations', 'adapters', 'agents', 'skills'):
    files = list((root / directory).rglob('*.md'))
    check(files, directory)
    for path in files:
        check(path.read_text().strip(), path)
        for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if not link.startswith('https://'):
                check((path.parent / link).is_file(), link)
for path, content in outputs():
    check((root / path).read_text() == content, f'{path} needs regeneration')
    if path.endswith('.toml'):
        check(tomllib.loads(content)['name'] == Path(path).stem, path)
    elif path.startswith('.claude'):
        json.loads(content.splitlines()[2].removeprefix('description: '))
print(f'PASS {len(skills)} skills, {len(roles)} roles, {len(flows)} workflows, links and adapters')
