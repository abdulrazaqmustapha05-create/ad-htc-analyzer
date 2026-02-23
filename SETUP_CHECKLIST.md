# Setup Checklist: React Frontend Integration

Follow these steps to get your AD-HTC Analyzer running with the new React frontend.

## ✅ Prerequisites

- [ ] Windows, macOS, or Linux computer
- [ ] Python 3.8+ installed
- [ ] Node.js 18+ LTS installed ([Download](https://nodejs.org/))

**Verify Node.js:**
```powershell
node --version
npm --version
```

---

## ✅ Phase 1: Frontend Setup

### Option A: Automated (Recommended for Windows)

- [ ] Open PowerShell in the project root directory
- [ ] Run: `.\setup-frontend.ps1`
- [ ] Wait for installation and build to complete
- [ ] See success message ✨

**OR**

### Option B: Manual Setup

- [ ] Open terminal in project root
- [ ] Navigate to frontend: `cd frontend`
- [ ] Install dependencies: `npm install`
- [ ] Build: `npm run build`
- [ ] Return to root: `cd ..`

---

## ✅ Phase 2: Verify Build Output

After build completes, check these files exist:

- [ ] `app/static/` - Contains JavaScript and CSS files
- [ ] `app/templates/index.html` - Flask template (should exist)
- [ ] Check they're not empty (not a git issue)

---

## ✅ Phase 3: Run the Application

### Start Flask Backend

Open terminal and run:
```powershell
python run.py
```

- [ ] Flask starts successfully
- [ ] See message like: "Running on http://127.0.0.1:5000"

### Visit in Browser

- [ ] Open browser to: http://localhost:5000
- [ ] See React app with "AD-HTC Analyzer" title
- [ ] Material-UI components render correctly

---

## ✅ Phase 4: Test API Integration

In the browser (http://localhost:5000):

- [ ] Page loads without errors
- [ ] Material-UI components visible
- [ ] No console errors (check F12 Dev Tools)

---

## ✅ (Optional) Phase 5: Development Setup

For active frontend development:

### Terminal 1 - Backend (keep running):
```powershell
python run.py
```

### Terminal 2 - Frontend Dev Server:
```powershell
cd frontend
npm run dev
```

- [ ] React dev server starts on http://localhost:5173
- [ ] See HMR (Hot Module Replacement) enabled
- [ ] Flask backend still accessible
- [ ] Changes to React code refresh instantly

---

## ✅ Troubleshooting

### Issue: "npm not found" or "node not found"

**Solution:**
- [ ] Download Node.js from https://nodejs.org/ (LTS)
- [ ] Restart PowerShell/Terminal after install
- [ ] Verify: `node --version` and `npm --version`

### Issue: Port 5000 Already in Use

**Solution:**
- [ ] Check if another Flask instance is running
- [ ] Kill process on port 5000 or use different port
- [ ] Edit `run.py` to change port

### Issue: Build Failed / TypeScript Errors

**Solution:**
- [ ] Delete `frontend/node_modules` folder
- [ ] Delete `frontend/package-lock.json` file
- [ ] Run: `npm install` again
- [ ] Run: `npm run build` again

### Issue: Blank Page / 404 Errors in Browser

**Solution:**
- [ ] Verify `npm run build` completed successfully
- [ ] Check `app/static/` has files
- [ ] Check `app/templates/index.html` exists
- [ ] Restart Flask server

### Issue: React App Shows but API Calls Fail

**Solution:**
- [ ] Ensure Flask is running on http://localhost:5000
- [ ] Check Flask routes in `app/routes.py`
- [ ] Open browser DevTools (F12) → Network tab
- [ ] Check API request URL and response

---

## 📚 Documentation

Once setup is complete, read these for more info:

- [ ] `REACT_FRONTEND_READY.md` - Features and integration guide
- [ ] `FRONTEND_SETUP.md` - Detailed customization guide
- [ ] `IMPLEMENTATION_SUMMARY.md` - Technical details
- [ ] `README.md` - Overall project documentation

---

## 🎨 Customization (After Setup)

- [ ] Edit theme in `frontend/src/App.tsx`
- [ ] Add components in `frontend/src/components/`
- [ ] Modify API calls to your endpoints
- [ ] Update Material-UI imports as needed

See `FRONTEND_SETUP.md` for detailed examples.

---

## 🚀 Deployment

### Production Build

```powershell
cd frontend
npm run build
```

### Run in Production

```powershell
python run.py
```

(No separate frontend server needed)

### Docker Deployment

```powershell
docker build -f Dockerfile.multistage -t ad-htc-analyzer .
docker run -p 5000:5000 ad-htc-analyzer
```

---

## ✨ Success Indicators

You're all set when:

- ✅ Browser shows AD-HTC Analyzer page
- ✅ Material-UI components are visible
- ✅ No red errors in browser console
- ✅ Flask backend is running
- ✅ Can call `/api/analyze` endpoint successfully

---

## 📞 Getting Help

If you get stuck:

1. Check **Troubleshooting** section above
2. Read `FRONTEND_SETUP.md` for detailed info
3. Verify Node.js is installed: `node --version`
4. Check Flask is running: `python run.py`
5. Check browser console for errors (F12)

---

## 📝 Notes

- Build artifacts in `app/static/` and `app/templates/index.html` are auto-generated - don't edit directly
- Changes to React code in `frontend/src/` require rebuild: `npm run build`
- During dev with `npm run dev`, changes update instantly
- `.gitignore` already configured to ignore build artifacts

---

**You're ready! Follow the checklist above and you'll have a modern React frontend running with your Flask backend.** 🎉
