"""Render a contribution snake from GitHub GraphQL JSON on stdin. No dependencies."""
import json
import sys
from datetime import date
from pathlib import Path

weeks = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
assert 51 <= len(weeks) <= 54
weeks = weeks[-14:]
days = {(i, (date.fromisoformat(day['date']).weekday()+1)%7): int(day['contributionCount'])
        for i, week in enumerate(weeks) for day in week['contributionDays']}
active = {p for p, value in days.items() if value > 0}
# Sweep the grid from the most recent active column. Only visit rows with activity.
route = []
x = max((p[0] for p in active), default=len(weeks)-1)
for y in range(7):
    xs = [a for a,b in active if b == y]
    if route:
        route.append((x, y))
    if not xs:
        continue
    for target in sorted({min(xs),max(xs)}, key=lambda a: abs(a-x)):
        if not route:
            route.append((x,y))
        while x != target:
            x += 1 if x < target else -1
            route.append((x,y))
assert active.issubset(route)
width = 16*len(weeks)+16
duration = max(9, len(route)*.115)
def pct(i):
    return 4 + 90 * i/(len(route)+8)
def pos(p):
    return (10+p[0]*16, 10+p[1]*16)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 128" role="img">',
       '<title>最近 14 周 GitHub 贡献日历</title>']
css = ['.trail{opacity:0}.cell{fill:#e9eff5}@media(prefers-color-scheme:dark){.cell{fill:#213040}}',
       '@media(prefers-reduced-motion:no-preference){',
       f'.trail{{animation:run {duration:.2f}s linear infinite}}',
       '@keyframes run{0%,3%,98%,100%{opacity:0}4%,94%{opacity:1}']
for i,p in enumerate(route):
    x,y=pos(p)
    css.append(f'{pct(i):.3f}%{{transform:translate({x}px,{y}px)}}')
css.append('}')
for p,v in days.items():
    x,y=pos(p)
    svg.append(f'<rect class="cell" x="{x}" y="{y}" width="12" height="12" rx="3"/>')
    if v:
        i=route.index(p)
        color = ['#71dbc2','#27ba9e','#098778','#055c5a'][sum(v>=t for t in (3,6,10))]
        svg.append(f'<rect class="c{i}" x="{x}" y="{y}" width="12" height="12" rx="3" fill="{color}"/>')
        css.append(f'.c{i}{{animation:e{i} {duration:.2f}s linear infinite}}@keyframes e{i}{{0%,{pct(i):.3f}%,100%{{opacity:1}}{pct(i+1):.3f}%,96%{{opacity:0}}}}')
css.append('}')
svg.insert(2,'<style>'+''.join(css)+'</style>')
for j in reversed(range(6)):
    color=['#fa9e38','#6778eb','#628ced','#53a2e1','#55bcd9','#74d3d8'][j]
    delay=j*.9*duration/(len(route)+8)
    svg.append(f'<rect class="trail" width="12" height="12" rx="4" fill="{color}" style="animation-delay:{delay:.3f}s"/>')
svg.append('</svg>')
Path('assets/contributions.svg').write_text('\n'.join(svg)+'\n')
