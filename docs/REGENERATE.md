# Regenerating the documents

From this folder, with the other NEXUSWAVE repositories next to it:

```bash
python tools/sync_common.py
python tools/make_brand.py
python tools/make_figures.py
python tools/make_readmes.py
python tools/make_catalog.py
```

`python tools/make_figures.py --check` writes nothing and fails when a figure is out of date; `--repo NAME` limits either run to one repository.

`python tools/sync_firmware_base.py --check` (or `--apply`) keeps the locked copies of the firmware base in step with NEXUSWAVE-FIRMWARE.

Texts live in `tools/readme_src/`; the logo is `brand/NEXUSWAVE_LOGO.svg`.
