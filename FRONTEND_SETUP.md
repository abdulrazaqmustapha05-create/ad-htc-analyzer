# Frontend Setup Guide

This guide will help you set up the Vite React TypeScript frontend for the AD-HTC Analyzer.

## Prerequisites

- **Node.js** (v18 or higher) with npm
- PowerShell or your preferred terminal

## Installation Steps

### 1. Install Node.js (if not already installed)

Download and install from: https://nodejs.org/ (LTS version recommended)

Verify installation:
```bash
node --version
npm --version
```

### 2. Install Frontend Dependencies

Navigate to the frontend directory and install packages:

```bash
cd frontend
npm install
```

This will install:
- **Vite** - Lightning-fast build tool
- **React 18** - UI library
- **TypeScript** - Type-safe JavaScript
- **Material-UI v5** - Component library
- **Emotion** - CSS-in-JS library
- **MUI Icons** - Icon library

### 3. Development Server

Start the development server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:5173` with hot module replacement enabled.

The dev server is configured to proxy API calls to `http://localhost:5000` (your Flask backend).

### 4. Build for Production

Build the optimized production bundle:

```bash
npm run build
```

This will:
- Compile TypeScript to JavaScript
- Bundle and minify the React app
- Output to `../app/static/` (JavaScript, CSS, assets)
- Generate `index.html` in `../app/templates/` (Flask template)

### 5. Preview Production Build

Test the production build locally:

```bash
npm run preview
```

### 6. Lint Code

Check for code quality issues:

```bash
npm run lint
```

## Project Structure

```
frontend/
├── src/
│   ├── App.tsx           # Main App component
│   ├── App.css           # App styles
│   ├── main.tsx          # React entry point
│   ├── index.css         # Global styles
├── public/               # Static assets (favicon, etc.)
├── index.html            # HTML template
├── vite.config.ts        # Vite configuration
├── tsconfig.json         # TypeScript configuration
├── package.json          # Dependencies & scripts
└── .eslintrc.cjs         # ESLint configuration
```

## Integration with Flask Backend

### Running Both Servers Locally

**Terminal 1 - Flask Backend:**
```bash
cd ad-htc-analyzer
python run.py
```
The Flask app will be at `http://localhost:5000`

**Terminal 2 - React Development Server:**
```bash
cd frontend
npm run dev
```
The React app will be at `http://localhost:5173`

The React dev server automatically proxies `/api` requests to Flask.

### Production Deployment

1. Build the frontend:
   ```bash
   cd frontend
   npm run build
   ```

2. This creates:
   - `app/static/` - JavaScript, CSS, and other assets
   - `app/templates/index.html` - HTML template for Flask

3. Run Flask normally:
   ```bash
   python run.py
   ```

Flask will serve the React frontend from `http://localhost:5000`

## Customization

### Modifying the API Proxy

Edit `frontend/vite.config.ts`:
```typescript
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:5000',  // Change this
      changeOrigin: true
    }
  }
}
```

### Building Output Paths

The build output is configured in `frontend/vite.config.ts`:
- `outDir`: `../app/static/` (assets and JavaScript)
- Flask template: `../app/templates/index.html`

### Theme Customization

Edit `frontend/src/App.tsx` to customize Material-UI theme:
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

## Troubleshooting

### Port Already in Use

If port 5173 is already in use, Vite will automatically use the next available port.

To specify a custom port:
```bash
npm run dev -- --port 3000
```

### Node Modules Issues

Clear cache and reinstall:
```bash
rm -r node_modules package-lock.json
npm install
```

### Build Errors

Ensure TypeScript is correct:
```bash
npx tsc --noEmit
```

Check ESLint:
```bash
npm run lint
```

## Next Steps

1. Build the frontend: `npm run build`
2. Test with Flask backend
3. Customize the theme in `src/App.tsx`
4. Add your components to the `src/` directory
5. Import Material-UI components as needed

For Material-UI documentation: https://mui.com/
For Vite documentation: https://vitejs.dev/
For React documentation: https://react.dev/
