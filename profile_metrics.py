"""Draw a profile dashboard from GitHub's public contribution data."""
import json
import os
from collections import Counter
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

QUERY = """
query($login:String!, $after:String) {
  user(login:$login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount weekday } }
      }
    }
    repositories(first:50, after:$after, privacy:PUBLIC, ownerAffiliations:[OWNER], isFork:false) {
      nodes { stargazerCount primaryLanguage { name } }
      pageInfo { endCursor hasNextPage }
    }
  }
}
"""


def fetch():
    repos, cursor = [], None
    while True:
        variables = {'login': os.environ['GITHUB_REPOSITORY_OWNER'], 'after': cursor}
        request = Request('https://api.github.com/graphql',
                          data=json.dumps(dict(query=QUERY, variables=variables)).encode(),
                          headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'],
                                   'Content-Type': 'application/json'})
        with urlopen(request, timeout=30) as response:
            payload = json.load(response)
        if payload.get('errors'):
            raise ValueError(payload['errors'])
        user = payload['data']['user']
        page = user['repositories']
        repos.extend(page['nodes'])
        if not page['pageInfo']['hasNextPage']:
            return user, repos
        cursor = page['pageInfo']['endCursor']


def render(user, repos):
    activity = user['contributionsCollection']
    cal = activity['contributionCalendar']
    weeks = cal['weeks']
    days = [day for week in weeks for day in week['contributionDays']]
    best = run = 0
    for day in days:
        run = run + 1 if day['contributionCount'] else 0
        best = max(best, run)
    peak = max(1, max(day['contributionCount'] for day in days))
    languages = Counter(r['primaryLanguage']['name'] for r in repos if r['primaryLanguage'])
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="612" viewBox="0 0 1080 612">',
           '<rect width="1080" height="612" rx="20" fill="#03080b"/>']

    def label(x, y, value, size=18, color='#afc6d0'):
        svg.append(f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{color}">{escape(str(value))}</text>')

    label(36, 40, 'GITHUB  /  ' + days[0]['date'] + '  —  ' + days[-1]['date'], 18, '#56e7fc')
    stats = [('Contributions', cal['totalContributions']),
             ('Commits', activity['totalCommitContributions']),
             ('Pull requests', activity['totalPullRequestContributions']),
             ('Best streak', str(best) + 'd'),
             ('Followers', user['followers']['totalCount']),
             ('Stars', sum(r['stargazerCount'] for r in repos))]
    for i, (title, number) in enumerate(stats):
        label(36 + i*174, 94, number, 34, 'white')
        label(36 + i*174, 124, title)
    for i, week in enumerate(weeks):
        for day in week['contributionDays']:
            j = day['weekday']
            n = day['contributionCount']
            x = 151 + i * 17 - j * 16
            y = 246 + i * 1.64 + j * 9
            h = 2 + 78 * (n/peak)**0.6
            top, left, right = ('#54efbb','#158678','#095161') if n else ('#192c37','#13202c','#0c161b')
            if n and n >= peak/2:
                top, left, right = '#91ffff','#12adcc','#076599'
            svg.append(f'<g transform="translate({x} {y:.1f})"><title>{day["date"]}: {n}</title>'
                       f'<path fill="{left}" d="M-15 0l15 6v-{h:.1f}l-15-6Z"/>'
                       f'<path fill="{right}" d="M0 6l15-6v-{h:.1f}l-15 6Z"/>'
                       f'<path fill="{top}" d="M-15 -{h:.1f}l15-6 15 6-15 6Z"/></g>')
    label(35, 426, 'PRIMARY LANGUAGES  /  PUBLIC NON-FORK REPOSITORIES', 16, '#54efbb')
    label(35, 465, '    '.join(f'{name}  {count}' for name, count in languages.most_common(5)), 19, 'white')
    by_day = Counter()
    for day in days:
        by_day[day['weekday']] += day['contributionCount']
    scale = max(1, max(by_day.values()))
    label(35, 518, 'CONTRIBUTIONS BY WEEKDAY', 16, '#54efbb')
    for index, name in enumerate(['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']):
        x = 35 + 146 * index
        label(x, 555, f'{name} {by_day[index]}', 18, 'white')
        svg.append(f'<rect x="{x}" y="570" width="120" height="8" rx="4" fill="#192c37"/>')
        svg.append(f'<rect x="{x}" y="570" width="{120*by_day[index]/scale:.1f}" height="8" rx="4" fill="#54efbb"/>')
    return ''.join(svg) + '</svg>'


if __name__ == '__main__':
    image = render(*fetch())
    ElementTree.fromstring(image)
    Path('activity-3d.svg').write_text(image, encoding='utf-8')
