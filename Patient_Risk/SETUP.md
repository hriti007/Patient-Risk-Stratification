# NeuroRisk AI - Quick Setup Guide

## 🚀 Quick Start (5 Minutes)

Follow these steps to get the application running:

### Step 1: Backend Setup

```bash
# Open terminal in Patient_Risk directory
cd backend

# Create virtual environment
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start Flask server
python app.py
```

✅ You should see: **Running on http://127.0.0.1:5000**

---

### Step 2: Frontend Setup

**Open a NEW terminal** (keep backend running):

```bash
# Navigate to frontend
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

✅ You should see: **Local: http://localhost:5173**

---

### Step 3: Access Application

Open your browser:
```
http://localhost:5173
```

Click **"Try Demo"** to start using the dashboard!

---

## 🎯 What to Do Next

1. **Landing Page** → Click "Try Demo"
2. **Dashboard** → Select a test (Alzheimer or Diabetes)
3. **Run Test** → Fill form and submit
4. **View Results** → See risk score and analysis
5. **Profile** → Check test history and trends

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError: No module named 'flask'`
```bash
# Make sure virtual environment is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall
pip install -r requirements.txt
```

**Problem:** Port 5000 already in use
```bash
# Edit backend/app.py, change port:
app.run(port=5001)  # Use 5001 instead

# Then update frontend/.env:
VITE_API_URL=http://localhost:5001/api
```

### Frontend Issues

**Problem:** `npm install` fails
```bash
# Clear cache and retry
npm cache clean --force
npm install
```

**Problem:** Port 5173 already in use
```bash
# Vite will automatically use next available port
# Or specify custom port:
npm run dev -- --port 3000
```

**Problem:** Can't connect to backend
- Ensure backend is running on port 5000
- Check `.env` file has correct API URL
- Restart both servers

---

## 📊 Test the API Directly

Using curl or Postman:

```bash
# Health check
curl http://localhost:5000/api/health

# Test prediction
curl -X POST http://localhost:5000/api/predict/diabetes \
  -H "Content-Type: application/json" \
  -d '{
    "age": 45,
    "bmi": 28.5,
    "glucose": 120,
    "blood_pressure": 80
  }'
```

---

## 🎨 Development Mode Features

- **Hot Reload** - Changes auto-refresh
- **Error Overlay** - Development errors shown in browser
- **React DevTools** - Install browser extension
- **API Logging** - Check terminal for API calls

---

## 📦 Production Build

```bash
# Frontend production build
cd frontend
npm run build

# Output in frontend/dist/

# Preview production build
npm run preview
```

---

## 🔧 Environment Variables

### Backend (.env)
```
FLASK_APP=app.py
FLASK_DEBUG=True
SECRET_KEY=your-secret-key
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:5000/api
```

---

## ✅ Verification Checklist

- [ ] Python virtual environment activated
- [ ] Backend running on port 5000
- [ ] Frontend running on port 5173
- [ ] Browser opens http://localhost:5173
- [ ] No console errors
- [ ] API health check returns success
- [ ] Can navigate between pages
- [ ] Test forms submit successfully
- [ ] Results display correctly
- [ ] History page shows data

---

## 🎓 Next Steps

1. **Explore the code** - Check `/backend` and `/frontend/src`
2. **Customize** - Update colors, branding, text
3. **Add features** - Extend functionality
4. **Deploy** - Prepare for production
5. **Integrate real ML** - Replace mock models

---

## 📚 Additional Resources

- [React Documentation](https://react.dev)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Tailwind CSS](https://tailwindcss.com)
- [Framer Motion](https://www.framer.com/motion)

---

## 💡 Tips

1. **Keep both terminals open** - One for backend, one for frontend
2. **Check network tab** - Debug API calls in browser DevTools
3. **Read error messages** - They usually tell you what's wrong
4. **Use React DevTools** - Inspect component state
5. **Check database** - SQLite file at `backend/neurorisk.db`

---

## 🎉 You're All Set!

The application should now be running smoothly. Enjoy exploring NeuroRisk AI!

For detailed documentation, see [README.md](README.md)
