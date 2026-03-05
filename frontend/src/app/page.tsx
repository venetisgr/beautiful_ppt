import Link from "next/link";

export default function Home() {
  return (
    <main className="flex flex-col items-center justify-center min-h-screen p-8">
      <div className="max-w-2xl text-center">
        <h1 className="text-5xl font-bold text-gray-900 mb-4">
          Beautiful PPT
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Transform your ideas into stunning presentations in minutes.
          AI-powered content generation with professional templates.
        </p>
        <div className="flex gap-4 justify-center">
          <Link
            href="/create"
            className="inline-flex items-center px-6 py-3 bg-blue-600 text-white rounded-lg text-lg font-medium hover:bg-blue-700 transition-colors"
          >
            Create Presentation
          </Link>
        </div>
        <div className="mt-16 grid grid-cols-3 gap-8 text-left">
          <div>
            <div className="text-2xl font-bold text-blue-600 mb-2">1</div>
            <h3 className="font-semibold text-gray-900 mb-1">Describe Your Idea</h3>
            <p className="text-sm text-gray-600">
              Enter your raw notes or upload an existing PowerPoint. Our AI asks smart questions to understand your vision.
            </p>
          </div>
          <div>
            <div className="text-2xl font-bold text-blue-600 mb-2">2</div>
            <h3 className="font-semibold text-gray-900 mb-1">Refine Content</h3>
            <p className="text-sm text-gray-600">
              Review and edit AI-generated slides in a visual editor. Rephrase, expand, or condense with one click.
            </p>
          </div>
          <div>
            <div className="text-2xl font-bold text-blue-600 mb-2">3</div>
            <h3 className="font-semibold text-gray-900 mb-1">Choose Style & Export</h3>
            <p className="text-sm text-gray-600">
              Pick a theme and download as PowerPoint or interactive web presentation.
            </p>
          </div>
        </div>
      </div>
    </main>
  );
}
