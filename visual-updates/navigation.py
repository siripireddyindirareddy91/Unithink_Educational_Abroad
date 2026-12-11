"""Add an explicit, accessible Home destination without changing existing links."""
from compositions import Nodes, edits

def apply(text, route):
    parser = Nodes(text)
    changes = []
    for node in parser.nodes:
        if node['tag'] != 'nav':
            continue
        attrs = node['attrs']
        if 'nav-desktop' not in attrs.get('class', '').split() and attrs.get('aria-label') != 'Mobile':
            continue
        if 'data-home-navigation' in parser.raw(node):
            continue
        current = ' aria-current="page"' if route == '/' else ''
        changes.append((node['open_end'], node['open_end'], '<a data-home-navigation href="/"' + current + '>Home</a>'))
    return edits(text, changes)
