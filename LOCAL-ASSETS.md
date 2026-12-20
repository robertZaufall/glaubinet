# Local presentation assets

The hub loads its stylesheet, script, icon and fonts from `site-assets/`.
Keep the source manifest in the repository and distribute both OFL licences
with the WOFF2 files. Ordinary outbound links remain normal links.

Run `python3 check_assets.py` to validate the checkout. For a Pages preview,
run `python3 check_assets.py --stage /path/to/new-directory`. This creates
and validates the same set of files that the Pages workflow uploads.
The destination must be new so it cannot contain files from a previous build.
Keep fonts, scripts and images local. Avoid external fallbacks and preconnects.
