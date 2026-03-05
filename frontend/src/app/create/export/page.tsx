"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { usePresentationStore } from "@/stores/presentation";
import { exportPptx, exportHtml } from "@/lib/api";
import { StepIndicator } from "@/components/wizard/StepIndicator";
import { Button } from "@/components/ui/Button";

const themes = [
  {
    id: "corporate-blue",
    name: "Corporate Blue",
    description: "Clean, professional design with blue tones",
    colors: ["#1a365d", "#2e86c1", "#ffffff"],
  },
];

function downloadBlob(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

export default function ExportPage() {
  const router = useRouter();
  const store = usePresentationStore();
  const [exporting, setExporting] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState<string[]>([]);

  if (!store.slides.length) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-600 mb-4">No slides to export.</p>
          <Button onClick={() => router.push("/create")}>Start Over</Button>
        </div>
      </div>
    );
  }

  const handleExport = async (format: "pptx" | "html") => {
    setExporting(format);
    setError(null);
    try {
      const params = {
        slides: store.slides,
        title: store.title,
        theme_id: store.selectedTheme,
      };

      if (format === "pptx") {
        const blob = await exportPptx(params);
        downloadBlob(blob, `${store.title.replace(/\s+/g, "_")}.pptx`);
      } else {
        const blob = await exportHtml(params);
        // Open in new tab for preview
        const url = URL.createObjectURL(blob);
        window.open(url, "_blank");
        // Also offer download
        downloadBlob(blob, `${store.title.replace(/\s+/g, "_")}.html`);
      }
      setDone((d) => [...d, format]);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : `Failed to export ${format}`
      );
    } finally {
      setExporting(null);
    }
  };

  return (
    <div className="min-h-screen">
      <div className="max-w-3xl mx-auto px-4 py-8">
        <StepIndicator current="export" />

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-8 mt-4">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">
            Choose Theme & Export
          </h1>
          <p className="text-gray-600 mb-6">
            Select a visual theme, then export as PowerPoint or web
            presentation.
          </p>

          {error && (
            <div className="mb-4 p-3 bg-red-50 text-red-700 rounded-lg text-sm">
              {error}
            </div>
          )}

          {/* Theme Selection */}
          <div className="mb-8">
            <h2 className="text-sm font-semibold text-gray-700 mb-3 uppercase tracking-wider">
              Theme
            </h2>
            <div className="grid grid-cols-2 gap-4">
              {themes.map((theme) => (
                <button
                  key={theme.id}
                  onClick={() => store.setSelectedTheme(theme.id)}
                  className={`p-4 rounded-lg border-2 text-left transition-colors ${
                    store.selectedTheme === theme.id
                      ? "border-blue-600 bg-blue-50"
                      : "border-gray-200 hover:border-gray-300"
                  }`}
                >
                  <div className="flex gap-1 mb-2">
                    {theme.colors.map((color, i) => (
                      <div
                        key={i}
                        className="w-6 h-6 rounded-full border border-gray-200"
                        style={{ backgroundColor: color }}
                      />
                    ))}
                  </div>
                  <div className="font-medium text-gray-900 text-sm">
                    {theme.name}
                  </div>
                  <div className="text-xs text-gray-500">
                    {theme.description}
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Export Options */}
          <div>
            <h2 className="text-sm font-semibold text-gray-700 mb-3 uppercase tracking-wider">
              Export Format
            </h2>
            <div className="grid grid-cols-2 gap-4">
              <div className="border border-gray-200 rounded-lg p-5">
                <h3 className="font-semibold text-gray-900 mb-1">
                  PowerPoint (.pptx)
                </h3>
                <p className="text-sm text-gray-500 mb-4">
                  Download as a PowerPoint file. Open in PowerPoint, Google
                  Slides, or Keynote.
                </p>
                <Button
                  onClick={() => handleExport("pptx")}
                  isLoading={exporting === "pptx"}
                  disabled={exporting !== null}
                  variant={done.includes("pptx") ? "secondary" : "primary"}
                >
                  {done.includes("pptx")
                    ? "Downloaded!"
                    : "Download .pptx"}
                </Button>
              </div>
              <div className="border border-gray-200 rounded-lg p-5">
                <h3 className="font-semibold text-gray-900 mb-1">
                  Web Presentation
                </h3>
                <p className="text-sm text-gray-500 mb-4">
                  Interactive HTML with animations, keyboard navigation, and
                  touch support.
                </p>
                <Button
                  onClick={() => handleExport("html")}
                  isLoading={exporting === "html"}
                  disabled={exporting !== null}
                  variant={done.includes("html") ? "secondary" : "primary"}
                >
                  {done.includes("html")
                    ? "Generated!"
                    : "Preview & Download"}
                </Button>
              </div>
            </div>
          </div>

          <div className="flex justify-between mt-8 pt-6 border-t border-gray-200">
            <Button
              variant="secondary"
              onClick={() => router.push("/create/edit")}
            >
              Back to Editor
            </Button>
            <Button variant="ghost" onClick={() => {
              store.reset();
              router.push("/");
            }}>
              Start New
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
