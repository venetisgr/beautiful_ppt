"use client";

import type { WizardStep } from "@/lib/types";

const steps: { key: WizardStep; label: string; number: number }[] = [
  { key: "input", label: "Input", number: 1 },
  { key: "edit", label: "Edit Slides", number: 2 },
  { key: "export", label: "Export", number: 3 },
];

export function StepIndicator({ current }: { current: WizardStep }) {
  const currentIdx = steps.findIndex((s) => s.key === current);

  return (
    <div className="flex items-center justify-center gap-2 py-6">
      {steps.map((step, i) => (
        <div key={step.key} className="flex items-center">
          <div
            className={`flex items-center justify-center w-8 h-8 rounded-full text-sm font-semibold transition-colors ${
              i <= currentIdx
                ? "bg-blue-600 text-white"
                : "bg-gray-200 text-gray-500"
            }`}
          >
            {step.number}
          </div>
          <span
            className={`ml-2 text-sm font-medium ${
              i <= currentIdx ? "text-gray-900" : "text-gray-400"
            }`}
          >
            {step.label}
          </span>
          {i < steps.length - 1 && (
            <div
              className={`w-12 h-0.5 mx-3 ${
                i < currentIdx ? "bg-blue-600" : "bg-gray-200"
              }`}
            />
          )}
        </div>
      ))}
    </div>
  );
}
