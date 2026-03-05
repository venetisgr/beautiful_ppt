"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { usePresentationStore } from "@/stores/presentation";
import { refineSlide } from "@/lib/api";
import { StepIndicator } from "@/components/wizard/StepIndicator";
import { Button } from "@/components/ui/Button";
import type { SlideContent } from "@/lib/types";

function SlideCard({
  slide,
  onUpdate,
  onDelete,
  onAddAfter,
  onRefine,
  isRefining,
}: {
  slide: SlideContent;
  onUpdate: (updates: Partial<SlideContent>) => void;
  onDelete: () => void;
  onAddAfter: () => void;
  onRefine: (instruction: string) => void;
  isRefining: boolean;
}) {
  const [showRefine, setShowRefine] = useState(false);
  const [refineInstruction, setRefineInstruction] = useState("");

  const typeColors: Record<string, string> = {
    title: "bg-blue-100 text-blue-800",
    content: "bg-gray-100 text-gray-800",
    "two-column": "bg-purple-100 text-purple-800",
    quote: "bg-amber-100 text-amber-800",
    closing: "bg-green-100 text-green-800",
  };

  return (
    <div className="bg-white rounded-lg border border-gray-200 p-5 shadow-sm">
      <div className="flex items-center justify-between mb-3">
        <span
          className={`text-xs font-medium px-2 py-1 rounded ${typeColors[slide.type] || "bg-gray-100 text-gray-800"}`}
        >
          {slide.type}
        </span>
        <div className="flex gap-1">
          <button
            onClick={() => setShowRefine(!showRefine)}
            className="text-xs px-2 py-1 text-blue-600 hover:bg-blue-50 rounded"
          >
            AI Refine
          </button>
          <button
            onClick={onAddAfter}
            className="text-xs px-2 py-1 text-gray-500 hover:bg-gray-100 rounded"
          >
            + Add After
          </button>
          <button
            onClick={onDelete}
            className="text-xs px-2 py-1 text-red-500 hover:bg-red-50 rounded"
          >
            Delete
          </button>
        </div>
      </div>

      <input
        type="text"
        value={slide.heading || ""}
        onChange={(e) => onUpdate({ heading: e.target.value })}
        className="w-full text-lg font-semibold text-gray-900 border-0 border-b border-transparent hover:border-gray-200 focus:border-blue-500 focus:ring-0 px-0 py-1 mb-2 bg-transparent"
        placeholder="Slide heading..."
      />

      {slide.subheading !== undefined && (
        <input
          type="text"
          value={slide.subheading || ""}
          onChange={(e) => onUpdate({ subheading: e.target.value })}
          className="w-full text-sm text-gray-600 border-0 border-b border-transparent hover:border-gray-200 focus:border-blue-500 focus:ring-0 px-0 py-1 mb-2 bg-transparent"
          placeholder="Subtitle..."
        />
      )}

      {slide.bullets && (
        <div className="space-y-1 mt-2">
          {slide.bullets.map((bullet, i) => (
            <div key={i} className="flex items-start gap-2">
              <span className="text-blue-500 mt-2 text-xs">&#9679;</span>
              <input
                type="text"
                value={bullet}
                onChange={(e) => {
                  const newBullets = [...slide.bullets!];
                  newBullets[i] = e.target.value;
                  onUpdate({ bullets: newBullets });
                }}
                className="flex-1 text-sm text-gray-700 border-0 border-b border-transparent hover:border-gray-200 focus:border-blue-500 focus:ring-0 px-0 py-1 bg-transparent"
              />
              <button
                onClick={() => {
                  const newBullets = slide.bullets!.filter((_, j) => j !== i);
                  onUpdate({ bullets: newBullets });
                }}
                className="text-gray-300 hover:text-red-500 text-xs mt-1"
              >
                x
              </button>
            </div>
          ))}
          <button
            onClick={() =>
              onUpdate({ bullets: [...(slide.bullets || []), ""] })
            }
            className="text-xs text-blue-600 hover:text-blue-800 mt-1"
          >
            + Add bullet
          </button>
        </div>
      )}

      {slide.quote !== undefined && (
        <textarea
          value={slide.quote || ""}
          onChange={(e) => onUpdate({ quote: e.target.value })}
          rows={2}
          className="w-full text-sm italic text-gray-700 border border-gray-200 rounded px-3 py-2 mt-2"
          placeholder="Quote text..."
        />
      )}

      {slide.attribution !== undefined && (
        <input
          type="text"
          value={slide.attribution || ""}
          onChange={(e) => onUpdate({ attribution: e.target.value })}
          className="w-full text-sm text-gray-500 border-0 border-b border-transparent hover:border-gray-200 focus:border-blue-500 focus:ring-0 px-0 py-1 bg-transparent"
          placeholder="Attribution..."
        />
      )}

      <div className="mt-3">
        <textarea
          value={slide.notes || ""}
          onChange={(e) => onUpdate({ notes: e.target.value })}
          rows={2}
          className="w-full text-xs text-gray-400 border border-dashed border-gray-200 rounded px-3 py-2"
          placeholder="Speaker notes (optional)..."
        />
      </div>

      {showRefine && (
        <div className="mt-3 p-3 bg-blue-50 rounded-lg">
          <div className="flex gap-2">
            <input
              type="text"
              value={refineInstruction}
              onChange={(e) => setRefineInstruction(e.target.value)}
              placeholder="e.g., make it more concise, add statistics, change tone..."
              className="flex-1 text-sm border border-blue-200 rounded px-3 py-1.5"
            />
            <Button
              size="sm"
              isLoading={isRefining}
              onClick={() => {
                onRefine(refineInstruction);
                setRefineInstruction("");
                setShowRefine(false);
              }}
              disabled={!refineInstruction.trim()}
            >
              Refine
            </Button>
          </div>
        </div>
      )}
    </div>
  );
}

export default function EditPage() {
  const router = useRouter();
  const store = usePresentationStore();
  const [refiningId, setRefiningId] = useState<number | null>(null);

  if (!store.slides.length) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-600 mb-4">No slides to edit yet.</p>
          <Button onClick={() => router.push("/create")}>
            Start Over
          </Button>
        </div>
      </div>
    );
  }

  const handleRefine = async (slideId: number, instruction: string) => {
    const slide = store.slides.find((s) => s.id === slideId);
    if (!slide) return;
    setRefiningId(slideId);
    try {
      const refined = await refineSlide({
        slide,
        instruction,
        tone: store.metadata.tone,
      });
      store.updateSlide(slideId, refined);
    } catch (err) {
      console.error("Refine failed:", err);
    } finally {
      setRefiningId(null);
    }
  };

  return (
    <div className="min-h-screen">
      <div className="max-w-3xl mx-auto px-4 py-8">
        <StepIndicator current="edit" />

        <div className="mt-4 mb-6">
          <input
            type="text"
            value={store.title}
            onChange={(e) => store.setTitle(e.target.value)}
            className="text-2xl font-bold text-gray-900 border-0 border-b-2 border-transparent hover:border-gray-200 focus:border-blue-500 focus:ring-0 px-0 py-2 w-full bg-transparent"
            placeholder="Presentation Title"
          />
        </div>

        <div className="space-y-4">
          {store.slides.map((slide) => (
            <SlideCard
              key={slide.id}
              slide={slide}
              onUpdate={(updates) => store.updateSlide(slide.id, updates)}
              onDelete={() => store.removeSlide(slide.id)}
              onAddAfter={() => store.addSlide(slide.id)}
              onRefine={(instruction) => handleRefine(slide.id, instruction)}
              isRefining={refiningId === slide.id}
            />
          ))}
        </div>

        <div className="flex justify-between mt-8">
          <Button variant="secondary" onClick={() => router.push("/create")}>
            Back
          </Button>
          <Button onClick={() => {
            store.setStep("export");
            router.push("/create/export");
          }}>
            Continue to Export
          </Button>
        </div>
      </div>
    </div>
  );
}
