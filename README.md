# AD-HTC Analyzer

A comprehensive analysis tool for Air-Cooled Degree (AD) and Heat Transfer Calculation (HTC) cycles, featuring a modern React frontend with Material-UI and a Python Flask backend.

## 🆕 Frontend: Modern React App with Vite (NEW!)

**Now includes:** Vite + React 18 + TypeScript + Material-UI v5 + Emotion

### Quick Start

**Prerequisites:**
- Python 3.8+
- Node.js 18+ (LTS recommended) - [Download](https://nodejs.org/)

**1. Setup & Build Frontend**

Option A - Automated (Windows):
```powershell
.\setup-frontend.ps1    # PowerShell
# or
setup-frontend.bat      # Command Prompt
```

Option B - Manual:
```powershell
cd frontend
npm install
npm run build
```

**2. Run the Application**

```powershell
python run.py
```

Then open your browser and go to: **http://localhost:5000**

---

## 📚 Documentation

- **Quick Start**: `REACT_FRONTEND_READY.md` - Get running in 5 minutes
- **Frontend Setup**: `FRONTEND_SETUP.md` - Detailed setup and customization
- **Implementation**: `IMPLEMENTATION_SUMMARY.md` - What was created and configured
- **Quick Reference**: `SETUP_FRONTEND.md` - Commands at a glance

---

## 🏗️ Project Structure

```
ad-htc-analyzer/
├── frontend/                           # React + Vite frontend (NEW)
│   ├── src/                           # React source code
│   │   ├── App.tsx                    # Main component
│   │   ├── main.tsx                   # React entry point
│   │   └── ...components
│   ├── vite.config.ts                 # Build configuration
│   ├── package.json                   # Dependencies
│   └── ...config files
│
├── app/                               # Flask backend
│   ├── static/                        # Built React assets (auto-generated)
│   ├── templates/                     # Flask templates (auto-generated)
│   ├── models/                        # Calculation models
│   ├── routes.py                      # API endpoints
│   └── utils/                         # Utility functions
│
├── tests/                             # Test suite
├── run.py                             # Flask development server
├── requirements.txt                   # Python dependencies
└── README.md                          # This file
```

---

## 🚀 Development Workflow

### Local Development (with hot reload)

**Terminal 1 - Flask Backend:**
```powershell
python run.py
```
Backend runs on http://localhost:5000

**Terminal 2 - React Dev Server:**
```powershell
cd frontend
npm run dev
```
Frontend runs on http://localhost:5173 with hot module replacement

The React dev server automatically proxies API requests to your Flask backend.

### Production Build

```powershell
cd frontend
npm run build
```

This creates:
- JavaScript, CSS, and assets in `app/static/`
- HTML template in `app/templates/index.html`

Then run: `python run.py`

---

## 📦 Available Commands

### Frontend (from `frontend/` directory)

```bash
npm run dev          # Start dev server with hot reload
npm run build        # Build for production
npm run preview      # Preview production build
npm run lint         # Check code quality
```

### Backend

```bash
python run.py        # Start Flask development server
python -m pytest     # Run tests
```

---

## 🎨 Customization

### Change the Theme

Edit `frontend/src/App.tsx`:

```typescript
const theme = createTheme({
  palette: {
    primary: { main: '#your-color' },
    secondary: { main: '#your-color' },
  },
})
```

### Add Components

Create components in `frontend/src/components/` using Material-UI:

```typescript
import { Button, TextField, Card } from '@mui/material'
```

### API Integration

Call your Flask endpoints from React:

```typescript
const response = await fetch('/api/analyze', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(data)
})
```

---

## 🐳 Docker Deployment

### Build with Frontend Included

Use the multi-stage Dockerfile:

```powershell
docker build -f Dockerfile.multistage -t ad-htc-analyzer .
docker run -p 5000:5000 ad-htc-analyzer
```

Or use docker-compose:

```powershell
docker-compose up
```

---

## 🔧 Technology Stack

### Frontend
- **Vite** - Lightning-fast bundler
- **React 18** - UI library
- **TypeScript** - Type-safe JavaScript
- **Material-UI v5** - Component library
- **Emotion** - CSS-in-JS styling
- **MUI Icons** - Icon library

### Backend
- **Flask** - Python web framework
- **CoolProp** - Thermodynamic calculations
- **Matplotlib** - Chart generation
- **Numpy/Scipy** - Scientific computing

---

## 📋 API Endpoints

### `/` (GET)
Serves the React frontend

### `/api/analyze` (POST)
Run AD-HTC cycle analysis

**Request:**
```json
{
  "inlet_pressure": 100,
  "inlet_temperature": 500,
  ...other parameters
}
```

**Response:**
```json
{
  "success": true,
  "state_properties": [...],
  "hs_data": {...},
  "th_data": {...},
  ...
}
```

---

## 🧪 Testing

Run the test suite:

```powershell
python -m pytest tests/
```

Test specific file:
```powershell
python -m pytest tests/test_models.py -v
```

---

## ⚙️ Configuration

### Flask Configuration

Edit `config.py` for development/production settings.

### Frontend Configuration

Edit `frontend/vite.config.ts` to:
- Change build output paths
- Modify proxy settings
- Adjust dev server options

### Environment Variables

Create `.env` file:
```
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=your-secret-key
```

---

## 🆘 Troubleshooting

### Node.js Not Installed
Download from: https://nodejs.org/ (LTS)

Then verify:
```powershell
node --version
npm --version
```

### Port Already in Use
Change port in code or use:
```powershell
npm run dev -- --port 3000
```

### Build Fails
Clear and reinstall:
```powershell
cd frontend
rm -r node_modules package-lock.json
npm install
```

### API Requests Fail
Ensure Flask is running on http://localhost:5000

### Static Files 404
Make sure you ran `npm run build` from the `frontend/` directory

---

## 📖 Further Documentation

- `FRONTEND_SETUP.md` - In-depth frontend setup guide
- `REACT_FRONTEND_READY.md` - Integration and usage guide
- `IMPLEMENTATION_SUMMARY.md` - What was created and configured

### External Resources
- [Vite Documentation](https://vitejs.dev/)
- [React Documentation](https://react.dev/)
- [Material-UI Documentation](https://mui.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

---

## 🎯 Next Steps

1. **Install Node.js** if not already installed
2. **Run setup script** - `setup-frontend.ps1` or `setup-frontend.bat`
3. **Start development** - Run Flask and React dev servers
4. **Customize** - Edit theme, add components, integrate API
5. **Deploy** - Build frontend and deploy Flask app

---

## 📝 License

[Your License Here]

---

## ✨ Features

✅ Modern React frontend with Vite
✅ Material Design with Material-UI v5
✅ TypeScript for type safety
✅ Hot module replacement for development
✅ Automated build process
✅ Docker support (multi-stage build)
✅ RESTful API integration
✅ Thermodynamic cycle analysis
✅ Interactive charts and diagrams

---

**Built with ❤️ for thermodynamic analysis** 🔥
