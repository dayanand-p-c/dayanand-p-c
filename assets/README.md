# Profile Assets & Banner Guide

## Replacing the header photo

1. Save your landscape source image (recommended `1600×533` px, subject on the right, open space on the left) at:
   ```text
   assets/source/header-photo.jpg
   ```
2. If your lanyard/ID card position differs from `x: 1160–1210, y: 400–470`, update `blur_boxes` in [`scripts/banner.json`](../scripts/banner.json). Adjust `mobile_crop` (`x_center_ratio`, `y_center_ratio`, `zoom`) if the mobile portrait framing needs shifting.
3. Regenerate both flattened banners (`assets/banner.jpg` and `assets/banner-mobile.jpg`):
   ```bash
   uv run --python 3.12 --with pillow python scripts/build_banner.py
   ```
4. Visually inspect `assets/banner.jpg` and `assets/banner-mobile.jpg` to confirm:
   - No ID card or badge text is readable inside the blurred region.
   - Text contrast remains clear against the left (desktop) and bottom (mobile) charcoal gradients.
   - Both exported files remain under 400 KB and strip EXIF/camera metadata.

If `assets/source/header-photo.jpg` is absent, `scripts/build_banner.py` automatically generates the dark typographic fallback banners (`1600×533` and `800×600`).

## Editing copy or palette

Update `name`, `caption`, `descriptor`, or `palette` in [`scripts/banner.json`](../scripts/banner.json), then re-run `scripts/build_banner.py`.

## Bundled fonts

- `CormorantGaramond.ttf` — SIL Open Font License 1.1 (`assets/fonts/CormorantGaramond-OFL.txt`)
- `IBMPlexSans.ttf` — SIL Open Font License 1.1 (`assets/fonts/IBMPlexSans-OFL.txt`)
