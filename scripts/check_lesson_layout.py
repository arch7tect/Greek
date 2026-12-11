"""Guard the shared layout and self-contained links of current lessons."""
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
LESSONS = [
    'lesson-01-alphabet-and-greetings.md',
    'lesson-02-reading-and-stress.md',
    'lesson-03-introductions-and-eimai.md',
    'lesson-04-current.md',
    'lesson-05-current.md',
    'lesson-06-current.md',
    'lesson-07-current.md',
    'lesson-08-current.md',
    'lesson-09-current.md',
    'lesson-10-current.md',
    'lesson-11-current.md',
    'lesson-12-current.md',
    'lesson-13-current.md',
    'lesson-14-current.md',
    'lesson-15-current.md',
    'lesson-16-current.md',
    'lesson-17-current.md',
    'lesson-18-current.md',
    'lesson-19-current.md',
    'lesson-20-current.md',
    'lesson-21-current.md',
    'lesson-23-current.md',
    'lesson-24-current.md',
    'lesson-25-current.md',
    'lesson-26-current.md',
    'lesson-27-current.md',
    'lesson-28-current.md',
    'lesson-29-current.md',
]
EXPECTED = ['Что освоить', 'Разбор', 'Практика перед домашкой',
            'Домашнее задание']

def main():
    for name in LESSONS:
        number = int(name.split("-")[1])
        path = DOCS / 'lessons' / name
        text = path.read_text()
        headings = [re.sub(r'\s*\{.*', '', h) for h in re.findall(r'^## (.+)$', text, re.M)]
        assert headings == EXPECTED, (name, headings)
        assert 'Материалы и качество' not in text, name
        assert '**Статус:**' not in text, name
        assert 'первого прохода' not in text, name
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if target.startswith('https://'):
                assert urlparse(target).hostname in {'www.youtube.com', 'youtube.com', 'youtu.be'}, target
            elif not target.startswith('#'):
                assert (path.parent / target.split('#')[0].split('?')[0]).exists(), (name, target)
        assert text.count('.md-button') == 3, name
        assert '.md-button download' not in text, name
        assert f'lesson-{number:02}-phone-cards.pdf' in text, name
        assert f'lesson-{number:02}-homework.pdf' in text, name
    print(f'Lesson layout: {len(LESSONS)}/{len(LESSONS)}; downloads and internal links OK')

if __name__ == '__main__':
    main()
