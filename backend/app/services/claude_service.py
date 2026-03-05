from __future__ import annotations

import json
from typing import AsyncIterator

import anthropic

from app.config import settings

client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

SYSTEM_PROMPT = """You are an expert presentation designer and content strategist.
You help users transform raw ideas into well-structured, compelling presentation slides.

Key principles:
- Quality over quantity: use fewer slides if the content doesn't warrant more
- Each slide should have ONE clear message
- Use concise, impactful language appropriate to the requested tone
- Speaker notes should add context, not repeat the slide content
- Structure content logically with a clear narrative flow"""


def generate_clarifying_questions(raw_input: str) -> list[dict]:
    """Given raw user input, generate smart follow-up questions."""
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"""Based on this presentation idea, generate 3-5 clarifying questions
to help create the best possible presentation. Return as JSON array of objects
with "question" and "type" fields. Type can be "text", "select", or "number".
For "select" type, include an "options" array.

User's idea: {raw_input}

Return ONLY valid JSON, no markdown or explanation.""",
            }
        ],
    )
    text = response.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(text)


def generate_slide_outline(
    raw_input: str,
    tone: str = "professional",
    max_slides: int = 12,
    audience: str = "",
    additional_context: dict | None = None,
) -> dict:
    """Generate a structured slide outline from user input."""
    context_str = ""
    if additional_context:
        context_str = "\n".join(f"- {k}: {v}" for k, v in additional_context.items())

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"""Create a presentation outline based on this input.

**User's idea/notes:**
{raw_input}

**Tone:** {tone}
**Audience:** {audience or "General"}
**Maximum slides:** {max_slides} (use fewer if the content is better served by fewer slides)
{f"**Additional context:**{chr(10)}{context_str}" if context_str else ""}

Return a JSON object with this exact structure:
{{
  "title": "Presentation Title",
  "slides": [
    {{
      "id": 1,
      "type": "title",
      "heading": "Main Title",
      "subheading": "Subtitle or tagline"
    }},
    {{
      "id": 2,
      "type": "content",
      "heading": "Slide Heading",
      "bullets": ["Point 1", "Point 2", "Point 3"],
      "notes": "Speaker notes for this slide"
    }}
  ]
}}

Slide types available: title, content, two-column, quote, closing.
For two-column: include "left" and "right" objects with "title" and "content" fields.
For quote: include "quote" and "attribution" fields.
For closing: include "heading" and optional "subheading".

Return ONLY valid JSON, no markdown or explanation.""",
            }
        ],
    )
    text = response.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(text)


def refine_slide_content(
    slide: dict,
    instruction: str,
    tone: str = "professional",
) -> dict:
    """Refine a single slide's content based on user instruction."""
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"""Modify this slide based on the instruction below.

**Current slide:**
{json.dumps(slide, indent=2)}

**Instruction:** {instruction}
**Tone:** {tone}

Return the modified slide as a JSON object with the same structure.
Keep the same "id" and "type". Return ONLY valid JSON.""",
            }
        ],
    )
    text = response.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(text)


def generate_speaker_notes(slides: list[dict], tone: str = "professional") -> list[dict]:
    """Generate speaker notes for all slides that don't have them."""
    slides_without_notes = [s for s in slides if not s.get("notes")]
    if not slides_without_notes:
        return slides

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"""Generate speaker notes for these slides. The notes should add context
and talking points, not repeat what's on the slide.

**Tone:** {tone}

**Slides needing notes:**
{json.dumps(slides_without_notes, indent=2)}

Return a JSON array of objects with "id" and "notes" fields.
Return ONLY valid JSON.""",
            }
        ],
    )
    text = response.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    notes_map = {n["id"]: n["notes"] for n in json.loads(text)}

    for slide in slides:
        if slide["id"] in notes_map:
            slide["notes"] = notes_map[slide["id"]]
    return slides
