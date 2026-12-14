"""Add accessible Home/College AI destinations while retaining every existing link."""
from compositions import Nodes, edits

def apply(text, route):
    parser=Nodes(text);changes=[]
    for node in parser.nodes:
        if node['tag']!='nav':continue
        attrs=node['attrs']
        if 'nav-desktop' not in attrs.get('class','').split() and attrs.get('aria-label')!='Mobile':continue
        raw=parser.raw(node)
        if 'data-home-navigation' not in raw:
            current=' aria-current="page"' if route=='/' else ''
            changes.append((node['open_end'],node['open_end'],'<a data-home-navigation href="/"'+current+'>Home</a>'))
        if 'data-college-ai-navigation' not in raw:
            target=next((n for n in parser.nodes if n['tag']=='a' and n['start']>node['start'] and n['end']<node['end'] and n['attrs'].get('href','').rstrip('/').endswith('/tools')),None)
            if target:changes.append((target['end'],target['end'],'<a data-college-ai-navigation class="college-ai-nav-link" href="/study-in-india/college-ai">College AI Engine</a>'))
    return edits(text,changes)
