"""Generate desktop and mobile GitHub profile header banners from banner.json."""

from __future__ import annotations

import argparse
import io
import json
import math
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    """Convert a #RRGGBB hex string into an RGB tuple."""
    stripped = value.lstrip("#")
    return (int(stripped[0:2], 16), int(stripped[2:4], 16), int(stripped[4:6], 16))


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    """Smooth Hermite interpolation between 0 and 1."""
    if edge1 == edge0:
        return 0.0
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def load_font(spec: dict[str, Any], size: int, root: Path) -> ImageFont.FreeTypeFont:
    """Load a TrueType/variable font and apply configured variation axes."""
    font_path = root / spec["path"]
    font = ImageFont.truetype(str(font_path), size=size)
    axes = spec.get("axes")
    if axes:
        try:
            font.set_variation_by_axes(axes)
        except OSError:
            pass
    return font


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: float = 0.0,
) -> None:
    """Render single-line text with extra inter-character tracking."""
    x, y = xy
    for idx, ch in enumerate(text):
        draw.text((x, y), ch, font=font, fill=fill)
        advance = draw.textlength(ch, font=font)
        x += advance + (tracking if idx < len(text) - 1 else 0.0)


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Wrap text onto multiple lines within max_width pixels."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def apply_privacy_blur(
    image: Image.Image,
    boxes: list[list[int]],
    radius: int,
    scale_x: float = 1.0,
    scale_y: float = 1.0,
) -> Image.Image:
    """Apply irreversible heavy blur + downsampled pixelation to configured boxes."""
    result = image.copy()
    w, h = result.size
    for box in boxes:
        x1 = max(0, int(round(box[0] * scale_x)))
        y1 = max(0, int(round(box[1] * scale_y)))
        x2 = min(w, int(round(box[2] * scale_x)))
        y2 = min(h, int(round(box[3] * scale_y)))
        if x2 <= x1 or y2 <= y1:
            continue

        pad = max(6, radius // 2)
        px1, py1 = max(0, x1 - pad), max(0, y1 - pad)
        px2, py2 = min(w, x2 + pad), min(h, y2 + pad)

        region = result.crop((px1, py1, px2, py2))
        rw, rh = region.size
        tiny = region.resize((max(2, rw // 10), max(2, rh // 10)), Image.Resampling.BILINEAR)
        pixelated = tiny.resize((rw, rh), Image.Resampling.BILINEAR)
        blurred = pixelated.filter(ImageFilter.GaussianBlur(radius=radius))

        mask = Image.new("L", (rw, rh), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.rounded_rectangle(
            [x1 - px1, y1 - py1, x2 - px1, y2 - py1],
            radius=6,
            fill=255,
        )
        mask = mask.filter(ImageFilter.GaussianBlur(radius=4))
        result.paste(blurred, (px1, py1), mask)
    return result


def grade_photo(image: Image.Image) -> Image.Image:
    """Darken and gently desaturate the source photo while keeping skin tones natural."""
    graded = ImageEnhance.Color(image).enhance(0.74)
    graded = ImageEnhance.Brightness(graded).enhance(0.80)
    graded = ImageEnhance.Contrast(graded).enhance(1.06)
    return graded


def make_horizontal_gradient(
    size: tuple[int, int],
    color: tuple[int, int, int],
    solid_until: float = 0.36,
    fade_until: float = 0.65,
) -> Image.Image:
    """Create a horizontal charcoal gradient overlay from left edge."""
    w, h = size
    alpha_row = []
    for x in range(w):
        ratio = x / max(1, w - 1)
        alpha = int(round(255 * (1.0 - smoothstep(solid_until, fade_until, ratio))))
        alpha_row.append(alpha)
    strip = Image.new("L", (w, 1))
    strip.putdata(alpha_row)
    alpha_mask = strip.resize((w, h), Image.Resampling.NEAREST)
    overlay = Image.new("RGBA", (w, h), (*color, 255))
    overlay.putalpha(alpha_mask)
    return overlay


def make_vertical_gradient(
    size: tuple[int, int],
    color: tuple[int, int, int],
    fade_start: float = 0.36,
    solid_from: float = 0.68,
) -> Image.Image:
    """Create a vertical charcoal gradient overlay rising from the bottom edge."""
    w, h = size
    alpha_col = []
    for y in range(h):
        ratio = y / max(1, h - 1)
        alpha = int(round(255 * smoothstep(fade_start, solid_from, ratio)))
        alpha_col.append(alpha)
    strip = Image.new("L", (1, h))
    strip.putdata(alpha_col)
    alpha_mask = strip.resize((w, h), Image.Resampling.NEAREST)
    overlay = Image.new("RGBA", (w, h), (*color, 255))
    overlay.putalpha(alpha_mask)
    return overlay


def add_edge_glow(
    canvas: Image.Image,
    blue: tuple[int, int, int],
    orange: tuple[int, int, int],
) -> Image.Image:
    """Add a restrained blue-to-orange atmospheric edge glow (banner only)."""
    w, h = canvas.size
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    draw.ellipse(
        [-int(w * 0.16), -int(h * 0.45), int(w * 0.38), int(h * 0.65)],
        fill=(*blue, 34),
    )
    draw.ellipse(
        [-int(w * 0.12), int(h * 0.38), int(w * 0.42), int(h * 1.35)],
        fill=(*orange, 26),
    )
    glow = glow.filter(ImageFilter.GaussianBlur(radius=max(36, int(min(w, h) * 0.18))))
    return Image.alpha_composite(canvas, glow)


def render_typographic_background(
    size: tuple[int, int],
    palette: dict[str, str],
    mobile: bool = False,
) -> Image.Image:
    """Render the geometric fallback canvas when no source photo is present."""
    w, h = size
    charcoal = hex_to_rgb(palette["charcoal"])
    panel = hex_to_rgb(palette["panel"])
    hairline = hex_to_rgb(palette["hairline"])
    blue = hex_to_rgb(palette["muted_blue"])
    orange = hex_to_rgb(palette["muted_orange"])
    ivory = hex_to_rgb(palette["ivory"])

    base = Image.new("RGBA", (w, h), (*charcoal, 255))
    draw = ImageDraw.Draw(base)

    # Subtle panel step on the right or top
    if mobile:
        draw.rectangle([0, 0, w, int(h * 0.56)], fill=(*panel, 255))
        draw.line([(0, int(h * 0.56)), (w, int(h * 0.56))], fill=(*hairline, 255), width=1)
        nodes = [
            (w * 0.18, h * 0.24),
            (w * 0.36, h * 0.16),
            (w * 0.52, h * 0.28),
            (w * 0.68, h * 0.18),
            (w * 0.84, h * 0.26),
            (w * 0.42, h * 0.38),
            (w * 0.72, h * 0.36),
        ]
    else:
        draw.rectangle([int(w * 0.54), 0, w, h], fill=(*panel, 255))
        draw.line([(int(w * 0.54), 0), (int(w * 0.54), h)], fill=(*hairline, 255), width=1)
        nodes = [
            (w * 0.63, h * 0.30),
            (w * 0.73, h * 0.22),
            (w * 0.82, h * 0.36),
            (w * 0.91, h * 0.26),
            (w * 0.68, h * 0.62),
            (w * 0.79, h * 0.70),
            (w * 0.90, h * 0.56),
        ]

    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6), (2, 5), (1, 4), (3, 6)]
    for i, j in edges:
        draw.line([nodes[i], nodes[j]], fill=(*hairline, 220), width=1)
    # Highlight one primary path subtly in muted blue -> orange
    draw.line([nodes[0], nodes[1]], fill=(*blue, 145), width=2)
    draw.line([nodes[1], nodes[2]], fill=(*blue, 120), width=2)
    draw.line([nodes[2], nodes[6]], fill=(*orange, 130), width=2)

    for idx, (nx, ny) in enumerate(nodes):
        r = 5 if idx in (0, 2, 6) else 3
        color = blue if idx in (0, 1) else (orange if idx in (3, 6) else ivory)
        alpha = 200 if idx in (0, 2, 6) else 120
        draw.ellipse([nx - r, ny - r, nx + r, ny + r], fill=(*color, alpha))

    return base


def crop_mobile_photo(
    photo: Image.Image,
    target_size: tuple[int, int],
    crop_cfg: dict[str, float],
) -> Image.Image:
    """Crop the subject side of the wide source photo into a 4:3 mobile frame without upscaling."""
    src_w, src_h = photo.size
    tgt_w, tgt_h = target_size
    target_aspect = tgt_w / tgt_h

    crop_h = min(src_h, int(round(src_h / max(1.0, crop_cfg.get("zoom", 1.0)))))
    crop_w = int(round(crop_h * target_aspect))
    if crop_w > src_w:
        crop_w = src_w
        crop_h = int(round(crop_w / target_aspect))

    cx = int(round(src_w * crop_cfg.get("x_center_ratio", 0.72)))
    cy = int(round(src_h * crop_cfg.get("y_center_ratio", 0.44)))

    left = max(0, min(src_w - crop_w, cx - crop_w // 2))
    top = max(0, min(src_h - crop_h, cy - crop_h // 2))
    cropped = photo.crop((left, top, left + crop_w, top + crop_h))
    if cropped.size[0] >= tgt_w and cropped.size[1] >= tgt_h:
        return cropped.resize(target_size, Image.Resampling.LANCZOS)
    return ImageOps.fit(cropped, target_size, method=Image.Resampling.LANCZOS)


def prepare_desktop_photo(photo: Image.Image, target_size: tuple[int, int]) -> Image.Image:
    """Fit desktop photo to target_size without upscaling if already matching."""
    if photo.size == target_size:
        return photo.copy()
    return ImageOps.fit(photo, target_size, method=Image.Resampling.LANCZOS)


def draw_desktop_typography(canvas: Image.Image, cfg: dict[str, Any], root: Path) -> Image.Image:
    """Composite desktop banner typography onto canvas."""
    draw = ImageDraw.Draw(canvas)
    palette = cfg["palette"]
    ivory = hex_to_rgb(palette["ivory"])
    orange = hex_to_rgb(palette["muted_orange"])

    name_font = load_font(cfg["fonts"]["display_serif"], 88, root)
    caption_font = load_font(cfg["fonts"]["caption_serif"], 42, root)
    desc_font = load_font(cfg["fonts"]["label_sans"], 22, root)

    x = 84
    y_name = 138
    draw.text((x, y_name), cfg["name"], font=name_font, fill=(*ivory, 255))

    y_caption = 248
    lines = wrap_text(draw, cfg["caption"], caption_font, max_width=760)
    for line in lines:
        draw.text((x + 2, y_caption), line, font=caption_font, fill=(*ivory, 232))
        y_caption += 48

    y_rule = y_caption + 16
    draw.rectangle([x + 2, y_rule, x + 64, y_rule + 2], fill=(*orange, 255))

    y_desc = y_rule + 20
    draw_tracked_text(
        draw,
        (x + 2, y_desc),
        cfg["descriptor"].upper(),
        font=desc_font,
        fill=(*ivory, 205),
        tracking=3.0,
    )
    return canvas


def draw_mobile_typography(canvas: Image.Image, cfg: dict[str, Any], root: Path) -> Image.Image:
    """Composite mobile banner typography onto bottom gradient."""
    w, h = canvas.size
    draw = ImageDraw.Draw(canvas)
    palette = cfg["palette"]
    ivory = hex_to_rgb(palette["ivory"])
    orange = hex_to_rgb(palette["muted_orange"])

    name_font = load_font(cfg["fonts"]["display_serif"], 58, root)
    caption_font = load_font(cfg["fonts"]["caption_serif"], 28, root)
    desc_font = load_font(cfg["fonts"]["label_sans"], 15, root)

    x = 46
    caption_lines = wrap_text(draw, cfg["caption"], caption_font, max_width=w - 92)
    block_height = 68 + len(caption_lines) * 34 + 20 + 24
    y_name = h - block_height - 42

    draw.text((x, y_name), cfg["name"], font=name_font, fill=(*ivory, 255))

    y_caption = y_name + 70
    for line in caption_lines:
        draw.text((x + 2, y_caption), line, font=caption_font, fill=(*ivory, 232))
        y_caption += 34

    y_rule = y_caption + 12
    draw.rectangle([x + 2, y_rule, x + 48, y_rule + 2], fill=(*orange, 255))

    y_desc = y_rule + 16
    draw_tracked_text(
        draw,
        (x + 2, y_desc),
        cfg["descriptor"].upper(),
        font=desc_font,
        fill=(*ivory, 205),
        tracking=2.2,
    )
    return canvas


def save_bounded_jpeg(image: Image.Image, out_path: Path, max_bytes: int) -> tuple[int, int]:
    """Flatten image to RGB without metadata and save under max_bytes."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rgb = image.convert("RGB")
    for quality in (92, 88, 84, 80, 75, 70, 65):
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=quality, optimize=True, progressive=True)
        data = buf.getvalue()
        if len(data) <= max_bytes or quality == 65:
            out_path.write_bytes(data)
            return len(data), quality
    raise RuntimeError(f"Failed to export {out_path}")


def build_banners(config_path: Path) -> None:
    """Build both desktop and mobile banners from config_path."""
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    root = config_path.resolve().parent.parent
    palette = cfg["palette"]
    charcoal = hex_to_rgb(palette["charcoal"])
    blue = hex_to_rgb(palette["muted_blue"])
    orange = hex_to_rgb(palette["muted_orange"])

    desktop_size = tuple(cfg["desktop_size"])
    mobile_size = tuple(cfg["mobile_size"])
    max_bytes = int(cfg["max_file_bytes"])

    photo_path = root / cfg["photo_path"]
    if photo_path.exists():
        raw = Image.open(photo_path)
        raw = ImageOps.exif_transpose(raw).convert("RGBA")
        # Strip metadata by copying pixel buffer into fresh image
        clean = Image.new("RGBA", raw.size)
        clean.putdata(list(raw.getdata()))

        # Blur sensitive regions scaled from desktop_size coordinates
        blurred_src = apply_privacy_blur(
            clean,
            boxes=cfg.get("blur_boxes", []),
            radius=int(cfg.get("blur_radius", 20)),
            scale_x=clean.size[0] / desktop_size[0],
            scale_y=clean.size[1] / desktop_size[1],
        )
        graded_src = grade_photo(blurred_src)

        desktop_bg = prepare_desktop_photo(graded_src, desktop_size)
        desktop_grad = make_horizontal_gradient(desktop_size, charcoal, solid_until=0.35, fade_until=0.63)
        desktop_canvas = Image.alpha_composite(desktop_bg, desktop_grad)

        mobile_bg = crop_mobile_photo(graded_src, mobile_size, cfg.get("mobile_crop", {}))
        mobile_grad = make_vertical_gradient(mobile_size, charcoal, fade_start=0.34, solid_from=0.66)
        mobile_canvas = Image.alpha_composite(mobile_bg, mobile_grad)
        mode = "photo"
    else:
        desktop_canvas = render_typographic_background(desktop_size, palette, mobile=False)
        mobile_canvas = render_typographic_background(mobile_size, palette, mobile=True)
        mode = "typographic-fallback"

    desktop_canvas = add_edge_glow(desktop_canvas, blue, orange)
    desktop_canvas = draw_desktop_typography(desktop_canvas, cfg, root)

    mobile_canvas = add_edge_glow(mobile_canvas, blue, orange)
    mobile_canvas = draw_mobile_typography(mobile_canvas, cfg, root)

    d_bytes, d_q = save_bounded_jpeg(desktop_canvas, root / cfg["desktop_output"], max_bytes)
    m_bytes, m_q = save_bounded_jpeg(mobile_canvas, root / cfg["mobile_output"], max_bytes)

    print(f"Banner mode: {mode}")
    print(f"Desktop: {cfg['desktop_output']} ({desktop_size[0]}x{desktop_size[1]}, {d_bytes} bytes, q={d_q})")
    print(f"Mobile:  {cfg['mobile_output']} ({mobile_size[0]}x{mobile_size[1]}, {m_bytes} bytes, q={m_q})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build profile header banners.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).with_name("banner.json"),
        help="Path to banner.json configuration file.",
    )
    args = parser.parse_args()
    build_banners(args.config)


if __name__ == "__main__":
    main()
