# tonaluz privacy policy

The public page for the privacy policy of tonaluz, the iPhone app: English at `/`, Spanish (Mexico) at `/es/`.

The policy itself lives in the app, in `Tonaluz/Resources/Legal/`, as two Markdown files. `make.py` copies both here and writes the two HTML pages, so the page and the app always say the same thing:

    python3 make.py ../tonaluz

Plain HTML: no scripts, no analytics, no cookies, nothing loaded from elsewhere.
