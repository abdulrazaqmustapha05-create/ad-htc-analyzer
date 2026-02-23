# AD-HTC Analyzer - Frontend Integration Complete ✅

Your project now includes a modern **Vite + React + TypeScript** frontend with **Material-UI v5**, fully integrated with your Flask backend.

## Quick Start

### 1. Install Node.js (Required)

If you don't have Node.js installed:
- Download: https://nodejs.org/ (LTS version recommended)
- Verify: `node --version` and `npm --version`

### 2. Install Frontend Dependencies

```powershell
cd frontend
npm install
```

**What gets installed:**
- Vite (ultra-fast bundler)
- React 18
- TypeScript
- Material-UI v5 + Emotion (CSS-in-JS)
- MUI Icons
- Development tools (ESLint, etc.)

### 3. Build Frontend

```powershell
cd frontend
npm run build
```

This creates:
- `app/static/` - JavaScript, CSS, images, fonts
- `app/templates/index.html` - Flask template (replaces old one)

### 4. Run Your Application

```powershell
# Run Flask with the new React frontend
python run.py
```

Visit `http://localhost:5000` - you'll see the React app!

---

## Development Workflow

For local development with hot reload:

**Terminal 1 - Flask Backend:**
```powershell
python run.py
```

**Terminal 2 - React Dev Server:**
```powershell
cd frontend
npm run dev
```

- React app: http://localhost:5173
- Flask backend: http://localhost:5000
- Dev server proxies `/api` to Flask

---

## Project Structure

```
ad-htc-analyzer/
├── frontend/                          # React + Vite project (NEW)
│   ├── src/
│   │   ├── App.tsx                   # Main component
│   │   ├── App.css
│   │   ├── main.tsx                  # React entry point
│   │   └── index.css
│   ├── public/                       # Static assets
│   ├── index.html                    # Vite template
│   ├── vite.config.ts                # Vite configuration
│   ├── tsconfig.json                 # TypeScript config
│   ├── package.json                  # Dependencies
│   └── scripts/post-build.js         # Build script
│
├── app/                              # Flask app
│   ├── static/                       # Built React assets (auto-generated)
│   ├── templates/index.html          # React HTML (auto-generated)
│   ├── models/                       # Your models
│   ├── routes.py                     # API endpoints
│   └── utils/                        # Utilities
│
├── FRONTEND_SETUP.md                 # Detailed setup guide
└── README.md                         # This file
```

---

## Available npm Scripts

From the `frontend/` directory:

```bash
npm run dev          # Start development server with hot reload
npm run build        # Build for production
npm run preview      # Preview production build locally
npm run lint         # Check code quality with ESLint
```

---

## Key Features

✅ **Vite Configuration**
- Builds output to `app/static/` and `app/templates/`
- Dev server proxies `/api` requests to Flask
- Optimized for production with code splitting

✅ **Material-UI Integration**
- Pre-configured theme with Material Design
- Emotion CSS-in-JS library included
- MUI Icons for beautiful iconography
- CssBaseline for consistent styling

✅ **TypeScript**
- Strict mode enabled
- Full type safety for your components
- Better IDE support and autocomplete

✅ **Vite Dev Experience**
- Lightning-fast HMR (Hot Module Replacement)
- Instant server start
- Optimized build performance

---

## Updating Flask Configuration

The Flask app is already configured to serve the React frontend:

**`app/__init__.py`** - Updated to:
- Set correct static and template folders
- Serve static files from built React app
- Automatically configured

**`app/routes.py`** - Already has `/analyze` endpoint for your API

No additional Flask configuration needed!

---

## Next Steps

### 1. Customize the Theme

Edit `frontend/src/App.tsx`:

```typescript
const theme = createTheme({
  palette: {
    primary: {
      main: '#your-color',
    },
    secondary: {
      main: '#your-color',
    },
  },
})
```

### 2. Add Your Components

Create new components in `frontend/src/`:

```typescript
// frontend/src/components/AnalyzerForm.tsx
import { TextField, Button } from '@mui/material'

export function AnalyzerForm() {
  return (
    <>
      <TextField label="Input Value" />
      <Button variant="contained">Analyze</Button>
    </>
  )
}
```

### 3. API Integration

Call your Flask API from React:

```typescript
const response = await fetch('/api/analyze', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(params)
})
const data = await response.json()
```

### 4. Add More Material-UI Components

```typescript
import {
  Card, CardContent,
  Grid, Box,
  Typography, Paper,
  TextField, Button,
  Table, TableHead, TableBody, TableRow, TableCell,
  Chart, // and many more
} from '@mui/material'
```

See: https://mui.com/material-ui/

---

## Build & Deployment

### Local Testing

```powershell
cd frontend
npm run build
npm run preview  # Test the build locally
```

Then visit: http://localhost:4173

### Production

1. Build the frontend:
   ```powershell
   cd frontend
   npm run build
   ```

2. This creates optimized files in:
   - `app/static/` (all assets)
   - `app/templates/index.html` (Flask template)

3. Deploy your Flask app as usual:
   ```powershell
   python run.py
   ```

Flask automatically serves the React frontend!

---

## Troubleshooting

### "npm not found"
- Node.js not installed: Download from https://nodejs.org/
- PowerShell restart required after install

### "Port 5173 in use"
Vite will auto-use next available port, or specify:
```powershell
npm run dev -- --port 3000
```

### "Build fails with TypeScript errors"
Check TypeScript:
```powershell
npx tsc --noEmit
```

Fix linting issues:
```powershell
npm run lint
```

### "Assets 404 in production"
Make sure you ran `npm run build` from the `frontend/` directory.

### "API calls fail in production"
Ensure your Flask `/api/` routes are properly defined in `app/routes.py`.

---

## File Changes Summary

### Created:
- `frontend/` - Complete Vite React TypeScript project
- `FRONTEND_SETUP.md` - Detailed setup documentation

### Updated:
- `app/__init__.py` - Configured for React frontend
- `app/templates/index.html` - Will be auto-generated (don't edit directly)

---

## Documentation

- **Vite**: https://vitejs.dev/
- **React**: https://react.dev/
- **TypeScript**: https://www.typescriptlang.org/
- **Material-UI v5**: https://mui.com/
- **Emotion**: https://emotion.sh/

---

## Support

For detailed setup instructions, see `FRONTEND_SETUP.md`.

For issues:
1. Check `FRONTEND_SETUP.md` troubleshooting section
2. Verify Node.js is installed: `node --version`
3. Clear cache: `rm -r frontend/node_modules package-lock.json`
4. Reinstall: `npm install`

---

**Happy coding! 🚀**
