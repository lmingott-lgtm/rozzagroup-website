# Rozza Group website – design without custom code

The Rozza Group website (SISSA mathLab) runs on **GeneratePress 3.x (free)** with no theme files
or plugins of its own. The whole design is one stylesheet pasted into the Customizer; the
interactive parts are built with core blocks, plus two *Custom HTML* blocks without `<script>`.

| | |
|---|---|
| Version | 1.0.0 (December 2026) |
| Requires | WordPress 6.3+, GeneratePress 3.x, a user allowed to save SVG in Custom HTML blocks (`unfiltered_html`) |

## Repository

```
css/
  additional.css         the whole design: paste into Customize › Additional CSS
html/
  dot-chart.html         template of the dot chart block (home page)
  map-incoming.html      world map block, as published (built by build-maps.py)
  map-outflow.html       map of Europe block, as published (built by build-maps.py)
tools/
  maps/
    build-maps.py        builds the two map blocks (Internationality); runs on your computer only
    map-countries.txt    countries of the world map
    map-cities.txt       cities of the map of Europe
    sources/             world.svg, europe.svg, countries.txt (map sources)
```

The files in this repository are the master copies. Change them here first, then copy the result
to the site.

## 1. The Additional CSS

**Where it lives.** *Appearance › Customize › Additional CSS*, with GeneratePress active. WordPress
stores it in the database, once per theme, and prints it after the GeneratePress styles, so it wins
over the Customizer settings without `!important`.

**How to change it.**

1. Edit `css/additional.css`.
2. Raise `Version` in its header and add a line to the changelog below.
3. Select all in the Customizer box, paste the new file, *Publish*.
4. Commit.

Never fix things only in the Customizer box: the next paste would erase the fix.

**Format.** The Customizer box is about 31 characters wide, so the file is formatted for 31 columns
(2-space indent, selectors and values on several lines). A few unbreakable class names are longer.
The two contact icons are long `data:` URLs split with `\` at the end of the line: their continuation
lines start at column 0 on purpose (any indent would end up inside the URL).

**Organization.** The index at the top of the file lists the 23 sections. The ones to know:

| Section | What it holds |
|---|---|
| 02. Design tokens | every color, size, spacing, radius, shadow and duration, as `--*` variables. Change a value here and it changes everywhere |
| 03. Color schemes | the tokens components read (`--tx-*`, `--line*`, `--btn*`). Blue and orange cards only redefine them, so their content turns white by itself |
| 08. Layout engine | vertical rhythm: groups, columns and the text side of Media & Text stack their children with `gap: var(--gap)`. A component changes its spacing by setting `--gap`, never with margins on single blocks |
| 19–23. Widgets | carousel, project slider, rotating questions, comparison, dot chart, maps |

**Rules followed in the file.**

- Every class starts with `rg-` and follows BEM: block `rg-card`, element `rg-contacts__email`,
  modifier `rg-card--white` (always together with the base class).
- **Group inner container.** With a classic theme WordPress wraps the content of most Group blocks
  in `<div class="wp-block-group__inner-container">`. The wrapper gets `display: contents`, and every
  rule about the direct children of a group is written for both cases:
  `:is(.rg-x, .rg-x > .wp-block-group__inner-container) > child`. Keep this pattern in new rules.
- Rules that adjust core blocks start with `body` to win without `!important`; each `!important`
  left has a comment saying why.
- Breakpoints: phone ≤ 640px, tablet 641–1024px, desktop ≥ 1025px. Media queries sit next to the
  component they change.
- Animations exist only with `prefers-reduced-motion: no-preference`. Without them the final state
  is shown.

**Font.** The hero uses the Naiv font (section 01, `@font-face`). The file
`naiv_normal-webfont.woff2` cannot go in the Media Library (WordPress refuses font files): it sits in
`wp-content/uploads/fonts/`, put there by the site administrators. If it is missing the hero falls
back to Arial. Check the Naiv license before redistributing it.

## 2. Site-wide settings

Set once in the Customizer; colors and fonts are **not** set there, the CSS handles them.

| Customizer section | Setting |
|---|---|
| Layout › Container | Content Layout: One Container (the width comes from `--site-width`, 1280px) |
| Layout › Primary Navigation | Float Right |
| Layout › Sidebars | Content (no sidebars) for every type |
| Layout › Footer | Footer Widgets: 0 |
| Menus › Locations | Primary Menu: the site menu |

Menu entries pointing to anchors of the home page are *Custom links*: they are never shown as the
current page.

## 3. Building a page

**Page structure.**

- One H1 per page. Normal pages: the page title, shown as an orange pill. Home page: no title (hidden
  by the CSS), the H1 is in the hero.
- Content = a sequence of boxes: `rg-panel` groups (white, rounded), with an `rg-section` at the end if
  needed. The space between them is automatic.
- A panel starts with an **H2**, the section title (orange bar below it). Sub-sections are H2 or H3
  inside the panel; H4 is for roles and subtitles (gray in Media & Text and in `rg-grid-spaced`).
- To link a panel from the menu, give it an *HTML anchor* (Block › Advanced) and use `#anchor` in the
  menu entry.

**Classes** (Block › Advanced › Additional CSS class(es)):

| Class | Block | Effect |
|---|---|---|
| `rg-hero` | Group (H1 + H2) | blue home page header |
| `rg-panel` | Group / Column, first block a Heading H2 | white box; the H2 is the section title |
| `rg-section` | Group | unboxed section at the end of a page |
| `rg-columns` | Columns | wider gap between columns |
| `rg-border-left` | Group | blue rule on the left |
| `rg-divided` | Group | children separated by thin lines |
| `rg-tags` (+ `rg-tags--center`) | Group | badges or labels side by side |
| `rg-cards` (+ `rg-cards--5`) | Group (Grid) | card grid; `--5`: 3 + 2 centered |
| `rg-grid-spaced` | Group (Grid) | wider gap between columns; H4 in gray |
| `rg-card` + `rg-card--white` / `--blue` / `--orange` | Group (Stack) | card |
| `rg-card--small-img` | card | image at 70% on desktop |
| `rg-card__link` | `<a>` in HTML | ↗ arrow in the top right corner |
| `rg-badge` | Paragraph | blue pill |
| `rg-label` + `rg-label--orange` / `--light` | Paragraph | label |
| `rg-caption` | Paragraph | small italic caption |
| `rg-description` | Paragraph in Media & Text | text, below the caption on phones |
| `rg-text-small` / `rg-text-accent` / `rg-number` | Paragraph | small text / blue italic / big number |
| `rg-list` | List | orange squares, animated links |
| `rg-timeline` › `rg-timeline__item` › `rg-timeline__content` | nested Groups | vertical timeline |
| `rg-contacts` › `rg-contacts__email`, `rg-contacts__website` | Group › Paragraphs | contact lines with icons |
| `rg-figure-bw` | Image | black and white, color on hover |
| `rg-img-framed` | Image | thin frame (logos) |
| `rg-media-text--icon` / `rg-media-text--small` | Media & Text | small image (icon) / image at 16% |

**Other choices.**

- Grid columns are set in the editor (Grid block › Columns); the CSS turns them into 2 on tablets and
  1 on phones.
- A button color picked in the editor (Button › Styles › Background) wins over the theme style.
- Media & Text: the image width is set by the CSS (35%); "Media width" in the editor overrides it for
  one block.
- Avoid colors, font sizes and spacing set in the block sidebar: use a class, so the page stays
  consistent with the rest of the site.

**Widgets** (core blocks + CSS):

| Widget | Structure in the editor |
|---|---|
| Carousel (home) | Group `rg-carousel` › Row `rg-carousel__track` › Image blocks |
| Project slider (Highlights) | Group `rg-slider` › Row `rg-slider__track` › Group `rg-slide` per project (› Group `rg-slide__header` with Image `rg-slide__image` and Group `rg-slide__heading`; Paragraph `rg-slide__text`) |
| Rotating questions (Vision) | List with two classes, `rg-rotator rg-rotator--N`, N = number of sentences (2–8) |
| Comparison (Positioning) | Group `rg-compare`: Heading, one Details block per option (summary = label, content = a Paragraph), closing Heading |
| Dot chart (home) | Group `rg-dots`: Custom HTML (section 4) + List (the legend) |
| Maps (Internationality) | Custom HTML (section 4) |

Carousel and slider scroll by hand (swipe, trackpad, arrow keys); Chrome and Edge also show arrows
and dots. More than 8 rotating sentences need a new `@keyframes` in section 20.

## 4. Custom HTML blocks

Two widgets cannot be built with core blocks, so their markup is written as HTML. They contain
**no `<script>`**: only HTML and SVG, styled and animated by the Additional CSS. Saving them needs the
`unfiltered_html` capability; a user without it would see the SVG stripped on save.

**Dot chart** (home, inside the Group `rg-dots`, before the List). Template: `html/dot-chart.html`.
One `<i class="dN"></i>` per person, where N is the position of the category in the legend (1–6;
from the 7th the colors repeat, so use `d1` again). To update it:

1. Change the number in the legend (List block).
2. Open the Custom HTML block and add or remove `<i class="dN"></i>` so the counts match.

Colors: `--dot-1` … `--dot-6` in section 22.

**Maps** (Internationality). Each map is a whole inline SVG, generated by `tools/maps/build-maps.py` from the
map sources and a list. Do not edit the block by hand: regenerate it.

1. Edit `tools/maps/map-countries.txt` (one country per line, in order; the name must match
   `sources/countries.txt`; `= Label` changes the name shown) or `tools/maps/map-cities.txt` (`Name: x, y`, pixel
   coordinates of `sources/europe.svg`, 1000 × 684; an optional `origin = Name: x, y` line).
2. From the folder `tools/maps/`, run (on Windows `py` instead of `python3`; the last argument is the output file, UTF-8):
   ```
   python3 build-maps.py incoming sources/world.svg  map-countries.txt ../../html/map-incoming.html
   python3 build-maps.py outflow  sources/europe.svg map-cities.txt    ../../html/map-outflow.html
   ```
   Fix any *country not found* reported by the script.
3. Open the `.html` file, copy everything, and replace the whole content of the Custom HTML block.
4. Commit the lists and the two `.html` files together, so the repository always holds the blocks
   that are on the site.

City coordinates: open `tools/maps/sources/europe.svg` in a vector editor (e.g. Inkscape) and read the pointer
position.

**Animations.** Dot chart and maps animate once when they come into view: a scroll-driven
animation sets `--rg-seen` from 0 to 1, and container style queries start timed animations. They
play again only if the element goes back below the bottom of the screen.

| Browser | Dots and maps | Carousel / slider arrows and dots | Comparison pills in a row |
|---|---|---|---|
| Chrome, Edge | animated (dots one by one) | yes | yes |
| Safari 26+ | animated (dots together) | scrollbar instead | yes (18.4+) |
| Firefox | final state, no animation | scrollbar instead | yes (143+) |

## 5. Working in the editor

The Additional CSS is not loaded in the block editor. What you see while
editing is GeneratePress's own editor style, sometimes with part of the site's look: **the editor is a
structure view, the published page is the reference.**

- **Check with *Preview*** (or a second tab with the page) after each change. The Customizer preview
  also shows the CSS live while you edit it.
- **Classes are invisible in the editor.** Select a block and look at *Advanced › Additional CSS
  class(es)*; the *List View* (Shift + Alt + O) shows the nesting of groups, which is what the widgets
  depend on.
- **Group, Row, Stack, Grid** are variations of the same block. Most `rg-*` boxes are plain Groups;
  the carousel and slider tracks must be **Rows**; cards are **Stacks** inside a **Grid**. The
  variation is chosen in the block toolbar.
- Spacing in the editor does not match the site: the site's rhythm comes from `--gap`. Do not add
  Spacer blocks or margins to fix what you see in the editor.
- **Custom HTML blocks** show their code; click *Preview* in the block toolbar to see them.
- **Build in the local copy, then copy blocks** to the live site: select the blocks, *Options (⋮) ›
  Copy*, paste in the live editor. Classes and HTML travel with them.
- Reusable parts (a panel used on several pages) can be **synced patterns**: change them once.

## Third-party files

- `tools/maps/sources/world.svg`, `tools/maps/sources/europe.svg` – adapted from [Simplemaps](https://simplemaps.com), MIT
  License, © 2020 Pareto Software, LLC DBA Simplemaps.com (credits printed below each map).
- Contact icons in the CSS – [Material Symbols](https://fonts.google.com/icons) by Google, Apache
  License 2.0.
- Naiv font – check its license before redistributing.

## Changelog

### 1.0.0
- First release: the whole design in the Customizer's Additional CSS (`css/additional.css`),
  formatted for the 31-column Customizer box; no PHP and no JavaScript.
- Widgets built with core blocks: carousel and project slider (horizontal scroll with snap, CSS
  arrows and dots), rotating questions, comparison (Details blocks as pills).
- Dot chart and maps as Custom HTML blocks; maps built by `build-maps.py`.
- Dot chart and map animations started when they come into view.
