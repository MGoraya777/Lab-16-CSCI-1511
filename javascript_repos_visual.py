import requests
from plotly import offline

LANGUAGE = 'javascript'
API_URL = f'https://api.github.com/search/repositories?q=language:{LANGUAGE}&sort=stars&per_page=30'

print(f'Fetching top repositories for language: {LANGUAGE} ...')

try:
    response = requests.get(API_URL, timeout = 15)
    response.raise_for_status()
except requests.RequestException as e:
    print('Error talking to Github:', e)
    raise SystemExit(1)

data = response.json()
items = data.get('items', [])
print(f'Found {len(items)} repositories.')

repo_links = []
stars = []
hover_texts = []

for repo in items:
    name = repo.get('name', '(no name)')
    url = repo.get('html_url')
    star_count = repo.get('stargazers_count', 0)
    owner = repo.get('owner', {}).get('login', '(no owner)')
    description = repo.get('description') or '(no description)'

    if url:
        repo_links.append(f"<a href='{url}'>{name}</a>")
    else:
        repo_links.append(name)

    stars.append(star_count)
    hover_texts.append(f"{owner}<br />{description}")

data_chart = [{
    'type': 'bar',
    'x': repo_links,
    'y': stars,
    'hovertext': hover_texts,
    'marker': {'line': {'width':0.5}},
    'opacity': 0.9
}]

my_title = f'Most-Starred {LANGUAGE.capitalize()} Projects on GitHub'
my_layout = {
    'title': my_title,
    'xaxis': {
        'title': 'Repository',
        'tickangle': -45,
        'automargin': True
    },
    'yaxis': {'title': 'Stars'},
    'margin': {'b': 140},
}

fig = {'data': data_chart, 'layout': my_layout}
outfile = f'{LANGUAGE}_repos.html'
offline.plot(fig, filename=outfile)
print(f'Chart written to {outfile}, should open in your browser.')
