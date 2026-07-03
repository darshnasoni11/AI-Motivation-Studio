"""
Renders a quote onto a premium dark/purple gradient image card,
returned as PNG bytes for st.download_button.
"""

import io
import textwrap

from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT = 1080, 1080

TOP_COLOR = (10, 8, 20)
BOTTOM_COLOR = (60, 22, 110)
ACCENT = (168, 108, 255)


def _vertical_gradient(width, height, top_color, bottom_color):
    base = Image.new("RGB", (width, height), top_color)
    draw = ImageDraw.Draw(base)
    for y in range(height):
        ratio = y / height
        r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
        g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
        b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    return base


def _load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def render_quote_image(quote: str, category: str, icon: str = "✨") -> bytes:
    img = _vertical_gradient(WIDTH, HEIGHT, TOP_COLOR, BOTTOM_COLOR)
    draw = ImageDraw.Draw(img, "RGBA")

    # soft glow circles for glass effect
    draw.ellipse((-200, -200, 400, 400), fill=(168, 108, 255, 40))
    draw.ellipse((700, 750, 1300, 1350), fill=(90, 40, 180, 35))

    # glass card
    pad = 90
    card_box = (pad, 280, WIDTH - pad, HEIGHT - 260)
    draw.rounded_rectangle(card_box, radius=40, fill=(255, 255, 255, 18),
                            outline=(255, 255, 255, 60), width=2)

    # category tag
    tag_font = _load_font(34, bold=True)
    tag_text = f"{icon}  {category.upper()}"
    draw.text((pad + 50, 330), tag_text, font=tag_font, fill=ACCENT)

    # quote text, wrapped
    quote_font = _load_font(56, bold=True)
    wrapped = textwrap.fill(quote, width=28)
    draw.multiline_text(
        (pad + 50, 430), wrapped, font=quote_font, fill=(245, 245, 250),
        spacing=18,
    )

    # branding footer
    brand_font = _load_font(30, bold=True)
    draw.text((pad + 50, HEIGHT - 190), "AI MOTIVATION STUDIO",
              font=brand_font, fill=(200, 180, 255))

    sub_font = _load_font(24)
    draw.text((pad + 50, HEIGHT - 150), "Generated with AI • Share your drive",
              font=sub_font, fill=(180, 170, 200))

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
