import argparse
import json
from pathlib import Path


def load_skills(root: Path) -> dict[str, str]:
    if not root.is_dir():
        raise ValueError(f'Skills directory not found: {root}')
    skills = {}
    for path in sorted(root.glob('*/SKILL.md')):
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f'Symbolic links are not supported: {path}')
        content = path.read_text(encoding='utf-8').strip()
        if not content.startswith('---\n'):
            raise ValueError(f'Missing front matter: {path}')
        parts = content.split('\n---\n', 1)
        if len(parts) != 2 or not parts[1].strip():
            raise ValueError(f'Missing skill body: {path}')
        header = parts[0].splitlines()[1:]
        fields = dict(line.split(':', 1) for line in header if ':' in line)
        if fields.get('name', '').strip() != path.parent.name or not fields.get('description', '').strip():
            raise ValueError(f'Invalid skill metadata: {path}')
        skills[path.parent.name] = content
    return skills


def main(argv=None):
    parser = argparse.ArgumentParser(description='Discover, validate and export local agent skills.')
    parser.add_argument('--skills-dir', type=Path, default=Path('skills'))
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list')
    sub.add_parser('validate')
    show = sub.add_parser('show')
    show.add_argument('name')
    sub.add_parser('export')
    args = parser.parse_args(argv)
    try:
        skills = load_skills(args.skills_dir)
        if args.command == 'list':
            print('\n'.join(skills))
        elif args.command == 'validate':
            if not skills:
                raise ValueError('No skills found')
            print(f'Validated {len(skills)} skill(s).')
        elif args.command == 'show':
            if args.name not in skills:
                raise ValueError(f'Unknown skill: {args.name}')
            print(skills[args.name])
        else:
            print(json.dumps(skills, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
