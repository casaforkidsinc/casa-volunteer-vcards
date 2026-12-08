#!/usr/bin/env python3
"""Generate static CASA advocate cards from advocates/*.json using only Python's standard library."""
import html, json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = (ROOT / 'template' / 'index.html').read_text(encoding='utf-8')
ASSETS = ROOT / 'assets'
ADVOCATES = ROOT / 'advocates'
OUT = ROOT / 'vcard'


def vcard_escape(value):
    return str(value or '').replace('\\', '\\\\').replace(';', r'\;').replace(',', r'\,').replace('\n', r'\n')


def build_vcf(person, destination):
    first, last = person['first_name'], person['last_name']
    full = f"{first} {last}".strip()
    street = person.get('street', '')
    city = person.get('city', '')
    state = person.get('state', '')
    postal = person.get('postal_code', '')
    country = person.get('country', '')
    lines = [
        'BEGIN:VCARD', 'VERSION:3.0',
        f'N;CHARSET=UTF-8:{vcard_escape(last)};{vcard_escape(first)};;;',
        f'FN;CHARSET=UTF-8:{vcard_escape(full)}',
        f'ORG:{vcard_escape(person.get("organization", ""))}',
        f'TITLE:{vcard_escape(person.get("title", ""))}',
        f'ADR;TYPE=WORK:;;{vcard_escape(street)};{vcard_escape(city)};{vcard_escape(state)};{vcard_escape(postal)};{vcard_escape(country)}',
    ]
    if person.get('email'): lines.append(f'EMAIL;TYPE=WORK:{vcard_escape(person["email"])}')
    if person.get('website'): lines.append(f'URL:{vcard_escape(person["website"])}')
    lines.append('END:VCARD')
    destination.write_text('\r\n'.join(lines) + '\r\n', encoding='utf-8')


def render(person):
    slug = person['slug']
    full = f"{person['first_name']} {person['last_name']}".strip()
    address = ', '.join(x for x in [person.get('street'), person.get('city'), person.get('state'), person.get('postal_code'), person.get('country')] if x)
    vcf_name = slug + '.vcf'
    values = {
        'FULL_NAME': full, 'TITLE': person.get('title', ''), 'ORG': person.get('organization', ''),
        'ADDRESS': address, 'VCF_FILE': vcf_name, 'WEBSITE': person.get('website', '#'),
        'EMAIL': person.get('email', ''), 'SOCIAL_URL': person.get('social_url', '#')
    }
    page = TEMPLATE
    for key, value in values.items():
        page = page.replace('$' + key, html.escape(str(value), quote=True))
    target = OUT / slug
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.html').write_text(page, encoding='utf-8')
    shutil.copy2(ASSETS / 'card.css', target / 'card.css')
    shutil.copy2(ASSETS / 'qrcode.min.js', target / 'qrcode.min.js')
    shutil.copy2(ASSETS / person['photo'], target / 'photo.webp')
    shutil.copy2(ASSETS / person['cover'], target / 'cover.webp')
    build_vcf(person, target / vcf_name)
    return full, slug


def main():
    OUT.mkdir(exist_ok=True)
    generated = []
    for path in sorted(ADVOCATES.glob('*.json')):
        person = json.loads(path.read_text(encoding='utf-8'))
        generated.append(render(person))
    links = '\n'.join(f'<li><a href="./vcard/{slug}/">{html.escape(name)}</a></li>' for name, slug in generated)
    root_page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>CASA for Kids | Advocate Cards</title><style>body{font:16px Arial,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#17212b}header{background:#00447c;color:white;padding:24px;border-radius:12px}a{color:#00447c}header a{color:white}</style></head><body><header><h1>CASA for Kids, Inc.</h1><p>Advocate Digital Contact Cards</p></header><h2>Advocate cards</h2><ul>''' + links + '''</ul></body></html>'''
    (ROOT / 'index.html').write_text(root_page, encoding='utf-8')
    print(f'Generated {len(generated)} card(s): ' + ', '.join(f'{name} ({slug})' for name, slug in generated))

if __name__ == '__main__':
    main()
