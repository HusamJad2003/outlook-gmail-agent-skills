#!/usr/bin/env python3
"""Brand Signature DNA Builder (Outlook Classic / New + Gmail, LTR & Arabic RTL).

Extracts dominant brand accent colors from a client logo image (optional Pillow)
OR accepts --primary-hex in pure stdlib mode, computes WCAG 2.2 AA contrast-safe
light and dark-mode ink variants (>= 4.5:1), and emits a borderless HTML table
signature with 48px icon slots and zero hardcoded personal data.

Usage examples:
    python templates/brand_signature_builder.py --logo client_logo.png --out sig.html
    python templates/brand_signature_builder.py --logo client_logo.png --rtl --out sig_ar.html
    python templates/brand_signature_builder.py --primary-hex "#0E5A4C" --out sig.html
"""

from __future__ import annotations

import argparse
import collections
import colorsys
import html
import json
import math
import pathlib
import re
import sys
from typing import Any

HEX_RE = re.compile(r"^#?([0-9A-Fa-f]{6})$")
WHITE = (255, 255, 255)
DARK_CANVAS = (15, 23, 42)  # #0F172A
BODY_LIGHT = (15, 23, 42)   # #0F172A
MUTED_LIGHT = (71, 85, 105) # #475569
DETAIL_LIGHT = (51, 65, 85) # #334155
BODY_DARK = (241, 245, 249) # #F1F5F9
MUTED_DARK = (203, 213, 225)# #CBD5E1


def normalize_hex(value: str) -> str:
    match = HEX_RE.match(value.strip())
    if not match:
        raise ValueError(f"Invalid 6-digit hex color: {value!r}")
    return f"#{match.group(1).upper()}"


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = normalize_hex(hex_color).lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(val: int) -> float:
        s = val / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> float:
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    bright, dark = (l1, l2) if l1 >= l2 else (l2, l1)
    return round((bright + 0.05) / (dark + 0.05), 2)


def ensure_min_contrast(
    fg_rgb: tuple[int, int, int],
    bg_rgb: tuple[int, int, int],
    min_ratio: float = 4.5,
) -> tuple[int, int, int]:
    """Shift lightness toward black (on light bg) or white (on dark bg) until WCAG target holds."""
    if contrast_ratio(fg_rgb, bg_rgb) >= min_ratio:
        return fg_rgb

    h, l, s = colorsys.rgb_to_hls(*(c / 255.0 for c in fg_rgb))
    darken = relative_luminance(bg_rgb) > 0.35
    step = -0.025 if darken else 0.025

    cur_l = l
    for _ in range(45):
        cur_l = max(0.0, min(1.0, cur_l + step))
        nr, ng, nb = colorsys.hls_to_rgb(h, cur_l, s)
        candidate = (int(round(nr * 255)), int(round(ng * 255)), int(round(nb * 255)))
        if contrast_ratio(candidate, bg_rgb) >= min_ratio:
            return candidate
    return (0, 0, 0) if darken else (255, 255, 255)


def extract_palette_from_logo(logo_path: pathlib.Path) -> tuple[str, str, dict[str, Any]]:
    """Extract dominant chromatic brand colors from PNG/JPG/WEBP using optional Pillow."""
    try:
        from PIL import Image  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            "Pillow is required for --logo extraction. Install Pillow or pass --primary-hex '#RRGGBB'."
        ) from exc

    if not logo_path.exists():
        raise FileNotFoundError(f"Logo file not found: {logo_path}")

    with Image.open(logo_path) as img:
        orig_w, orig_h = img.size
        rgba = img.convert("RGBA")
        alpha_extrema = rgba.getchannel("A").getextrema()
        has_transparency = alpha_extrema[0] < 250

        # Downscale for deterministic fast clustering
        sample = rgba.copy()
        sample.thumbnail((160, 160))
        pixels = list(sample.getdata())

    opaque = [(r, g, b) for r, g, b, a in pixels if a >= 128]
    if not opaque:
        return "#1B3A5C", "#334155", {
            "width": orig_w,
            "height": orig_h,
            "aspect_ratio": round(orig_w / orig_h, 2) if orig_h else 1.0,
            "has_transparency": has_transparency,
            "is_monochrome_fallback": True,
        }

    # Filter out near-white and near-black neutral background pixels when finding brand chroma
    chroma_bins: collections.Counter[tuple[int, int, int]] = collections.Counter()
    neutral_bins: collections.Counter[tuple[int, int, int]] = collections.Counter()

    for r, g, b in opaque:
        lum = relative_luminance((r, g, b))
        _, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
        q = ((r // 16) * 16 + 8, (g // 16) * 16 + 8, (b // 16) * 16 + 8)
        if lum > 0.90 or lum < 0.03:
            continue
        if s >= 0.18 and v >= 0.15:
            chroma_bins[q] += 1
        else:
            neutral_bins[q] += 1

    if chroma_bins:
        ordered = chroma_bins.most_common()
        primary_rgb = ordered[0][0]
        # Find a distinct secondary color if available
        secondary_rgb = primary_rgb
        for cand_rgb, _ in ordered[1:]:
            dist = math.sqrt(sum((cand_rgb[i] - primary_rgb[i]) ** 2 for i in range(3)))
            if dist >= 65:
                secondary_rgb = cand_rgb
                break
        if secondary_rgb == primary_rgb:
            secondary_rgb = ensure_min_contrast(primary_rgb, WHITE, 6.0)
        mono = False
    elif neutral_bins:
        primary_rgb = neutral_bins.most_common(1)[0][0]
        secondary_rgb = (71, 85, 105)
        mono = True
    else:
        primary_rgb = (27, 58, 92)
        secondary_rgb = (71, 85, 105)
        mono = True

    mean_lum = sum(relative_luminance(px) for px in opaque) / len(opaque)
    metrics = {
        "width": orig_w,
        "height": orig_h,
        "aspect_ratio": round(orig_w / orig_h, 2) if orig_h else 1.0,
        "has_transparency": has_transparency,
        "mean_luminance": round(mean_lum, 3),
        "is_dark_logo": mean_lum < 0.35,
        "is_monochrome_fallback": mono,
    }
    return rgb_to_hex(primary_rgb), rgb_to_hex(secondary_rgb), metrics


def build_brand_dna(
    primary_hex: str,
    secondary_hex: str | None = None,
    logo_metrics: dict[str, Any] | None = None,
) -> dict[str, Any]:
    raw_primary = hex_to_rgb(primary_hex)
    raw_secondary = hex_to_rgb(secondary_hex) if secondary_hex else ensure_min_contrast(raw_primary, WHITE, 6.0)

    light_primary_aa = ensure_min_contrast(raw_primary, WHITE, 4.5)
    dark_primary_aa = ensure_min_contrast(raw_primary, DARK_CANVAS, 4.5)

    dna: dict[str, Any] = {
        "raw_primary_hex": rgb_to_hex(raw_primary),
        "raw_secondary_hex": rgb_to_hex(raw_secondary),
        "border_accent_hex": rgb_to_hex(raw_primary),
        "light_mode": {
            "primary_text_hex": rgb_to_hex(light_primary_aa),
            "body_text_hex": rgb_to_hex(BODY_LIGHT),
            "muted_text_hex": rgb_to_hex(MUTED_LIGHT),
            "detail_text_hex": rgb_to_hex(DETAIL_LIGHT),
            "canvas_hex": "#FFFFFF",
            "primary_contrast_on_white": contrast_ratio(light_primary_aa, WHITE),
            "body_contrast_on_white": contrast_ratio(BODY_LIGHT, WHITE),
            "muted_contrast_on_white": contrast_ratio(MUTED_LIGHT, WHITE),
        },
        "dark_mode": {
            "primary_text_hex": rgb_to_hex(dark_primary_aa),
            "body_text_hex": rgb_to_hex(BODY_DARK),
            "muted_text_hex": rgb_to_hex(MUTED_DARK),
            "canvas_hex": "#0F172A",
            "primary_contrast_on_dark": contrast_ratio(dark_primary_aa, DARK_CANVAS),
            "body_contrast_on_dark": contrast_ratio(BODY_DARK, DARK_CANVAS),
        },
        "logo_metrics": logo_metrics or {"source": "manual_hex"},
    }
    return dna


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def render_signature_html(dna: dict[str, Any], opts: argparse.Namespace) -> str:
    rtl = bool(opts.rtl)
    direction = "rtl" if rtl else "ltr"
    align = "right" if rtl else "left"
    lang = "ar" if rtl else "en"

    accent_border = dna["border_accent_hex"]
    light_primary = dna["light_mode"]["primary_text_hex"]
    dark_primary = dna["dark_mode"]["primary_text_hex"]
    body_hex = dna["light_mode"]["body_text_hex"]
    muted_hex = dna["light_mode"]["muted_text_hex"]
    detail_hex = dna["light_mode"]["detail_text_hex"]

    if rtl:
        logo_cell_style = f"padding:0 0 0 16px;border:0;border-left:3px solid {accent_border};width:88px;"
        info_cell_style = "padding:0 16px 0 0;border:0;text-align:right;"
        icon_pad = "padding:0 0 0 8px;border:0;"
        lbl_phone, lbl_email, lbl_web = "هاتف:", "البريد:", "الموقع:"
        alt_portfolio, alt_booking = "الموقع الشخصي", "حجز اجتماع"
        line_height = "1.5"
    else:
        logo_cell_style = f"padding:0 16px 0 0;border:0;border-right:3px solid {accent_border};width:88px;"
        info_cell_style = "padding:0 0 0 16px;border:0;text-align:left;"
        icon_pad = "padding:0 8px 0 0;border:0;"
        lbl_phone, lbl_email, lbl_web = "Tel:", "Email:", "Web:"
        alt_portfolio, alt_booking = "Portfolio", "Book a Meeting"
        line_height = "1.4"

    name = esc(opts.name)
    title = esc(opts.title)
    company = esc(opts.company)
    email = esc(opts.email)
    phone = esc(opts.phone)
    phone_href = esc(opts.phone_href)
    website = esc(opts.website)
    website_url = esc(opts.website_url)
    logo_url = esc(opts.logo_url)
    linkedin_url = esc(opts.linkedin_url)
    portfolio_url = esc(opts.portfolio_url)
    booking_url = esc(opts.booking_url)
    icon_li = esc(opts.icon_linkedin)
    icon_pf = esc(opts.icon_portfolio)
    icon_cal = esc(opts.icon_calendar)

    def bidi(snippet: str) -> str:
        return f'<span dir="ltr">{snippet}</span>' if rtl else snippet

    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
  <meta charset="UTF-8" />
  <meta name="color-scheme" content="light dark" />
  <meta name="supported-color-schemes" content="light dark" />
  <title>Branded Email Signature — {direction.upper()} (48px Icons)</title>
  <style>
    /* Progressive enhancement for Apple Mail / New Outlook dark mode;
       ALL layout & fallback colors remain 100% inline for Word HTML engine & Gmail. */
    @media (prefers-color-scheme: dark) {{
      body {{ background-color: #0F172A !important; }}
      .sig-primary {{ color: {dark_primary} !important; }}
      .sig-body {{ color: #F1F5F9 !important; }}
      .sig-muted {{ color: #CBD5E1 !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:16px;background-color:#FFFFFF;">
  <!--
    Brand Signature DNA Summary:
    - Raw Accent: {dna['raw_primary_hex']} | Light Ink (AA): {light_primary} ({dna['light_mode']['primary_contrast_on_white']}:1 on #FFFFFF)
    - Dark Mode Ink (AA): {dark_primary} ({dna['dark_mode']['primary_contrast_on_dark']}:1 on #0F172A)
    - Replace ALL {{{{PLACEHOLDER}}}} tokens before deploying. Zero hardcoded PII.
  -->
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" dir="{direction}"
         style="border-collapse:collapse;mso-table-lspace:0pt;mso-table-rspace:0pt;font-family:Segoe UI,Tahoma,Arial,sans-serif;font-size:13px;line-height:{line_height};color:{body_hex};max-width:560px;text-align:{align};">
    <tr>
      <td valign="top" style="{logo_cell_style}">
        <img src="{logo_url}" alt="{company}" width="84" height="84"
             style="display:block;border:0;outline:none;text-decoration:none;border-radius:6px;" />
      </td>
      <td valign="top" style="{info_cell_style}">
        <table role="presentation" cellpadding="0" cellspacing="0" border="0" dir="{direction}"
               style="border-collapse:collapse;mso-table-lspace:0pt;mso-table-rspace:0pt;text-align:{align};">
          <tr>
            <td class="sig-primary" style="padding:0 0 2px 0;border:0;font-size:16px;font-weight:700;color:{light_primary};">
              {name}
            </td>
          </tr>
          <tr>
            <td class="sig-muted" style="padding:0 0 8px 0;border:0;font-size:12px;color:{muted_hex};">
              {title} &nbsp;|&nbsp; <strong class="sig-body" style="color:{body_hex};">{company}</strong>
            </td>
          </tr>
          <tr>
            <td class="sig-muted" style="padding:0 0 3px 0;border:0;font-size:12px;color:{detail_hex};">
              {lbl_phone} {bidi(f'<a class="sig-primary" href="tel:{phone_href}" style="color:{light_primary};text-decoration:none;">{phone}</a>')}
              &nbsp;|&nbsp;
              {lbl_email} {bidi(f'<a class="sig-primary" href="mailto:{email}" style="color:{light_primary};text-decoration:none;">{email}</a>')}
            </td>
          </tr>
          <tr>
            <td class="sig-muted" style="padding:0 0 10px 0;border:0;font-size:12px;color:{detail_hex};">
              {lbl_web} {bidi(f'<a class="sig-primary" href="{website_url}" style="color:{light_primary};text-decoration:none;">{website}</a>')}
            </td>
          </tr>
          <tr>
            <td style="padding:0;border:0;">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" dir="{direction}"
                     style="border-collapse:collapse;">
                <tr>
                  <td style="{icon_pad}">
                    <a href="{linkedin_url}" style="text-decoration:none;border:0;">
                      <img src="{icon_li}" alt="LinkedIn" width="48" height="48"
                           style="display:block;border:0;outline:none;text-decoration:none;" />
                    </a>
                  </td>
                  <td style="{icon_pad}">
                    <a href="{portfolio_url}" style="text-decoration:none;border:0;">
                      <img src="{icon_pf}" alt="{alt_portfolio}" width="48" height="48"
                           style="display:block;border:0;outline:none;text-decoration:none;" />
                    </a>
                  </td>
                  <td style="padding:0;border:0;">
                    <a href="{booking_url}" style="text-decoration:none;border:0;">
                      <img src="{icon_cal}" alt="{alt_booking}" width="48" height="48"
                           style="display:block;border:0;outline:none;text-decoration:none;" />
                    </a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a client-branded, dark-mode-safe borderless HTML email signature (LTR / Arabic RTL)."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--logo", type=pathlib.Path, help="Client logo PNG/JPG/WEBP for automatic Brand DNA extraction.")
    src.add_argument("--primary-hex", help="Explicit 6-digit brand accent hex (e.g., '#1B3A5C').")

    parser.add_argument("--name", default="{{FULL_NAME}}")
    parser.add_argument("--title", default="{{JOB_TITLE}}")
    parser.add_argument("--company", default="{{COMPANY_NAME}}")
    parser.add_argument("--email", default="{{EMAIL_ADDRESS}}")
    parser.add_argument("--phone", default="{{PHONE_DISPLAY}}")
    parser.add_argument("--phone-href", default="{{PHONE_E164}}")
    parser.add_argument("--website", default="{{WEBSITE_DISPLAY}}")
    parser.add_argument("--website-url", default="{{WEBSITE_URL}}")
    parser.add_argument("--logo-url", default="{{LOGO_OR_AVATAR_URL}}")
    parser.add_argument("--linkedin-url", default="{{LINKEDIN_URL}}")
    parser.add_argument("--portfolio-url", default="{{GITHUB_OR_PORTFOLIO_URL}}")
    parser.add_argument("--booking-url", default="{{BOOKING_URL}}")
    parser.add_argument("--icon-linkedin", default="{{ICON_LINKEDIN_48PX_URL}}")
    parser.add_argument("--icon-portfolio", default="{{ICON_PORTFOLIO_48PX_URL}}")
    parser.add_argument("--icon-calendar", default="{{ICON_CALENDAR_48PX_URL}}")
    parser.add_argument("--rtl", action="store_true", help="Generate mirrored Arabic RTL (dir='rtl') signature table.")
    parser.add_argument("--out", type=pathlib.Path, help="Output HTML file path (omit to print to stdout).")
    parser.add_argument("--json-dna", type=pathlib.Path, help="Optional JSON output path for extracted Brand DNA metrics.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.logo:
        primary_hex, secondary_hex, logo_metrics = extract_palette_from_logo(args.logo)
    else:
        primary_hex = normalize_hex(args.primary_hex)
        secondary_hex = None
        logo_metrics = {"source": "manual_hex"}

    dna = build_brand_dna(primary_hex, secondary_hex=secondary_hex, logo_metrics=logo_metrics)
    rendered = render_signature_html(dna, args)

    if args.json_dna:
        args.json_dna.parent.mkdir(parents=True, exist_ok=True)
        args.json_dna.write_text(json.dumps(dna, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
        print(
            f"Signature written: {args.out} | dir={'rtl' if args.rtl else 'ltr'} | "
            f"raw={dna['raw_primary_hex']} | "
            f"light_aa={dna['light_mode']['primary_text_hex']} ({dna['light_mode']['primary_contrast_on_white']}:1) | "
            f"dark_aa={dna['dark_mode']['primary_text_hex']} ({dna['dark_mode']['primary_contrast_on_dark']}:1)"
        )
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
