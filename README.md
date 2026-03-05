# Beautiful PPT

AI-powered presentation builder. Transform raw ideas into stunning PowerPoint and web presentations.

## Architecture

- **Frontend**: Next.js + React + TypeScript + Tailwind CSS (Vercel)
- **Backend**: FastAPI + Python (Railway)
- **AI**: Claude API (Anthropic)
- **Database/Auth/Storage**: Supabase

## Getting Started

### Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # Fill in your API keys
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
cp .env.local.example .env.local  # Set NEXT_PUBLIC_API_URL
npm run dev
```

## Environment Variables

See `.env.example` for required variables.
