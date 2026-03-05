from __future__ import annotations

from io import BytesIO
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

TEMPLATES_DIR = Path(__file__).parent.parent / "templates" / "pptx"

# Theme definitions with colors and fonts
THEMES = {
    "corporate-blue": {
        "name": "Corporate Blue",
        "bg_color": RGBColor(0xFF, 0xFF, 0xFF),
        "title_color": RGBColor(0x1A, 0x36, 0x5D),
        "text_color": RGBColor(0x33, 0x33, 0x33),
        "accent_color": RGBColor(0x2E, 0x86, 0xC1),
        "heading_font": "Calibri",
        "body_font": "Calibri",
        "title_bg": RGBColor(0x1A, 0x36, 0x5D),
        "title_text": RGBColor(0xFF, 0xFF, 0xFF),
    },
}


def generate_pptx(slides: list[dict], title: str, theme_id: str = "corporate-blue") -> bytes:
    """Generate a .pptx file from slide content and theme."""
    theme = THEMES.get(theme_id, THEMES["corporate-blue"])
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    for slide_data in slides:
        slide_type = slide_data.get("type", "content")

        if slide_type == "title":
            _add_title_slide(prs, slide_data, theme)
        elif slide_type == "content":
            _add_content_slide(prs, slide_data, theme)
        elif slide_type == "two-column":
            _add_two_column_slide(prs, slide_data, theme)
        elif slide_type == "quote":
            _add_quote_slide(prs, slide_data, theme)
        elif slide_type == "closing":
            _add_closing_slide(prs, slide_data, theme)
        else:
            _add_content_slide(prs, slide_data, theme)

    buffer = BytesIO()
    prs.save(buffer)
    buffer.seek(0)
    return buffer.read()


def _add_bg(slide, color: RGBColor):
    """Set slide background color."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_text_box(slide, left, top, width, height, text, font_name, font_size, color, bold=False, alignment=PP_ALIGN.LEFT):
    """Add a text box to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = font_name
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = alignment
    return txBox


def _add_title_slide(prs, slide_data, theme):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    _add_bg(slide, theme["title_bg"])

    _add_text_box(
        slide,
        Inches(1.5), Inches(2.2), Inches(10.3), Inches(1.5),
        slide_data.get("heading", ""),
        theme["heading_font"], 44, theme["title_text"], bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    subheading = slide_data.get("subheading", "")
    if subheading:
        _add_text_box(
            slide,
            Inches(2), Inches(4.0), Inches(9.3), Inches(1),
            subheading,
            theme["body_font"], 24, RGBColor(0xBB, 0xCC, 0xDD),
            alignment=PP_ALIGN.CENTER,
        )

    if slide_data.get("notes"):
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]


def _add_content_slide(prs, slide_data, theme):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_bg(slide, theme["bg_color"])

    # Accent bar at top
    shape = slide.shapes.add_shape(
        1, Inches(0), Inches(0), prs.slide_width, Inches(0.08)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = theme["accent_color"]
    shape.line.fill.background()

    # Heading
    _add_text_box(
        slide,
        Inches(1), Inches(0.8), Inches(11.3), Inches(1),
        slide_data.get("heading", ""),
        theme["heading_font"], 32, theme["title_color"], bold=True,
    )

    # Bullets
    bullets = slide_data.get("bullets", [])
    if bullets:
        top = Inches(2.2)
        for bullet in bullets:
            _add_text_box(
                slide,
                Inches(1.3), top, Inches(10.7), Inches(0.6),
                f"  {bullet}",
                theme["body_font"], 20, theme["text_color"],
            )
            top += Inches(0.7)

    # Paragraphs
    paragraphs = slide_data.get("paragraphs", [])
    if paragraphs:
        top = Inches(2.2)
        for para in paragraphs:
            _add_text_box(
                slide,
                Inches(1), top, Inches(11.3), Inches(1.2),
                para,
                theme["body_font"], 18, theme["text_color"],
            )
            top += Inches(1.4)

    if slide_data.get("notes"):
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]


def _add_two_column_slide(prs, slide_data, theme):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_bg(slide, theme["bg_color"])

    # Heading
    _add_text_box(
        slide,
        Inches(1), Inches(0.8), Inches(11.3), Inches(1),
        slide_data.get("heading", ""),
        theme["heading_font"], 32, theme["title_color"], bold=True,
    )

    left = slide_data.get("left", {})
    right = slide_data.get("right", {})

    # Left column
    if left:
        _add_text_box(
            slide,
            Inches(1), Inches(2.2), Inches(5), Inches(0.6),
            left.get("title", ""),
            theme["heading_font"], 22, theme["accent_color"], bold=True,
        )
        _add_text_box(
            slide,
            Inches(1), Inches(3.0), Inches(5), Inches(3),
            left.get("content", ""),
            theme["body_font"], 18, theme["text_color"],
        )

    # Right column
    if right:
        _add_text_box(
            slide,
            Inches(7.3), Inches(2.2), Inches(5), Inches(0.6),
            right.get("title", ""),
            theme["heading_font"], 22, theme["accent_color"], bold=True,
        )
        _add_text_box(
            slide,
            Inches(7.3), Inches(3.0), Inches(5), Inches(3),
            right.get("content", ""),
            theme["body_font"], 18, theme["text_color"],
        )

    if slide_data.get("notes"):
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]


def _add_quote_slide(prs, slide_data, theme):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_bg(slide, theme["title_bg"])

    quote = slide_data.get("quote", "")
    _add_text_box(
        slide,
        Inches(2), Inches(2), Inches(9.3), Inches(3),
        f'"{quote}"',
        theme["heading_font"], 28, theme["title_text"],
        alignment=PP_ALIGN.CENTER,
    )

    attribution = slide_data.get("attribution", "")
    if attribution:
        _add_text_box(
            slide,
            Inches(2), Inches(5.2), Inches(9.3), Inches(0.6),
            f"— {attribution}",
            theme["body_font"], 20, RGBColor(0xBB, 0xCC, 0xDD),
            alignment=PP_ALIGN.CENTER,
        )

    if slide_data.get("notes"):
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]


def _add_closing_slide(prs, slide_data, theme):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _add_bg(slide, theme["title_bg"])

    _add_text_box(
        slide,
        Inches(1.5), Inches(2.5), Inches(10.3), Inches(1.5),
        slide_data.get("heading", "Thank You"),
        theme["heading_font"], 44, theme["title_text"], bold=True,
        alignment=PP_ALIGN.CENTER,
    )

    subheading = slide_data.get("subheading", "")
    if subheading:
        _add_text_box(
            slide,
            Inches(2), Inches(4.3), Inches(9.3), Inches(1),
            subheading,
            theme["body_font"], 22, RGBColor(0xBB, 0xCC, 0xDD),
            alignment=PP_ALIGN.CENTER,
        )

    if slide_data.get("notes"):
        notes_slide = slide.notes_slide
        notes_slide.notes_text_frame.text = slide_data["notes"]
