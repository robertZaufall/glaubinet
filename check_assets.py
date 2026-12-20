"""Validate the hub offline and optionally stage only its public files for Pages."""
import argparse
import re
from html.parser import HTMLParser
from pathlib import Path
from shutil import copyfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
PUBLIC_FILES = (
    'index.html', 'robots.txt', 'favicon.svg',
    'site-assets/favicon.svg', 'site-assets/hub.css', 'site-assets/hub.js',
    'site-assets/fonts/fonts.css',
    'site-assets/fonts/spacemono-OFL.txt', 'site-assets/fonts/syne-OFL.txt',
)


def css_urls(file):
    return [url.strip() for url in re.findall(r'url\(\s*["\']?([^\)"\']+)', file.read_text())]


def stage(destination):
    # Require a fresh directory so a previous build cannot leak extra files.
    destination.mkdir()
    font_dir = Path('site-assets/fonts')
    names = {urlsplit(url).path for url in css_urls(ROOT / font_dir / 'fonts.css')}
    fonts = [
        font_dir / name for name in sorted(names)
        if Path(name).name == name and name.endswith('.woff2')
    ]
    for relative in [*PUBLIC_FILES, *fonts]:
        source = ROOT / relative
        if source.resolve() != source or not source.is_file():
            raise ValueError(f'Expected a regular file: {source}')
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source, target)


class Assets(HTMLParser):
    def __init__(self, root=ROOT):
        super().__init__()
        self.root = root

    def check(self, url, base):
        if url.startswith(('data:', '#', 'blob:')) or unquote(url).startswith('#'):
            return
        parsed = urlsplit(url)
        if parsed.netloc or parsed.scheme:
            raise ValueError('External asset: ' + url)
        path = unquote(parsed.path)
        file = (self.root / path.lstrip('/') if path.startswith('/') else base / path).resolve()
        if self.root not in file.parents or not file.is_file():
            raise ValueError(f'Missing or out-of-site asset: {file}')

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'style' or (tag == 'script' and not a.get('src')):
            raise ValueError(f'Inline <{tag}> blocked by the hub CSP')
        if 'style' in a or any(name.startswith('on') for name in a):
            raise ValueError(f'Inline style or event handler on <{tag}> blocked by the hub CSP')
        if tag in ('img', 'script', 'iframe', 'source', 'video', 'audio') and a.get('src'):
            self.check(a['src'], self.root)
        if tag == 'link' and a.get('href') and set(a.get('rel', '').split()) & {
            'stylesheet', 'icon', 'preload', 'preconnect', 'dns-prefetch'
        }:
            self.check(a['href'], self.root)
        if a.get('srcset'):
            for part in a['srcset'].split(','):
                self.check(part.strip().split()[0], self.root)


def validate(root=ROOT):
    assets = Assets(root)
    index = root / 'index.html'
    assets.feed(index.read_text())
    assets.close()
    for file in [index, *root.glob('assets/**/*.css'), *root.glob('site-assets/**/*.css')]:
        for url in css_urls(file):
            assets.check(url, file.parent)
    print('Local assets verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', type=Path, help='Create and validate a new Pages directory')
    args = parser.parse_args()
    if args.stage:
        stage(args.stage)
        validate(args.stage.resolve())
    else:
        validate()
