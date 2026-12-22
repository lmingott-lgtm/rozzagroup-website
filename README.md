# Rozza Group website

Design and templates of the [Rozza Group](https://people.sissa.it/~grozza/) website (SISSA mathLab): Additional CSS and static HTML blocks. Sister repository: [mathlab-website](https://github.com/lmingott-lgtm/mathlab-website).

The site runs on WordPress **without custom code**: no child theme, no custom plugins, no JavaScript of our own. It uses only:

| What | Where it lives in WordPress |
|---|---|
| [GeneratePress](https://wordpress.org/themes/generatepress/) (free theme) | *Appearance › Themes* |
| Additional CSS | *Appearance › Customize › Additional CSS* |
| Native blocks | Page editor |
| Static HTML blocks (dot chart, maps) | Page editor, *Custom HTML* block |

Built and tested with WordPress 7.2 and GeneratePress 3.3.0.

Needs WordPress 7.0 or later (for *Appearance › Fonts*) and a user allowed to save SVG in *Custom HTML* blocks (`unfiltered_html` capability).

> **No pages here, only design and templates.** The texts live on the site; only the dot chart and the two maps are kept here as published. The files here are the master copies: change them here first, then copy the result to the site. Nothing is synced automatically.

## Contents

```
css/
  additional.css         all the CSS of the site, in one file
html/
  dot-chart.html         dot chart (home page)
  map-incoming.html      world map, as published (built by build-maps.py)
  map-outflow.html       map of Europe, as published (built by build-maps.py)
tools/
  maps/
    build-maps.py        builds the two maps; runs on your computer only
    map-countries.txt    countries of the world map
    map-cities.txt       cities of the map of Europe
    sources/             world.svg, europe.svg, countries.txt (map sources)
```

## How to use the files

**CSS.** Paste the whole file into *Additional CSS*, replacing what is there.

**HTML.** Paste the files in `html/` into a *Custom HTML* block, replacing its whole content. They contain **no `<script>`**: only HTML and SVG, styled and animated by the Additional CSS. A user without the `unfiltered_html` capability would see the SVG stripped on save.

**Maps.** Do not edit them by hand: change the lists in `tools/maps/` and build them again (see *Update a map*).

On GitHub, use the *Copy raw file* button to copy a file.

## The Additional CSS

**Where it lives.** *Appearance › Customize › Additional CSS*, with GeneratePress active. WordPress stores it in the database, once per theme, and prints it after the GeneratePress styles, so it wins over the Customizer settings, mostly without `!important`. WordPress loads it in the block editor too.

**How to change it.**

1. Edit `css/additional.css`.
2. Raise `Version` in its header and add a line to the changelog below.
3. Select all in the Customizer box, paste the new file, *Publish*.
4. Commit.

Never fix things only in the Customizer box: the next paste would erase the fix.

**Format.** 2-space indent, one declaration per line, properties in alphabetical order with the local variables first. The Customizer box is only about 31 characters wide, so the copy on the site can be wrapped at that width to read it more easily: the rules are the same, and pasting this file as it is gives the same result. The icons are long `data:` URLs split with `\` at the end of the line: their continuation lines start at column 0 on purpose (any indent would end up inside the URL).

**Organization.** The index at the top of the file lists the 24 sections. Sections 01–18 are the same on both sister sites; the following ones are specific to this site. The ones to know:

| Section | What it holds |
|---|---|
| 02. Design tokens | every color, size, spacing, radius, shadow and duration, as `--*` variables. Change a value here and it changes everywhere |
| 03. Color schemes | the tokens components read (`--tx-*`, `--line*`, `--btn*`). Blue and orange cards only redefine them, so their content changes color by itself |
| 08. Layout engine | vertical rhythm: groups, columns and the text side of Media & Text stack their children with `gap: var(--gap)`. A component changes its spacing by setting `--gap`, never with margins on single blocks |
| 19–23. Widgets | carousel and project slider, rotating questions, comparison, dot chart, maps |
| 24. Block editor | only what the editor needs to look like the site |

**Rules followed in the file.**

- Every class starts with `rg-` and follows BEM: block `rg-card`, element `rg-contacts__email`, modifier `rg-card--white` (always together with the base class).
- **Group inner container.** With a classic theme WordPress wraps the content of most Group blocks in a `<div>` whose class contains `inner-container`. The wrapper gets `display: contents`, and every rule about the direct children of a group is written for both cases, with and without `[class*="inner-container"]`. Keep this pattern in new rules.
- **Block editor.** In the editor `.is-root-container` takes the place of `.entry-content`: rules about the content box name both.
- Rules that adjust core blocks start with `body` to win without `!important`; each `!important` left has a comment saying why.
- Breakpoints: phone ≤ 640px, tablet 641–1024px, desktop ≥ 1025px. Media queries sit next to the component they change.
- Animations exist only with `prefers-reduced-motion: no-preference`. Without them the final state is shown.

**Font.** The home page uses the Naiv font (`--font-naiv`, section 02). Upload the file in *Appearance › Fonts*: WordPress then loads it by itself, on the site and in the editor. The name shown there must be exactly `Naiv`. If it is missing, the titles fall back to Arial.

## Site-wide settings

| Where | Setting |
|---|---|
| *Appearance › Fonts* | Naiv, uploaded |
| *Customize › Layout › Container* | Content Layout: One Container (the width comes from `--site-width`, 1280px) |
| *Customize › Layout › Primary Navigation* | Float Right |
| *Customize › Layout › Sidebars* | Content (no sidebars) for every type |
| *Customize › Layout › Footer* | Footer Widgets: 0 |
| *Customize › Menus › Locations* | Primary Menu: the site menu |

Colors and font sizes are **not** set in the Customizer: the CSS handles them.

Menu entries pointing to anchors of the home page are *Custom links*: they are never shown as the current page.

## Building a page

**Page structure.**

- One H1 per page: the page title, shown as an orange pill. Home page: no title (hidden by the CSS), the H1 is in the hero.
- Content = a sequence of boxes: `rg-panel` groups (white, rounded), with an `rg-section` at the end if needed. The space between them is automatic.
- A panel starts with an **H2**, the section title (orange bar below it). Sub-sections are H2 or H3 inside the panel; H4 is for roles and subtitles (gray in Media & Text and in `rg-grid-spaced`).
- To link a panel from the menu, give it an *HTML anchor* (*Block › Advanced*) and use `#anchor` in the menu entry.

**Classes** (*Block › Advanced › Additional CSS class(es)*):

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

**Widgets** (core blocks + CSS):

| Widget | Structure in the editor |
|---|---|
| Carousel (home) | Group `rg-carousel` › Row `rg-carousel__track` › Image blocks |
| Project slider (Highlights) | Group `rg-slider` › Row `rg-slider__track` › Group `rg-slide` per project (› Group `rg-slide__header` with Image `rg-slide__image` and Group `rg-slide__heading`; Paragraph `rg-slide__text`) |
| Rotating questions (Vision) | List with two classes, `rg-rotator rg-rotator--N`, N = number of sentences (2–8) |
| Comparison (Positioning) | Group `rg-compare`: Heading, one Details block per option (summary = label, content = a Paragraph), closing Heading |
| Dot chart (home) | Group `rg-dots`: Custom HTML `dot-chart.html` + List (the legend) |
| Maps (Internationality) | Custom HTML `map-incoming.html` and `map-outflow.html` |

Carousel and slider scroll by hand (swipe, trackpad, arrow keys); Chrome and Edge also show arrows and dots. More than 8 rotating sentences need a new `@keyframes` in section 20.

**Animations.** Dot chart and maps animate once when they come into view, and play again only if the element goes back below the bottom of the screen.

| Browser | Dots and maps | Carousel / slider arrows and dots | Comparison pills in a row |
|---|---|---|---|
| Chrome, Edge | animated (dots one by one) | yes | yes |
| Safari 26+ | animated (dots together) | scrollbar instead | yes (18.4+) |
| Firefox | final state, no animation | scrollbar instead | yes (143+) |

**Other choices.**

- Grid columns are set in the editor (*Grid block › Columns*); the CSS turns them into 2 on tablets and 1 on phones.
- A button color picked in the editor (*Button › Styles › Background*) wins over the theme style.
- Media & Text: the image width is set by the CSS (35%); *Media width* in the editor overrides it for one block.
- Avoid colors, font sizes and spacing set in the block sidebar: use a class, so the page stays consistent with the rest of the site.

## Everyday updates

| Part | How it works | To update it |
|---|---|---|
| Dot chart (home) | One dot per person, plus a legend | See below |
| Maps (Internationality) | Built from two lists | See below |
| Project slider (Highlights) | One `rg-slide` group per project | Duplicate a slide, then change logo and texts |
| Carousel (home) | Image blocks in a Row | Add or remove Image blocks in `rg-carousel__track` |
| Rotating questions (Vision) | List block | Edit the list; if the number of sentences changes, change N in `rg-rotator--N` |

### Update the dot chart

One `<i class="dN"></i>` per person, where N is the position of the category in the legend (1–6; from the 7th the colors repeat, so use `d1` again).

1. Change `html/dot-chart.html`: add or remove `<i class="dN"></i>`, and update the numbers in the comments.
2. Copy the file into the *Custom HTML* block of the home page.
3. Change the numbers in the legend (List block), so the counts match.
4. Commit.

Colors: `--dot-1` … `--dot-6` in section 22.

### Update a map

1. In `tools/maps/`, edit `map-countries.txt` (one country per line, in order; the name must match `sources/countries.txt`; `= Label` changes the name shown) or `map-cities.txt` (`Name: x, y`, pixel coordinates of `sources/europe.svg`, 1000 × 684; the `origin` line is the starting point of the lines).
2. From the folder `tools/maps/`, run (on Windows `py` instead of `python3`; the last argument is the output file):
   ```
   python3 build-maps.py incoming sources/world.svg  map-countries.txt ../../html/map-incoming.html
   python3 build-maps.py outflow  sources/europe.svg map-cities.txt    ../../html/map-outflow.html
   ```
   Fix any *country not found* reported by the script.
3. Open the `.html` file, copy everything, and replace the whole content of the *Custom HTML* block.
4. Commit the lists and the two `.html` files together, so the repository always holds the maps that are on the site.

City coordinates: open `sources/europe.svg` in a vector editor (e.g. Inkscape) and read the pointer position.

## Rebuild the site from scratch

1. Install GeneratePress.
2. Upload the Naiv font in *Appearance › Fonts*. It is not in this repository: check its license before adding it.
3. Paste `css/additional.css`.
4. Set the options listed in *Site-wide settings*.
5. Import the pages from the latest export, or build them again with the classes and widgets of *Building a page*.
6. Add the *Custom HTML* blocks from `html/`: the dot chart inside the Group `rg-dots`, before the List; the two maps in the Internationality page.
7. Create the menu and assign it to *Primary Menu*.
8. Add the images from the Media Library backup: they are not in this repository.

## Working in the editor

The Additional CSS is loaded in the block editor too, so a page looks there almost as on the site. **The published page is still the reference**: check with *Preview* after each change.

Different on purpose while editing:

- the title of the home page is faded, because the site does not show it;
- the rotating questions are still, one below the other;
- dot chart and maps are shown without animation, and cards do not move under the pointer.

Not shown in the editor: header and footer.

Tips:

- **Classes are not shown on the page.** Select a block and look at *Advanced › Additional CSS class(es)*; the *List View* (Shift + Alt + O) shows the nesting of groups.
- **Group, Row, Stack, Grid** are variations of the same block, chosen in the block toolbar.
- The space between blocks comes from the CSS: do not add Spacer blocks or margins.
- Most `rg-*` boxes are plain Groups; the carousel and slider tracks must be **Rows**; cards are **Stacks** inside a **Grid**.
- **Build in the local copy, then copy blocks** to the live site: select the blocks, *Options (⋮) › Copy*, paste in the live editor. Classes and HTML travel with them.
- Reusable parts (a panel used on several pages) can be **synced patterns**: change them once.

## Third-party files

- `tools/maps/sources/world.svg`, `tools/maps/sources/europe.svg`: adapted from [Simplemaps](https://simplemaps.com), MIT License, © 2020 Pareto Software, LLC DBA Simplemaps.com (credits printed below each map).
- Contact icons in the CSS: [Material Symbols](https://fonts.google.com/icons) by Google, Apache License 2.0.
- Naiv font: not included; check its license before redistributing it.

## Backup

This repository is **not** a full backup: the content, images, menus and settings are only on the site. Export them with *Tools › Export* and the Media Library, and keep those files **out of this repository** (`backup/` is ignored by Git), because they can contain names, emails and drafts.

## Changelog

### 1.0.0 (December 2026)

- First release: the whole design in the Additional CSS, with no child theme, no custom plugins and no JavaScript.
- Widgets built with core blocks: carousel and project slider (horizontal scroll with snap, CSS arrows and dots), rotating questions, comparison (Details blocks as pills).
- Dot chart and maps as *Custom HTML* blocks, animated when they come into view; maps built by `build-maps.py`.
- The block editor shows the pages as on the site.
