# erfora.org

Edit both languages in `site-source/pages.py`, the assistant demonstration
in `site-source/assistant.py`, the ERX sales pilot in `site-source/erx.py` and the isometric illustration in
`site-source/district.py`. The ERX, AI and inventory examples run locally using
illustrative data. From the repository root run these commands with Python 3.10
or newer.

```sh
python3 -B site-source/district.py
python3 -B site-source/pages.py
python3 -B site-source/check.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory website
```

Open [/en/](http://127.0.0.1:8000/en/) and [/id/](http://127.0.0.1:8000/id/).
CSS, JavaScript and static assets live in `website/`. Publish only
that directory. All styles, scripts, fonts and images load from the same origin.
Regenerate the pages after editing CSS or JavaScript. Their URLs carry the first
12 hexadecimal characters of the file’s SHA-256 digest. The server can cache
these versioned URLs for a year and revalidate HTML when the visitor returns.
Keep the language redirect and language preference responses uncached.

The public server handles the language redirect at `/`. The language switch
uses `/id/?lang=id` and `/en/?lang=en` to persist an explicit language preference.
A plain static server can preview both pages but does not store the preference
or select a language by country.

## Credits

- The [logos](https://github.com/IndoERP/ERPForAll/tree/main/.github/assets)
  and [demo screenshots](https://github.com/IndoERP/ERPForAll/tree/main/docs/showcase/current)
  are public ERPForAll assets. Use only public demo captures for updates.
  The favicon uses the symbol from the light logo.
- [Plus Jakarta Sans](https://www.npmjs.com/package/@fontsource-variable/plus-jakarta-sans/v/5.3.1)
  is the Latin variable font from Fontsource, distributed under the
  [SIL Open Font License](../website/assets/jakarta-LICENSE.txt).
- Country selection on the server uses [DB-IP IP to Country Lite](https://db-ip.com/db/download/ip-to-country-lite)
  under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Both page footers credit [DB-IP](https://db-ip.com/). No geolocation
  database or requests to a geolocation API are part of the static pages.
- The [GitHub mark](https://github.com/primer/octicons/blob/main/icons/mark-github-24.svg)
  comes from Primer Octicons, distributed under the [MIT License](../website/assets/octicons-LICENSE.txt).

## Guides and search

The generator renders the home pages, application directories, guides, licence
texts, language-specific llms.txt files and sitemap. Edit the business examples
in `guides.py` and `operations.py` and the technical guides in
`platform_guides.py`. Each guide uses an image and caption in `gallery.py`
and a specific observation in `observations.py` or `technical_notes.py`.
Use the same slug for both languages. The language switch preserves the path.

## Product tour and screenshots

Use only demonstration data for public captures. The workspace pairs under
`website/assets/tour/` show the same records at the same size in the client's
light and dark themes. The browser captures use ERPForAll 1.2.1 with an isolated
demo database. The Assistant uses the browser workspace fixture with seven
confirmed orders and three drafts at both 390 and 1280 pixels. The public
support portal and standalone installer have their own fixed appearance.

Set the guide image in `gallery.py` to `tour/<name>-light.png` and supply
`tour/<name>-dark.png` beside it. Check the values, statuses and observation
in both languages. Keep credentials, staff data and live records out of assets.

After updating original captures, run `python3 -B site-source/previews.py`
with `cwebp` from libwebp on the PATH, then regenerate and check the pages.
The browser selects one WebP preview for the current theme and screen size.
The enlarged viewer, direct links and social cards retain the original files.
Check the network panel with a cold cache in both themes. Confirm that opening
a guide requests one preview and opening the viewer loads the original.

In a clean browser, open the product tour and check the device preference.
Switch themes, change screens, enlarge a screenshot, switch again and dismiss
with Escape. Open the guide and check that the preference survives navigation.
Repeat on a narrow viewport and with local storage blocked. Disable JavaScript
and confirm that the original image links and installation commands still work.

## ERX simulation

Keep the shipped features, the optional sales pilot in development and possible
future uses separate. The example in `website/erx.js` uses fictional records
rendered by `erx.py` and never calls the ERP. In both languages, preview three
tasks, let the first quote become an order, then confirm the remaining two.
Repeat the confirmation and check that the same two tasks are shown. Reset and
uncheck the change simulation to verify the three-task path. Without JavaScript,
the scenario, records, product status and references remain visible.
