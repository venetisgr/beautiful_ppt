import type {
  ClarifyQuestion,
  PresentationOutline,
  SlideContent,
  ThemeInfo,
} from "./types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function apiCall<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  if (!res.ok) {
    const error = await res.text();
    throw new Error(`API error (${res.status}): ${error}`);
  }

  return res.json();
}

export async function getClarifyingQuestions(
  rawInput: string
): Promise<ClarifyQuestion[]> {
  const data = await apiCall<{ questions: ClarifyQuestion[] }>(
    "/api/generate/clarify",
    {
      method: "POST",
      body: JSON.stringify({ raw_input: rawInput }),
    }
  );
  return data.questions;
}

export async function generateOutline(params: {
  raw_input: string;
  tone: string;
  max_slides: number;
  audience: string;
  additional_context?: Record<string, string>;
}): Promise<PresentationOutline> {
  return apiCall<PresentationOutline>("/api/generate/outline", {
    method: "POST",
    body: JSON.stringify(params),
  });
}

export async function refineSlide(params: {
  slide: SlideContent;
  instruction: string;
  tone: string;
}): Promise<SlideContent> {
  return apiCall<SlideContent>("/api/generate/refine", {
    method: "POST",
    body: JSON.stringify(params),
  });
}

export async function generateSpeakerNotes(
  slides: SlideContent[],
  tone: string
): Promise<SlideContent[]> {
  const data = await apiCall<{ slides: SlideContent[] }>(
    "/api/generate/speaker-notes",
    {
      method: "POST",
      body: JSON.stringify({ slides, tone }),
    }
  );
  return data.slides;
}

export async function getThemes(): Promise<ThemeInfo[]> {
  return apiCall<ThemeInfo[]>("/api/themes/");
}

export async function exportPptx(params: {
  slides: SlideContent[];
  title: string;
  theme_id: string;
}): Promise<Blob> {
  const res = await fetch(`${API_BASE}/api/export/pptx`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...params, format: "pptx" }),
  });
  if (!res.ok) throw new Error("Failed to export PPTX");
  return res.blob();
}

export async function exportHtml(params: {
  slides: SlideContent[];
  title: string;
  theme_id: string;
}): Promise<Blob> {
  const res = await fetch(`${API_BASE}/api/export/html`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...params, format: "html" }),
  });
  if (!res.ok) throw new Error("Failed to export HTML");
  return res.blob();
}

export async function uploadPptx(file: File): Promise<PresentationOutline> {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${API_BASE}/api/upload/pptx`, {
    method: "POST",
    body: formData,
  });

  if (!res.ok) throw new Error("Failed to upload file");
  return res.json();
}
