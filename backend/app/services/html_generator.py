from __future__ import annotations

import html

HTML_THEMES = {
    "corporate-blue": {
        "name": "Corporate Blue",
        "bg": "#ffffff",
        "title_bg": "#1a365d",
        "text": "#333333",
        "heading": "#1a365d",
        "accent": "#2e86c1",
        "title_text": "#ffffff",
        "font_heading": "'Segoe UI', system-ui, sans-serif",
        "font_body": "'Segoe UI', system-ui, sans-serif",
    },
}


def generate_html_presentation(
    slides: list[dict],
    title: str,
    theme_id: str = "corporate-blue",
) -> str:
    """Generate a self-contained HTML presentation file."""
    theme = HTML_THEMES.get(theme_id, HTML_THEMES["corporate-blue"])
    slides_html = "\n".join(_render_slide(s, theme) for s in slides)
    escaped_title = html.escape(title)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escaped_title}</title>
<style>
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

html {{
  scroll-snap-type: y mandatory;
  overflow-y: scroll;
  scroll-behavior: smooth;
}}

body {{
  font-family: {theme["font_body"]};
  color: {theme["text"]};
  background: {theme["bg"]};
  -webkit-font-smoothing: antialiased;
}}

.slide {{
  width: 100vw;
  height: 100vh;
  height: 100dvh;
  scroll-snap-align: start;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: clamp(2rem, 5vw, 6rem);
  position: relative;
  overflow: hidden;
}}

.slide--title {{
  background: {theme["title_bg"]};
  color: {theme["title_text"]};
}}

.slide--content {{
  background: {theme["bg"]};
}}

.slide--quote {{
  background: {theme["title_bg"]};
  color: {theme["title_text"]};
}}

.slide--closing {{
  background: {theme["title_bg"]};
  color: {theme["title_text"]};
}}

.slide__heading {{
  font-family: {theme["font_heading"]};
  font-size: clamp(1.8rem, 4vw, 3.5rem);
  font-weight: 700;
  margin-bottom: 1rem;
  line-height: 1.2;
}}

.slide--title .slide__heading {{
  font-size: clamp(2.5rem, 6vw, 5rem);
  text-align: center;
}}

.slide__subheading {{
  font-size: clamp(1rem, 2vw, 1.8rem);
  opacity: 0.8;
  text-align: center;
  max-width: 700px;
}}

.slide__content {{
  max-width: min(90vw, 1000px);
  width: 100%;
}}

.slide__bullets {{
  list-style: none;
  padding: 0;
  margin-top: 1.5rem;
}}

.slide__bullets li {{
  padding: 0.6rem 0 0.6rem 2rem;
  position: relative;
  font-size: clamp(1rem, 2vw, 1.4rem);
  line-height: 1.6;
}}

.slide__bullets li::before {{
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 8px;
  height: 8px;
  background: {theme["accent"]};
  border-radius: 50%;
}}

.slide__quote {{
  font-size: clamp(1.4rem, 3vw, 2.4rem);
  font-style: italic;
  text-align: center;
  max-width: 800px;
  line-height: 1.5;
}}

.slide__attribution {{
  margin-top: 1.5rem;
  font-size: clamp(0.9rem, 1.5vw, 1.2rem);
  opacity: 0.7;
}}

.slide__columns {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3rem;
  margin-top: 1.5rem;
  width: 100%;
  max-width: min(90vw, 1000px);
}}

.slide__col-title {{
  font-family: {theme["font_heading"]};
  font-size: clamp(1rem, 1.8vw, 1.4rem);
  color: {theme["accent"]};
  font-weight: 600;
  margin-bottom: 0.8rem;
}}

.slide__col-content {{
  font-size: clamp(0.9rem, 1.5vw, 1.2rem);
  line-height: 1.6;
}}

.accent-bar {{
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: {theme["accent"]};
}}

/* Animations */
.reveal {{
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.8s ease, transform 0.8s ease;
}}

.reveal.visible {{
  opacity: 1;
  transform: translateY(0);
}}

.reveal-delay-1 {{ transition-delay: 0.1s; }}
.reveal-delay-2 {{ transition-delay: 0.2s; }}
.reveal-delay-3 {{ transition-delay: 0.3s; }}
.reveal-delay-4 {{ transition-delay: 0.4s; }}
.reveal-delay-5 {{ transition-delay: 0.5s; }}

/* Progress bar */
.progress-bar {{
  position: fixed;
  top: 0;
  left: 0;
  height: 3px;
  background: {theme["accent"]};
  z-index: 100;
  transition: width 0.3s ease;
}}

/* Navigation dots */
.nav-dots {{
  position: fixed;
  right: 1.5rem;
  top: 50%;
  transform: translateY(-50%);
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  z-index: 100;
}}

.nav-dot {{
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: {theme["accent"]};
  opacity: 0.3;
  cursor: pointer;
  transition: opacity 0.3s, transform 0.3s;
  border: none;
  padding: 0;
}}

.nav-dot.active {{
  opacity: 1;
  transform: scale(1.3);
}}

/* Responsive */
@media (max-width: 768px) {{
  .slide__columns {{
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }}
  .nav-dots {{ display: none; }}
}}

@media (prefers-reduced-motion: reduce) {{
  .reveal {{
    opacity: 1;
    transform: none;
    transition: none;
  }}
  html {{ scroll-behavior: auto; }}
}}
</style>
</head>
<body>
<div class="progress-bar" id="progress"></div>
<nav class="nav-dots" id="navDots"></nav>

{slides_html}

<script>
(function() {{
  const slides = document.querySelectorAll('.slide');
  const progress = document.getElementById('progress');
  const navDots = document.getElementById('navDots');
  let currentSlide = 0;

  // Create nav dots
  slides.forEach((_, i) => {{
    const dot = document.createElement('button');
    dot.className = 'nav-dot' + (i === 0 ? ' active' : '');
    dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
    dot.addEventListener('click', () => slides[i].scrollIntoView({{ behavior: 'smooth' }}));
    navDots.appendChild(dot);
  }});

  // Intersection observer for animations
  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(entry => {{
      if (entry.isIntersecting) {{
        entry.target.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));
        // Update current slide
        const idx = Array.from(slides).indexOf(entry.target);
        if (idx !== -1) {{
          currentSlide = idx;
          updateProgress();
          updateDots();
        }}
      }}
    }});
  }}, {{ threshold: 0.5 }});

  slides.forEach(slide => observer.observe(slide));

  function updateProgress() {{
    const pct = ((currentSlide + 1) / slides.length) * 100;
    progress.style.width = pct + '%';
  }}

  function updateDots() {{
    navDots.querySelectorAll('.nav-dot').forEach((dot, i) => {{
      dot.classList.toggle('active', i === currentSlide);
    }});
  }}

  // Keyboard navigation
  document.addEventListener('keydown', (e) => {{
    if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === ' ') {{
      e.preventDefault();
      if (currentSlide < slides.length - 1) {{
        slides[currentSlide + 1].scrollIntoView({{ behavior: 'smooth' }});
      }}
    }} else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {{
      e.preventDefault();
      if (currentSlide > 0) {{
        slides[currentSlide - 1].scrollIntoView({{ behavior: 'smooth' }});
      }}
    }}
  }});

  // Touch support
  let touchStartY = 0;
  document.addEventListener('touchstart', (e) => {{ touchStartY = e.touches[0].clientY; }});
  document.addEventListener('touchend', (e) => {{
    const diff = touchStartY - e.changedTouches[0].clientY;
    if (Math.abs(diff) > 50) {{
      if (diff > 0 && currentSlide < slides.length - 1) {{
        slides[currentSlide + 1].scrollIntoView({{ behavior: 'smooth' }});
      }} else if (diff < 0 && currentSlide > 0) {{
        slides[currentSlide - 1].scrollIntoView({{ behavior: 'smooth' }});
      }}
    }}
  }});

  updateProgress();
}})();
</script>
</body>
</html>"""


def _render_slide(slide: dict, theme: dict) -> str:
    """Render a single slide to HTML."""
    slide_type = slide.get("type", "content")

    if slide_type == "title":
        return _render_title_slide(slide, theme)
    elif slide_type == "content":
        return _render_content_slide(slide, theme)
    elif slide_type == "two-column":
        return _render_two_column_slide(slide, theme)
    elif slide_type == "quote":
        return _render_quote_slide(slide, theme)
    elif slide_type == "closing":
        return _render_closing_slide(slide, theme)
    else:
        return _render_content_slide(slide, theme)


def _render_title_slide(slide: dict, theme: dict) -> str:
    heading = html.escape(slide.get("heading", ""))
    subheading = html.escape(slide.get("subheading", ""))
    sub_html = f'<p class="slide__subheading reveal reveal-delay-2">{subheading}</p>' if subheading else ""
    return f"""<section class="slide slide--title">
  <h1 class="slide__heading reveal reveal-delay-1">{heading}</h1>
  {sub_html}
</section>"""


def _render_content_slide(slide: dict, theme: dict) -> str:
    heading = html.escape(slide.get("heading", ""))
    bullets = slide.get("bullets", [])
    paragraphs = slide.get("paragraphs", [])

    body = ""
    if bullets:
        items = "\n".join(
            f'    <li class="reveal reveal-delay-{min(i+2, 5)}">{html.escape(b)}</li>'
            for i, b in enumerate(bullets)
        )
        body = f'<ul class="slide__bullets">\n{items}\n  </ul>'
    elif paragraphs:
        body = "\n".join(
            f'<p class="reveal reveal-delay-{min(i+2, 5)}" style="margin-top:1rem;line-height:1.6;font-size:clamp(1rem,1.8vw,1.3rem)">{html.escape(p)}</p>'
            for i, p in enumerate(paragraphs)
        )

    return f"""<section class="slide slide--content">
  <div class="accent-bar"></div>
  <div class="slide__content">
    <h2 class="slide__heading reveal reveal-delay-1">{heading}</h2>
    {body}
  </div>
</section>"""


def _render_two_column_slide(slide: dict, theme: dict) -> str:
    heading = html.escape(slide.get("heading", ""))
    left = slide.get("left", {})
    right = slide.get("right", {})

    return f"""<section class="slide slide--content">
  <div class="accent-bar"></div>
  <div class="slide__content">
    <h2 class="slide__heading reveal reveal-delay-1">{heading}</h2>
    <div class="slide__columns">
      <div class="reveal reveal-delay-2">
        <div class="slide__col-title">{html.escape(left.get("title", ""))}</div>
        <div class="slide__col-content">{html.escape(left.get("content", ""))}</div>
      </div>
      <div class="reveal reveal-delay-3">
        <div class="slide__col-title">{html.escape(right.get("title", ""))}</div>
        <div class="slide__col-content">{html.escape(right.get("content", ""))}</div>
      </div>
    </div>
  </div>
</section>"""


def _render_quote_slide(slide: dict, theme: dict) -> str:
    quote = html.escape(slide.get("quote", ""))
    attribution = html.escape(slide.get("attribution", ""))
    attr_html = f'<p class="slide__attribution reveal reveal-delay-2">— {attribution}</p>' if attribution else ""
    return f"""<section class="slide slide--quote">
  <blockquote class="slide__quote reveal reveal-delay-1">"{quote}"</blockquote>
  {attr_html}
</section>"""


def _render_closing_slide(slide: dict, theme: dict) -> str:
    heading = html.escape(slide.get("heading", "Thank You"))
    subheading = html.escape(slide.get("subheading", ""))
    sub_html = f'<p class="slide__subheading reveal reveal-delay-2">{subheading}</p>' if subheading else ""
    return f"""<section class="slide slide--closing">
  <h2 class="slide__heading reveal reveal-delay-1">{heading}</h2>
  {sub_html}
</section>"""
