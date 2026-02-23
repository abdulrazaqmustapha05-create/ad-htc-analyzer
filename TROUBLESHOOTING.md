# Troubleshooting Guide

Quick solutions to common issues when setting up the React frontend.

## Installation Issues

### ❌ "npm: The term 'npm' is not recognized"

**Cause:** Node.js not installed or PowerShell cache needs refresh

**Solution:**
1. Download Node.js from https://nodejs.org/ (LTS version)
2. Install it
3. Close and reopen PowerShell
4. Verify: `node --version` and `npm --version`

---

### ❌ "npm ERR! code ERESOLVE, unable to resolve dependency tree"

**Cause:** Conflicting package versions

**Solution:**
```powershell
cd frontend
rm -r node_modules package-lock.json
npm install --legacy-peer-deps
```

---

### ❌ "Permission denied: './setup-frontend.ps1'"

**Cause:** PowerShell execution policy restricts scripts

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup-frontend.ps1
```

---

## Build Issues

### ❌ "npm ERR! command failed"

**Cause:** Build or dependencies failed

**Solution:**
```powershell
cd frontend
npm run build -- --verbose  # See detailed output
npm run lint                 # Check code quality
npx tsc --noEmit            # Check TypeScript
```

---

### ❌ "Cannot find module '@mui/material'"

**Cause:** Dependencies not installed or incomplete install

**Solution:**
```powershell
cd frontend
npm install
npm run build
```

---

### ❌ "TypeScript error: Cannot find type definition"

**Cause:** Type packages missing

**Solution:**
```powershell
cd frontend
npm install --save-dev @types/react @types/react-dom
npm run build
```

---

## Runtime Issues

### ❌ Blank page in browser, "Failed to load module script"

**Cause:** Frontend not built or wrong output path

**Solution:**
1. Verify build completed: Check if `app/static/` has `.js` files
2. Rebuild: `cd frontend` → `npm run build`
3. Restart Flask: `python run.py`
4. Clear browser cache: `Ctrl+Shift+Delete`

---

### ❌ "Cannot GET /" or "404 Not Found"

**Cause:** index.html not in correct location

**Solution:**
```powershell
# Check these exist:
# 1. app/templates/index.html - should have React HTML
# 2. app/static/ - should have main.js and other files

cd frontend
npm run build
# Verify files appear in correct places
```

---

### ❌ "DevTools failed to load source map"

**Cause:** Source maps not generated (development warning, not critical)

**Solution:**
```powershell
cd frontend
npm run build
```

Development warnings can be ignored; production works fine.

---

### ❌ "Cannot read properties of undefined"

**Cause:** React component importing failed or Material-UI not initialized

**Solution:**
1. Check browser console (F12) for detailed error
2. Verify imports in `App.tsx`:
   ```typescript
   import { CssBaseline } from '@mui/material'
   ```
3. Ensure `CssBaseline` is rendered:
   ```typescript
   <CssBaseline />
   ```

---

## API/Backend Issues

### ❌ "Failed to fetch /api/analyze" or 404

**Cause:** Flask backend not running or route not defined

**Solution:**
1. Start Flask: `python run.py`
2. Verify it says "Running on http://127.0.0.1:5000"
3. Check `app/routes.py` has `/api/analyze` endpoint
4. In browser, try visiting: http://localhost:5000/api/analyze (should fail, but shows connection works)

---

### ❌ "CORS error: Cross-Origin Request Blocked"

**Cause:** Development setup trying to call API from wrong origin

**Solution (Development Only):**

The dev server already proxies API calls. Make sure to:
1. Run React dev server: `npm run dev` from `frontend/`
2. Run Flask backend: `python run.py`
3. Visit: http://localhost:5173 (NOT localhost:5000)
4. Dev server proxies `/api` to Flask

Or use production build instead:
```powershell
cd frontend
npm run build
python run.py
# Visit http://localhost:5000
```

---

## Port Issues

### ❌ "Address already in use" or "Port 5000 already in use"

**Cause:** Flask or another app already using the port

**Solution:**

Find and kill process on port 5000:
```powershell
# Find process using port 5000
Get-NetTCPConnection -LocalPort 5000

# Kill by process ID (example: 1234)
Stop-Process -Id 1234 -Force

# Or change port in run.py
# app.run(debug=True, port=5001)
```

---

### ❌ "Vite port 5173 not available"

**Cause:** Another app using port 5173

**Solution:**

Specify different port:
```powershell
cd frontend
npm run dev -- --port 3000
```

Then visit: http://localhost:3000

---

## File Issues

### ❌ "Cannot find file 'app/static/main.js'"

**Cause:** Frontend hasn't been built

**Solution:**
```powershell
cd frontend
npm install
npm run build
ls ../app/static/  # Verify files exist
```

---

### ❌ ".gitignore issues - node_modules being committed"

**Cause:** `.gitignore` not properly updated

**Solution:**
```powershell
# Clean up
git rm -r --cached node_modules
git rm -r --cached frontend/node_modules
git rm -r --cached app/static
git rm --cached app/templates/index.html

# Verify
git status
```

---

### ❌ "Old index.html not being replaced"

**Cause:** Post-build script didn't run or file locked

**Solution:**
```powershell
cd frontend
rm ../app/templates/index.html
npm run build
# Verify new index.html created
ls ../app/templates/index.html
```

---

## Performance Issues

### ❌ "Dev server is slow"

**Solution:**
1. Close browser DevTools if open (reduces overhead)
2. Restart dev server: `npm run dev`
3. Try different port: `npm run dev -- --port 3000`

---

### ❌ "Build takes forever"

**Cause:** First build can be slow, subsequent builds use cache

**Solution:**
1. First build (1-2 minutes): Normal
2. Clear cache if issues: `rm -r frontend/dist node_modules`
3. Check disk space (need ~1GB)

---

## VS Code Issues

### ❌ "TypeScript errors in VS Code but build succeeds"

**Cause:** VS Code not recognizing workspace config

**Solution:**
1. Open workspace: `File` → `Open Workspace from File` → `ad-htc-analyzer.code-workspace`
2. Reload window: `Ctrl+Shift+P` → "Developer: Reload Window"
3. TypeScript should now work correctly

---

### ❌ "ESLint showing false errors"

**Cause:** Extension not properly configured

**Solution:**
1. Install ESLint extension if not present
2. Open `frontend/` folder as separate workspace
3. Restart VS Code

---

## Still Stuck?

### Debug Checklist

- [ ] `node --version` works and shows v18+
- [ ] `npm --version` works
- [ ] `cd frontend && npm install` completes without errors
- [ ] `npm run build` completes without errors
- [ ] `app/static/` folder exists with files
- [ ] `app/templates/index.html` exists
- [ ] `python run.py` starts without errors
- [ ] Flask shows "Running on http://127.0.0.1:5000"
- [ ] Browser shows React app (not blank page)
- [ ] Browser console (F12) has no red errors

### Get Detailed Logs

```powershell
# Verbose npm build
cd frontend
npm run build -- --verbose

# Verbose Flask
set FLASK_ENV=development
python -u run.py  # Unbuffered output
```

### Nuclear Option (Start Fresh)

```powershell
# Delete everything and reinstall
cd frontend
rm -r node_modules dist package-lock.json
npm install
npm run build
cd ..
python run.py
```

---

## Quick Reference

| Issue | Command |
|-------|---------|
| npm not found | Install Node.js from nodejs.org |
| Dependencies missing | `npm install` |
| Build fails | `npm run build -- --verbose` |
| TypeScript errors | `npx tsc --noEmit` |
| Linting issues | `npm run lint` |
| Port in use | `npm run dev -- --port 3000` |
| Clear cache | `rm -r node_modules` |
| Start over | Delete `frontend/node_modules` and `rm package-lock.json`, then `npm install` |

---

## Getting More Help

1. **Documentation**: Read `FRONTEND_SETUP.md`
2. **Project Docs**: Check `SETUP_CHECKLIST.md`
3. **Technical Details**: See `IMPLEMENTATION_SUMMARY.md`
4. **External Help**:
   - [Vite Issues](https://github.com/vitejs/vite/issues)
   - [React Docs](https://react.dev/)
   - [Material-UI Docs](https://mui.com/)

---

**Most issues are resolved by:** Delete `node_modules`, run `npm install`, then `npm run build` 🔄
