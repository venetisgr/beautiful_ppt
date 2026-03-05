from __future__ import annotations

from io import BytesIO

from pptx import Presentation


def extract_content_from_pptx(file_bytes: bytes) -> dict:
    """Extract text content from an uploaded .pptx file."""
    prs = Presentation(BytesIO(file_bytes))
    slides = []

    for i, slide in enumerate(prs.slides, 1):
        slide_data = {
            "id": i,
            "type": "content",
            "heading": "",
            "bullets": [],
            "notes": "",
        }

        for shape in slide.shapes:
            if shape.has_text_frame:
                for j, paragraph in enumerate(shape.text_frame.paragraphs):
                    text = paragraph.text.strip()
                    if not text:
                        continue
                    if j == 0 and not slide_data["heading"]:
                        slide_data["heading"] = text
                    else:
                        slide_data["bullets"].append(text)

            if hasattr(shape, "title") and shape == slide.shapes.title:
                slide_data["heading"] = shape.text.strip()

        if slide.has_notes_slide:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
            if notes_text:
                slide_data["notes"] = notes_text

        if i == 1 and not slide_data["bullets"]:
            slide_data["type"] = "title"
            if slide_data["bullets"]:
                slide_data["subheading"] = slide_data["bullets"][0]
                slide_data["bullets"] = []

        slides.append(slide_data)

    title = slides[0]["heading"] if slides else "Untitled Presentation"
    return {
        "title": title,
        "slides": slides,
        "slide_count": len(slides),
    }
