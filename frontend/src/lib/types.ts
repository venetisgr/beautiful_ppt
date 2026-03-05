export interface SlideContent {
  id: number;
  type: "title" | "content" | "two-column" | "quote" | "image" | "closing";
  heading?: string;
  subheading?: string;
  bullets?: string[];
  paragraphs?: string[];
  left?: { title: string; content: string };
  right?: { title: string; content: string };
  quote?: string;
  attribution?: string;
  notes?: string;
}

export interface PresentationMetadata {
  tone: string;
  max_slides: number;
  audience: string;
}

export interface PresentationOutline {
  title: string;
  metadata?: PresentationMetadata;
  slides: SlideContent[];
}

export interface ClarifyQuestion {
  question: string;
  type: "text" | "select" | "number";
  options?: string[];
}

export interface ThemeInfo {
  id: string;
  name: string;
  description: string;
  preview_url: string | null;
  category: string;
}

export type WizardStep = "input" | "edit" | "export";
