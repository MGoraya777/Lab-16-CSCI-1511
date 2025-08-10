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
    name = repo.get('name', '(no anem)')
    url = repo.get('html_url')
    star_count = repo.get('stargazers_count', 0)
    owner = repo.get('owner', {}).get('login', '(no owner)')
    description = repo.get('description') or '(no description)'

    if url:
        repo_links,append(f"<a href='{url}'>{name}</a>")
    else:
        repo_links.append(name)

    stars.append(stars_count)
    hover_texts.append(f"{owner}<br />{description}")


# Make visualization.
title = "Most-Starred Python Projects on GitHub"
labels = {'x': 'Repository', 'y': 'Stars'}
fig = px.bar(x=repo_links, y=stars, title=title, labels=labels,
        hover_name=hover_texts)

fig.update_layout(title_font_size=28, xaxis_title_font_size=20,
        yaxis_title_font_size=20)

fig.show()