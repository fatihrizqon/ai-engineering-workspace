"""Render repository instructions and optional native roles."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def outputs():
    policy = (ROOT / 'instructions/engineering.md').read_text()
    for path in ('AGENTS.md', 'CLAUDE.md', '.github/copilot-instructions.md'):
        yield path, policy
    for card in sorted((ROOT / 'agents').glob('*.md')):
        name = card.stem
        body = card.read_text()
        description = body.splitlines()[2].split('. ')[1] + '.'
        prompt = 'Follow instructions/engineering.md. Read matching skills under skills/.\n' + body
        yield f'.codex/agents/{name}.toml', (
            f'name = "{name}"\ndescription = {json.dumps(description)}\n'
            f'developer_instructions = {json.dumps(prompt, ensure_ascii=False)}\n'
        )
        yield f'.claude/agents/{name}.md', (
            f'---\nname: {name}\ndescription: {json.dumps(description)}\n---\n\n{prompt}'
        )


if __name__ == '__main__':
    for path, content in outputs():
        target = ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)
