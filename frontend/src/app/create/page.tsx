"use client";

import { useState, useCallback } from "react";
import { useRouter } from "next/navigation";
import { usePresentationStore } from "@/stores/presentation";
import { getClarifyingQuestions, generateOutline, uploadPptx } from "@/lib/api";
import { StepIndicator } from "@/components/wizard/StepIndicator";
import { Button } from "@/components/ui/Button";
import type { ClarifyQuestion } from "@/lib/types";

type Phase = "input" | "questions" | "generating";

export default function CreatePage() {
  const router = useRouter();
  const store = usePresentationStore();
  const [phase, setPhase] = useState<Phase>("input");
  const [questions, setQuestions] = useState<ClarifyQuestion[]>([]);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [tone, setTone] = useState("professional");
  const [maxSlides, setMaxSlides] = useState(12);
  const [audience, setAudience] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleFileUpload = useCallback(
    async (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0];
      if (!file) return;
      setLoading(true);
      setError(null);
      try {
        const result = await uploadPptx(file);
        store.setTitle(result.title);
        store.setSlides(result.slides);
        store.setStep("edit");
        router.push("/create/edit");
      } catch (err) {
        setError(err instanceof Error ? err.message : "Upload failed");
      } finally {
        setLoading(false);
      }
    },
    [router, store]
  );

  const handleGetQuestions = async () => {
    if (!store.rawInput.trim()) return;
    setLoading(true);
    setError(null);
    try {
      const qs = await getClarifyingQuestions(store.rawInput);
      setQuestions(qs);
      setPhase("questions");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to get questions");
    } finally {
      setLoading(false);
    }
  };

  const handleGenerate = async () => {
    setLoading(true);
    setError(null);
    setPhase("generating");
    try {
      const result = await generateOutline({
        raw_input: store.rawInput,
        tone,
        max_slides: maxSlides,
        audience,
        additional_context: answers,
      });
      store.setTitle(result.title);
      store.setSlides(result.slides);
      store.setMetadata({ tone, max_slides: maxSlides, audience });
      store.setStep("edit");
      router.push("/create/edit");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to generate");
      setPhase("questions");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen">
      <div className="max-w-3xl mx-auto px-4 py-8">
        <StepIndicator current="input" />

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-8 mt-4">
          <h1 className="text-2xl font-bold text-gray-900 mb-6">
            Create Your Presentation
          </h1>

          {error && (
            <div className="mb-4 p-3 bg-red-50 text-red-700 rounded-lg text-sm">
              {error}
            </div>
          )}

          {phase === "input" && (
            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Describe your presentation idea
                </label>
                <textarea
                  value={store.rawInput}
                  onChange={(e) => store.setRawInput(e.target.value)}
                  rows={6}
                  className="w-full rounded-lg border border-gray-300 px-4 py-3 text-gray-900 placeholder-gray-400 focus:border-blue-500 focus:ring-2 focus:ring-blue-200 transition-colors"
                  placeholder="Enter your raw idea, notes, key points, or paste existing content here..."
                />
              </div>

              <div className="grid grid-cols-3 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Tone
                  </label>
                  <select
                    value={tone}
                    onChange={(e) => setTone(e.target.value)}
                    className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900"
                  >
                    <option value="professional">Professional</option>
                    <option value="educational">Educational</option>
                    <option value="casual">Casual</option>
                    <option value="creative">Creative</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Max Slides
                  </label>
                  <input
                    type="number"
                    min={3}
                    max={30}
                    value={maxSlides}
                    onChange={(e) => setMaxSlides(Number(e.target.value))}
                    className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Audience
                  </label>
                  <input
                    type="text"
                    value={audience}
                    onChange={(e) => setAudience(e.target.value)}
                    placeholder="e.g., investors, students"
                    className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900 placeholder-gray-400"
                  />
                </div>
              </div>

              <div className="flex items-center gap-4">
                <Button
                  onClick={handleGetQuestions}
                  isLoading={loading}
                  disabled={!store.rawInput.trim()}
                >
                  Continue
                </Button>
                <span className="text-gray-400 text-sm">or</span>
                <label className="cursor-pointer inline-flex items-center px-4 py-2 bg-gray-100 text-gray-700 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors border border-gray-300">
                  Upload .pptx
                  <input
                    type="file"
                    accept=".pptx"
                    onChange={handleFileUpload}
                    className="hidden"
                  />
                </label>
              </div>
            </div>
          )}

          {phase === "questions" && (
            <div className="space-y-6">
              <p className="text-sm text-gray-600">
                Answer these questions to help us create the best presentation
                for you. You can skip any question.
              </p>
              {questions.map((q, i) => (
                <div key={i}>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    {q.question}
                  </label>
                  {q.type === "select" && q.options ? (
                    <select
                      value={answers[q.question] || ""}
                      onChange={(e) =>
                        setAnswers((a) => ({
                          ...a,
                          [q.question]: e.target.value,
                        }))
                      }
                      className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900"
                    >
                      <option value="">Select...</option>
                      {q.options.map((opt) => (
                        <option key={opt} value={opt}>
                          {opt}
                        </option>
                      ))}
                    </select>
                  ) : q.type === "number" ? (
                    <input
                      type="number"
                      value={answers[q.question] || ""}
                      onChange={(e) =>
                        setAnswers((a) => ({
                          ...a,
                          [q.question]: e.target.value,
                        }))
                      }
                      className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900"
                    />
                  ) : (
                    <textarea
                      value={answers[q.question] || ""}
                      onChange={(e) =>
                        setAnswers((a) => ({
                          ...a,
                          [q.question]: e.target.value,
                        }))
                      }
                      rows={2}
                      className="w-full rounded-lg border border-gray-300 px-3 py-2 text-gray-900"
                    />
                  )}
                </div>
              ))}
              <div className="flex gap-3">
                <Button onClick={handleGenerate} isLoading={loading}>
                  Generate Slides
                </Button>
                <Button
                  variant="ghost"
                  onClick={() => setPhase("input")}
                >
                  Back
                </Button>
              </div>
            </div>
          )}

          {phase === "generating" && (
            <div className="flex flex-col items-center py-12">
              <svg
                className="animate-spin h-10 w-10 text-blue-600 mb-4"
                fill="none"
                viewBox="0 0 24 24"
              >
                <circle
                  className="opacity-25"
                  cx="12"
                  cy="12"
                  r="10"
                  stroke="currentColor"
                  strokeWidth="4"
                />
                <path
                  className="opacity-75"
                  fill="currentColor"
                  d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
                />
              </svg>
              <p className="text-gray-600">
                Generating your presentation outline...
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
