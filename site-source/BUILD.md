# erfora.org

Edit both languages in `site-source/pages.py`, the assistant demonstration
in `site-source/assistant.py` and the isometric illustration in
`site-source/district.py`. The AI and inventory examples run locally using
illustrative data. From the repository root run these commands with Python 3.10
or newer.

```sh
python3 site-source/district.py
python3 -B site-source/pages.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory website
```

Open [/en/](http://127.0.0.1:8000/en/) and [/id/](http://127.0.0.1:8000/id/).
CSS, JavaScript, the sitemap and static assets live in `website/`. Publish only
that directory. All styles, scripts, fonts and images load from the same origin.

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
