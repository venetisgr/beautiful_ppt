from __future__ import annotations

from pydantic import BaseModel, Field


class SlideContent(BaseModel):
    id: int
    type: str = Field(description="Slide type: title, content, two-column, quote, image, closing")
    heading: str = ""
    subheading: str | None = None
    bullets: list[str] | None = None
    paragraphs: list[str] | None = None
    left: dict | None = None
    right: dict | None = None
    quote: str | None = None
    attribution: str | None = None
    notes: str | None = None


class PresentationMetadata(BaseModel):
    tone: str = "professional"
    max_slides: int = 12
    audience: str = ""


class PresentationOutline(BaseModel):
    title: str
    metadata: PresentationMetadata = PresentationMetadata()
    slides: list[SlideContent] = []


class GenerateOutlineRequest(BaseModel):
    raw_input: str
    tone: str = "professional"
    max_slides: int = 12
    audience: str = ""
    additional_context: dict = {}


class RefineSlideRequest(BaseModel):
    slide: SlideContent
    instruction: str = Field(description="What to do: expand, condense, rephrase, etc.")
    tone: str = "professional"


class ExportRequest(BaseModel):
    slides: list[SlideContent]
    title: str
    theme_id: str = "corporate-blue"
    format: str = Field(description="Output format: pptx, html, or both")


class ClarifyRequest(BaseModel):
    raw_input: str


class ClarifyResponse(BaseModel):
    questions: list[dict]


class ThemeInfo(BaseModel):
    id: str
    name: str
    description: str
    preview_url: str | None = None
    category: str = "general"
