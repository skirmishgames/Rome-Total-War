# Original line icons for the Rosetta print edition (24x24 grid).
import math, os

SW = 'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'


def laurel():
    s = []
    for side in (-1, 1):
        # branch arc from bottom centre up the side
        pts = []
        for k in range(7):
            a = math.radians(200 - k * 22) if side < 0 else math.radians(-20 + k * 22)
            a = math.radians(250 - k * 24) if side < 0 else math.radians(-70 + k * 24)
            x = 12 + side * 0 + 8.5 * math.cos(a)
            y = 12 - 8.5 * math.sin(a)
            pts.append((x, y))
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        s.append(f'<path d="{d}" fill="none" stroke="currentColor" {SW}/>')
        for k, (x, y) in enumerate(pts[1:], 1):
            ang = math.degrees(math.atan2(y - 12, x - 12)) + (90 if side > 0 else -90)
            s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2.6" ry="1.1" transform="rotate({ang + side*35:.0f} {x:.1f} {y:.1f})" fill="currentColor"/>')
    return ''.join(s)


ICONS = {
    # victory / game features
    'laurel': laurel(),
    # initiative: hourglass
    'hourglass': f'<path d="M6 3h12M6 21h12M7.5 3c0 5.5 4.5 6.5 4.5 9s-4.5 3.5-4.5 9M16.5 3c0 5.5-4.5 6.5-4.5 9s4.5 3.5 4.5 9" fill="none" stroke="currentColor" {SW}/>'
                 '<path d="M9.2 7.5h5.6L12 10.6z M8.6 19.6c0.8-2.2 2-3.2 3.4-3.6 1.4 0.4 2.6 1.4 3.4 3.6z" fill="currentColor"/>',
    # agents: watchful eye with hood arc
    'eye': f'<path d="M2.5 13c2.6-4.4 6-6.6 9.5-6.6s6.9 2.2 9.5 6.6c-2.6 4.4-6 6.6-9.5 6.6S5.1 17.4 2.5 13z" fill="none" stroke="currentColor" {SW}/>'
           '<circle cx="12" cy="13" r="3.4" fill="currentColor"/><circle cx="13.1" cy="11.9" r="1" fill="#fff"/>'
           f'<path d="M5 6.2C7.2 3.9 9.5 3 12 3s4.8 0.9 7 3.2" fill="none" stroke="currentColor" {SW}/>',
    # taxation: stack of coins
    'coins': ''.join(
        f'<path d="M5 {y}v2.6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V{y}" fill="none" stroke="currentColor" {SW}/>'
        f'<ellipse cx="12" cy="{y}" rx="7" ry="2.6" fill="{"currentColor" if y == 6 else "none"}" stroke="currentColor" stroke-width="1.7"/>'
        for y in (16, 11, 6)),
    # campaign: legion standard (vexillum)
    'standard': f'<path d="M12 2.5v19M6.5 5.5h11" fill="none" stroke="currentColor" {SW}/>'
                '<path d="M7.5 6.5h9v7.5l-1.5 1.6-1.5-1.6-1.5 1.6-1.5-1.6-1.5 1.6-1.5-1.6z" fill="currentColor"/>'
                '<circle cx="12" cy="2.6" r="1.6" fill="currentColor"/><circle cx="12" cy="10" r="1.6" fill="#fff"/>',
    # land battles: crossed swords
    'swords': f'<path d="M4 4l11 11M20 4L9 15" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"/>'
              f'<path d="M12.5 17.5l5-5M6.5 12.5l5 5M16 16l3.5 3.5M8 16l-3.5 3.5" fill="none" stroke="currentColor" {SW}/>'
              '<circle cx="20" cy="20" r="1.4" fill="currentColor"/><circle cx="4" cy="20" r="1.4" fill="currentColor"/>',
    # naval battles: trireme
    'ship': f'<path d="M12 3v11" fill="none" stroke="currentColor" {SW}/>'
            '<path d="M7.5 4.5h9l-1 7h-7z" fill="currentColor"/>'
            '<path d="M2 14h18.5l1.5-2-0.5 2.6L19 18H5.5z" fill="currentColor"/>'
            f'<path d="M6 18l-2 3.5M9.5 18l-1.5 3.5M13 18l-1 3.5M16.5 18l-0.5 3.5" fill="none" stroke="currentColor" {SW}/>',
    # spending: temple / public works
    'temple': '<path d="M2.5 8.5L12 3l9.5 5.5z" fill="currentColor"/>'
              f'<path d="M3 21h18M4 18.5h16M5.5 10.5v8M9.8 10.5v8M14.2 10.5v8M18.5 10.5v8M4 10h16" fill="none" stroke="currentColor" {SW}/>',
    # index / aids: scroll
    'scroll': f'<path d="M7 4h11a2 2 0 0 1 0 4h-1v10a2 2 0 0 1-2 2H5a2 2 0 0 1 0-4h1V6a2 2 0 0 1 1-2z" fill="none" stroke="currentColor" {SW}/>'
              f'<path d="M9.5 9h5M9.5 12h5M9.5 15h3" fill="none" stroke="currentColor" {SW}/>',
    # components: die
    'die': f'<rect x="3.5" y="3.5" width="17" height="17" rx="3.5" fill="none" stroke="currentColor" {SW}/>'
           + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="currentColor"/>' for x, y in ((8, 8), (16, 8), (12, 12), (8, 16), (16, 16))),
    # setup: board grid
    'board': f'<rect x="3" y="3" width="18" height="18" rx="2" fill="none" stroke="currentColor" {SW}/>'
             f'<path d="M3 9h18M3 15h18M9 3v18M15 3v18" fill="none" stroke="currentColor" stroke-width="1.2"/>'
             '<rect x="9.6" y="9.6" width="4.8" height="4.8" fill="currentColor"/>',
    # game map: folded map with route
    'map': f'<path d="M3 6l6-2.5 6 2.5 6-2.5v14.5L15 20.5 9 18 3 20.5z" fill="none" stroke="currentColor" {SW}/>'
           f'<path d="M9 3.5V18M15 6v14.5" fill="none" stroke="currentColor" stroke-width="1.1"/>'
           '<path d="M5.5 15.5c2-1 3-3.5 5.5-3.5s3 2 5 0.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="1.6 1.6"/>'
           '<circle cx="17.5" cy="11" r="1.6" fill="currentColor"/>',
    # game round: cycle
    'cycle': f'<path d="M19 12a7 7 0 0 1-12.2 4.7M5 12a7 7 0 0 1 12.2-4.7" fill="none" stroke="currentColor" {SW}/>'
             '<path d="M18.6 3.8v4.6H14z M5.4 20.2v-4.6H10z" fill="currentColor"/>',
    # introduction: open book
    'book': f'<path d="M12 6.5C9.8 5 7 4.5 3 4.8v13.5c4-0.3 6.8 0.2 9 1.7 2.2-1.5 5-2 9-1.7V4.8c-4-0.3-6.8 0.2-9 1.7zM12 6.5V20" fill="none" stroke="currentColor" {SW}/>',
    # quick reference: wax tablet with stylus
    'tablet': f'<rect x="4" y="3" width="13" height="18" rx="1.5" fill="none" stroke="currentColor" {SW}/>'
              f'<path d="M7 7.5h7M7 11h7M7 14.5h4.5" fill="none" stroke="currentColor" {SW}/>'
              f'<path d="M20.5 5.5L16 18.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
    # player setup: banner of factions
    'shield': f'<path d="M12 2.8l7.5 2.7v6c0 4.6-3.2 8-7.5 9.8-4.3-1.8-7.5-5.2-7.5-9.8v-6z" fill="none" stroke="currentColor" {SW}/>'
              '<path d="M12 6.5l1.4 3 3.2 0.3-2.4 2.1 0.8 3.1L12 13.4 9 15l0.8-3.1-2.4-2.1 3.2-0.3z" fill="currentColor"/>',
}


def svg(name, color):
    body = ICONS[name].replace('currentColor', color)
    if color == '#ffffff':
        body = body.replace('fill="#fff"', 'fill="#8c1c13"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">{body}</svg>'


def write_all():
    os.makedirs('assets/icons', exist_ok=True)
    for n in ICONS:
        for tag, col in (('r', '#8c1c13'), ('w', '#ffffff'), ('g', '#a3957f')):
            open(f'assets/icons/{n}_{tag}.svg', 'w').write(svg(n, col))


# which icon goes with which chapter and phase tab
CHAPTER_ICON = {
    'introduction': 'book', 'components-list': 'die', 'setup': 'board', 'the-game-map': 'map',
    'winning-the-game-victory-points': 'laurel', 'the-game-round': 'cycle', 'initiative-phase': 'hourglass',
    'agent-phase': 'eye', 'taxation-phase': 'coins', 'campaign-phase': 'standard', 'battle-armies': 'swords',
    'navies': 'ship', 'spending-phase': 'temple', 'reference-index': 'scroll', 'player-setup': 'shield',
    'quick-reference-guide': 'tablet', 'toc': 'scroll',
}
PHASE_ICON = {
    'GAME FEATURES & WIN CON.S': 'laurel', 'INITIATIVE PHASE': 'hourglass', 'AGENT PHASE': 'eye',
    'TAXATION PHASE': 'coins', 'CAMPAIGN PHASE': 'standard', 'LAND BATTLES': 'swords',
    'NAVAL BATTLES': 'ship', 'SPENDING PHASE': 'temple', 'INDEX & AIDS': 'scroll',
}

if __name__ == '__main__':
    write_all()
    # contact sheet for review
    cells = ''.join(f'<div style="display:inline-block;width:90px;text-align:center;margin:6px;font:9px sans-serif">'
                    f'<img src="assets/icons/{n}_r.svg" style="width:48px;height:48px"><br>{n}</div>' for n in ICONS)
    cells += '<div style="background:#8c1c13;padding:6px">' + ''.join(
        f'<img src="assets/icons/{n}_w.svg" style="width:32px;height:32px;margin:6px">' for n in ICONS) + '</div>'
    open('icons_preview.html', 'w').write(f'<html><body>{cells}</body></html>')
