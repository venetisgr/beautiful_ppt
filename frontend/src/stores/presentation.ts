import { create } from "zustand";
import type {
  SlideContent,
  PresentationMetadata,
  WizardStep,
  ClarifyQuestion,
} from "@/lib/types";

interface PresentationState {
  // Wizard
  step: WizardStep;
  setStep: (step: WizardStep) => void;

  // Step 1: Input
  rawInput: string;
  setRawInput: (input: string) => void;
  clarifyQuestions: ClarifyQuestion[];
  setClarifyQuestions: (questions: ClarifyQuestion[]) => void;
  clarifyAnswers: Record<string, string>;
  setClarifyAnswer: (question: string, answer: string) => void;

  // Metadata
  metadata: PresentationMetadata;
  setMetadata: (metadata: Partial<PresentationMetadata>) => void;

  // Content
  title: string;
  setTitle: (title: string) => void;
  slides: SlideContent[];
  setSlides: (slides: SlideContent[]) => void;
  updateSlide: (id: number, updates: Partial<SlideContent>) => void;
  addSlide: (afterId: number) => void;
  removeSlide: (id: number) => void;
  moveSlide: (fromIndex: number, toIndex: number) => void;

  // Theme
  selectedTheme: string;
  setSelectedTheme: (themeId: string) => void;

  // Loading
  isLoading: boolean;
  setIsLoading: (loading: boolean) => void;
  error: string | null;
  setError: (error: string | null) => void;

  // Reset
  reset: () => void;
}

const initialState = {
  step: "input" as WizardStep,
  rawInput: "",
  clarifyQuestions: [] as ClarifyQuestion[],
  clarifyAnswers: {} as Record<string, string>,
  metadata: { tone: "professional", max_slides: 12, audience: "" },
  title: "",
  slides: [] as SlideContent[],
  selectedTheme: "corporate-blue",
  isLoading: false,
  error: null as string | null,
};

export const usePresentationStore = create<PresentationState>((set, get) => ({
  ...initialState,

  setStep: (step) => set({ step }),
  setRawInput: (rawInput) => set({ rawInput }),
  setClarifyQuestions: (clarifyQuestions) => set({ clarifyQuestions }),
  setClarifyAnswer: (question, answer) =>
    set((s) => ({
      clarifyAnswers: { ...s.clarifyAnswers, [question]: answer },
    })),
  setMetadata: (metadata) =>
    set((s) => ({ metadata: { ...s.metadata, ...metadata } })),
  setTitle: (title) => set({ title }),
  setSlides: (slides) => set({ slides }),

  updateSlide: (id, updates) =>
    set((s) => ({
      slides: s.slides.map((slide) =>
        slide.id === id ? { ...slide, ...updates } : slide
      ),
    })),

  addSlide: (afterId) =>
    set((s) => {
      const idx = s.slides.findIndex((sl) => sl.id === afterId);
      const newId = Math.max(...s.slides.map((sl) => sl.id), 0) + 1;
      const newSlide: SlideContent = {
        id: newId,
        type: "content",
        heading: "New Slide",
        bullets: ["Point 1"],
      };
      const newSlides = [...s.slides];
      newSlides.splice(idx + 1, 0, newSlide);
      return { slides: newSlides };
    }),

  removeSlide: (id) =>
    set((s) => ({
      slides: s.slides.filter((sl) => sl.id !== id),
    })),

  moveSlide: (fromIndex, toIndex) =>
    set((s) => {
      const newSlides = [...s.slides];
      const [moved] = newSlides.splice(fromIndex, 1);
      newSlides.splice(toIndex, 0, moved);
      return { slides: newSlides };
    }),

  setSelectedTheme: (selectedTheme) => set({ selectedTheme }),
  setIsLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  reset: () => set(initialState),
}));
