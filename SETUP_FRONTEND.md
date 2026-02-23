# Setup Frontend

This script helps you set up the React frontend for the AD-HTC Analyzer.

## Quick Start

### Windows (PowerShell)

```powershell
# 1. Check if Node.js is installed
node --version
npm --version

# 2. Install dependencies
cd frontend
npm install

# 3. Run development server (optional - for local development)
npm run dev

# 4. Build for production
npm run build
```

### macOS / Linux

```bash
# 1. Check if Node.js is installed
node --version
npm --version

# 2. Install dependencies
cd frontend
npm install

# 3. Run development server (optional - for local development)
npm run dev

# 4. Build for production
npm run build
```

## What's Included

- ✅ Vite (lightning-fast bundler)
- ✅ React 18
- ✅ TypeScript
- ✅ Material-UI v5 with Emotion
- ✅ MUI Icons
- ✅ ESLint configuration
- ✅ Configured to build to `app/static/` and `app/templates/`

## Development Workflow

```powershell
# Terminal 1: Flask Backend
python run.py

# Terminal 2: React Frontend
cd frontend
npm run dev
```

Then visit `http://localhost:5173` for the React app.

## Production Build

```powershell
cd frontend
npm run build
```

This creates:
- `app/static/` - Built React assets
- `app/templates/index.html` - Updated Flask template

## Need Node.js?

Download from: https://nodejs.org/ (LTS recommended)

See `FRONTEND_SETUP.md` for detailed documentation.
