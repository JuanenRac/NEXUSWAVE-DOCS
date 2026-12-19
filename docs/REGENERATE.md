# Regenerating the documents

From this folder, with the other NEXUSWAVE repositories next to it:

```bash
python tools/sync_common.py
python tools/make_brand.py
python tools/make_figures.py
python tools/make_readmes.py
python tools/make_catalog.py
```

Texts live in `tools/readme_src/`; the logo is `brand/NEXUSWAVE_LOGO.svg`.
