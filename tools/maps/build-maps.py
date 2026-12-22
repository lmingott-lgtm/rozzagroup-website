#!/usr/bin/env python3
"""
build-maps.py - builds the "Custom HTML" blocks of the two maps of the
Rozza Group website (Internationality page).

Runs on YOUR computer only: nothing of this goes on the site.
Python 3.8+, no extra packages.

USAGE (macOS / Linux: python3; Windows: py)

  (from the folder tools/maps/)
  python3 build-maps.py incoming sources/world.svg  map-countries.txt ../../html/map-incoming.html
  python3 build-maps.py outflow  sources/europe.svg map-cities.txt    ../../html/map-outflow.html

The last argument is the file to write (UTF-8). Without it the result
goes to the screen.

Then open the .html file, copy everything, and paste it into the
Custom HTML block of the page (replacing its whole content).

INPUT FILES (one item per line, or separated by semicolons;
empty lines and lines starting with # are ignored)

  map-countries.txt (incoming) - countries in the order they light up;
  the name must be the one in the map (data-country="..."), the optional
  "= Label" changes the name shown below the map:
      Algeria
      United Kingdom = UK

  map-cities.txt (outflow) - "Name: x, y" in pixel coordinates of
  europe.svg (1000 x 684); an optional line "origin = Name: x, y"
  changes the origin (default Trieste: 570, 480);
  it can be on any line, also as origin="Trieste: 570, 480":
      origin = Trieste: 570, 480
      Ancona: 570, 515

Countries not found in the map are reported on the screen (stderr).
"""

import html
import re
import sys

DEFAULT_ORIGIN = "Trieste: 570, 480"

CREDITS = {
    "incoming": "World map adapted from Simplemaps.com. Original map licensed "
                "under the MIT License. Copyright \u00a9 2020 Pareto Software, "
                "LLC DBA Simplemaps.com. Modified for the Rozza Group website.",
    "outflow": "Europe map adapted from Simplemaps.com. Modified for the "
               "Rozza Group website.",
}

LIST_LABEL = {
    "incoming": "Countries represented in the group",
    "outflow": "Destination cities",
}


def fail(message):
    sys.exit("build-maps: " + message)


def read_lines(path):
    """Non-empty lines of a text file, without comments.
    Semicolons also separate items."""
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    items = []
    for row in text.splitlines():
        if row.strip().startswith("#"):
            continue
        for line in row.split(";"):
            if line.strip():
                items.append(line.strip())
    return items


def read_svg(path):
    """The map, ready to be inlined: no XML declaration, comments or doctype."""
    with open(path, encoding="utf-8-sig") as f:
        svg = f.read()
    svg = re.sub(r"<\?xml.*?\?>", "", svg, flags=re.S)
    svg = re.sub(r"<!DOCTYPE.*?>", "", svg, flags=re.S | re.I)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = svg.strip()
    if not svg.startswith("<svg"):
        fail(path + " does not look like an SVG file")
    return svg


def point(line):
    """'Name: x, y' -> (name, x, y), or None."""
    m = re.match(r"^(.+?)\s*:\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)$", line.strip())
    if not m:
        return None
    return m.group(1), float(m.group(2)), float(m.group(3))


def num(value):
    """Number without useless decimals (570.0 -> 570)."""
    return ("%.2f" % value).rstrip("0").rstrip(".")


def curve(origin, city):
    """Quadratic curve rising in the middle, in proportion to the
    distance."""
    (_, x1, y1), (_, x2, y2) = origin, city
    mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
    distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    lift = min(80, max(24, distance * 0.18))
    return "M %s %s Q %s %s %s %s" % (
        num(x1), num(y1), num(mid_x), num(mid_y - lift), num(x2), num(y2))


def add_attributes(tag, n):
    """Adds class "is-on" and style "--n: n" to an opening tag."""
    if re.search(r'\sclass="', tag):
        tag = re.sub(r'(\sclass=")', r"\1is-on ", tag, count=1)
    else:
        tag = re.sub(r"^(<[\w:-]+)", r'\1 class="is-on"', tag, count=1)
    if re.search(r'\sstyle="', tag):
        tag = re.sub(r'(\sstyle=")', r"\1--n: %d; " % n, tag, count=1)
    else:
        tag = re.sub(r"^(<[\w:-]+)", r'\1 style="--n: %d"' % n, tag, count=1)
    return tag


def labels(items):
    """<li> of the list below the map; --n gives the order."""
    return "\n".join(
        '\t\t<li class="rg-label rg-label--orange" style="--n: %d">%s</li>'
        % (n, html.escape(label)) for n, label in enumerate(items, 1))


def figure(kind, svg, items_html, count):
    return (
        '<figure class="rg-map rg-map--%(kind)s" style="--count: %(count)d">\n'
        '\t<div class="rg-map__svg">\n%(svg)s\n\t</div>\n'
        '\t<figcaption class="rg-map__credits rg-caption">%(credits)s</figcaption>\n'
        '\t<ul class="rg-map__list" aria-label="%(label)s">\n%(items)s\n\t</ul>\n'
        '</figure>\n'
    ) % {
        "kind": kind,
        "count": max(count, 1),
        "svg": svg,
        "credits": html.escape(CREDITS[kind]),
        "label": html.escape(LIST_LABEL[kind]),
        "items": items_html,
    }


def incoming(svg, lines):
    shown = []
    n = 0
    for line in lines:
        name, _, label = (part.strip() for part in line.partition("="))
        label = label or name
        spellings = {name, html.escape(name, quote=False), html.escape(name)}
        pattern = re.compile(
            r'<[\w:-]+[^>]*\sdata-country="(?:%s)"[^>]*>'
            % "|".join(re.escape(s) for s in spellings))
        if not pattern.search(svg):
            print('build-maps: country not found in the map: "%s" '
                  "(see sources/countries.txt)" % name, file=sys.stderr)
            continue
        n += 1
        svg = pattern.sub(lambda m, k=n: add_attributes(m.group(0), k), svg)
        shown.append(label)
    return figure("incoming", svg, labels(shown), len(shown))


def outflow(svg, lines):
    origin = point(DEFAULT_ORIGIN)
    rest = []
    for line in lines:
        # "origin = Trieste: 570, 480" (also origin="..."),
        # on any line of the file
        if re.match(r"(?i)^origin\b", line):
            value = re.sub(r"(?i)^origin\s*[=:]?\s*", "", line).strip("\"' ")
            origin = point(value) or fail(
                "the origin line must be: origin = Name: x, y")
        else:
            rest.append(line)
    lines = rest

    cities = []
    for line in lines:
        city = point(line)
        if city:
            cities.append(city)
        else:
            print('build-maps: line skipped, not "Name: x, y": "%s"' % line,
                  file=sys.stderr)

    paths, dots = [], []
    for n, city in enumerate(cities, 1):
        paths.append('\t\t<path class="rg-map__line" pathLength="1" style="--n: %d" d="%s"/>'
                     % (n, curve(origin, city)))
        dots.append('\t\t<circle class="rg-map__point" style="--n: %d" cx="%s" cy="%s" r="3.8"/>'
                    % (n, num(city[1]), num(city[2])))

    _, ox, oy = origin
    layers = (
        '\t<g class="rg-map__lines">\n%s\n\t</g>\n'
        '\t<g class="rg-map__points">\n'
        '\t\t<circle class="rg-map__origin-ring" cx="%s" cy="%s" r="7"/>\n'
        '\t\t<circle class="rg-map__origin" cx="%s" cy="%s" r="4.5"/>\n%s\n\t</g>\n'
    ) % ("\n".join(paths), num(ox), num(oy), num(ox), num(oy), "\n".join(dots))

    end = svg.rfind("</svg>")
    svg = svg[:end] + layers + svg[end:]
    return figure("outflow", svg, labels([c[0] for c in cities]), len(cities))


def main():
    if len(sys.argv) not in (4, 5) or sys.argv[1] not in ("incoming", "outflow"):
        sys.exit(__doc__)
    kind, svg_path, list_path = sys.argv[1:4]
    svg = read_svg(svg_path)
    lines = read_lines(list_path)
    build = incoming if kind == "incoming" else outflow
    result = build(svg, lines)
    if len(sys.argv) == 5:
        with open(sys.argv[4], "w", encoding="utf-8", newline="\n") as f:
            f.write(result)
        print("build-maps: written " + sys.argv[4], file=sys.stderr)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
