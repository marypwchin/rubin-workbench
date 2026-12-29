"""Report changes in the source of Rubin's documentation since it was read.

rubin_docs_read.csv lists pages of Rubin's documentation on which statements in
this repository rest. Each row gives the page, the file in one of Rubin's
public repositories from which the page is built, the latest commit to that
file on the day the page was read, the date of that commit, and the day of the
reading.
This script asks GitHub for the latest commit to each file and fails when it
differs from the recorded one: the page is then read again, and the statements
that rest on it are checked. The script also fails when the repository cites a
page of the DP1 or DP2 documentation or of the schema browser that has no row
in the file, and lists such pages.

After a page has been read again,
    python scripts/check_rubin_docs.py --read URL [URL ...]
records the latest commit and today's date in its row. A new page gets a row
with its url, repository and path first, the three other fields empty.
"""
import argparse
import csv
from datetime import date
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / 'scripts' / 'rubin_docs_read.csv'
CITED = re.compile(r'https://(?:dp[12]\.lsst\.io|sdm-schemas\.lsst\.io)/'
                   r'[^\s<>()\[\]"\'|,\\]*')


def latest_commit(repository, path):
    """Return the hash and the date of the latest commit to a file."""
    request = Request(
        f'https://api.github.com/repos/{repository}/commits'
        f'?per_page=1&path={quote(path)}',
        headers={'Accept': 'application/vnd.github+json',
                 'User-Agent': 'rubin-workbench'})
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        request.add_header('Authorization', f'Bearer {token}')
    with urlopen(request, timeout=30) as response:
        commits = json.load(response)
    if not commits:
        return '', ''
    return commits[0]['sha'], commits[0]['commit']['committer']['date'][:10]


def cited_pages():
    """Return the documentation pages cited in the repository's text files."""
    listing = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others',
                              '--exclude-standard'], cwd=ROOT, check=True,
                             capture_output=True, text=True).stdout
    pages = set()
    for name in listing.split('\0'):
        path = ROOT / name
        if (path.suffix in {'.md', '.ipynb', '.csv'} and path.is_file()
                and path != RECORD):
            text = path.read_text(encoding='utf-8')
            pages.update(url.split('#')[0].rstrip('.')
                         for url in CITED.findall(text))
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--read', nargs='+', metavar='URL', default=[],
                        help="record the latest commit and today's date "
                             "for these pages")
    arguments = parser.parse_args()

    with open(RECORD, newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))

    if arguments.read:
        without_row = set(arguments.read) - {row['url'] for row in rows}
        if without_row:
            raise SystemExit('No row for: ' + ', '.join(sorted(without_row)))
        for row in rows:
            if row['url'] in arguments.read:
                row['commit'], row['committed'] = latest_commit(
                    row['repository'], row['path'])
                row['read'] = date.today().isoformat()
        with open(RECORD, 'w', newline='', encoding='utf-8') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]),
                                    lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
        print(f'Recorded {len(arguments.read)} page(s) as read today.')
        return 0

    changed = 0
    for row in rows:
        commit, committed = latest_commit(row['repository'], row['path'])
        if commit != row['commit']:
            changed += 1
            print(f"Changed since it was read on {row['read']}: {row['url']}")
            print(f"    {row['path']}: {row['commit'][:7]} "
                  f"({row['committed']}) -> "
                  f"{commit[:7] or 'no commit found'} ({committed})")
            print(f"    https://github.com/{row['repository']}/commits/main/"
                  f"{row['path']}")
    without_row = sorted(cited_pages() - {row['url'] for row in rows})
    for url in without_row:
        print(f'Cited without a recorded reading: {url}')
    print(f'Checked {len(rows)} pages; {changed} changed; '
          f'{len(without_row)} cited without a recorded reading.')
    return changed + len(without_row)


if __name__ == '__main__':
    raise SystemExit(bool(main()))
