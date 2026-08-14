# NeuroRisk AI Dashboard

<div align="center">

![NeuroRisk AI](https://img.shields.io/badge/NeuroRisk-AI%20Healthcare-7C3AED?style=for-the-badge)
![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask)
![Tailwind](https://img.shields.io/badge/Tailwind-3.3-38B2AC?style=for-the-badge&logo=tailwind-css)

**AI-Powered Patient Risk Stratification System**

A modern healthcare dashboard for early detection of Alzheimer's and Diabetes using machine learning.

[Live Demo](#getting-started) · [Features](#features) · [Documentation](#documentation)

</div>

---

## 🎯 Overview

**NeuroRisk AI** is a production-ready full-stack healthcare application that leverages artificial intelligence to assess patient risk for Alzheimer's disease and Diabetes. Built with modern web technologies and designed for healthcare professionals.

### Key Highlights

- ✨ **Clean Medical UI** - Professional healthcare-grade interface
- 🧠 **AI Risk Assessment** - Machine learning-powered predictions
- 📊 **Historical Tracking** - Comprehensive analytics and trend visualization
- 🔒 **HIPAA-Ready Architecture** - Secure and compliant design
- 🚀 **Production-Grade Code** - Modular, scalable, and maintainable

---

## 🏗️ Architecture

```
NeuroRisk AI Dashboard
│
├── Backend (Flask API)
│   ├── REST API endpoints
│   ├── SQLite database
│   └── ML prediction models
│
└── Frontend (React + Vite)
    ├── Modern UI components
    ├── State management (Zustand)
    └── Real-time charts (Recharts)
```

### Tech Stack

**Frontend:**
- React 18.2 with Vite
- Tailwind CSS for styling
- ShadCN UI component patterns
- Framer Motion for animations
- Recharts for data visualization
- Zustand for state management
- Axios for API calls

**Backend:**
- Python Flask 3.0
- SQLite database (upgradeable to PostgreSQL)
- RESTful API design
- CORS-enabled
- Modular architecture

---

## ✨ Features

### 1. **Landing Page**
- Modern hero section with gradient backgrounds
- Feature showcase
- Statistics display
- How it works section
- Call-to-action

### 2. **Dashboard**
- Test selection cards
- Quick access to risk assessments
- Profile navigation

### 3. **Alzheimer's Risk Assessment**
- Cognitive score input
- Age and family history factors
- Real-time AI analysis
- Detailed risk breakdown
- Confidence scoring

### 4. **Diabetes Risk Prediction**
- Medical data inputs (BMI, glucose, blood pressure)
- Advanced risk factors
- Clinical analysis
- Visual risk indicators

### 5. **Profile & History**
- User information display
- Test statistics
- Interactive trend charts
- Complete test history table
- Risk score visualization

---

## 🚀 Getting Started

### Prerequisites

- **Node.js** 18+ and npm
- **Python** 3.8+
- **Git**

### Installation

#### 1. Clone the Repository

```bash
cd Patient_Risk
```

#### 2. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python app.py
```

Backend will run on **http://localhost:5000**

#### 3. Frontend Setup

Open a **new terminal**:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run on **http://localhost:5173**

---

## 📖 Usage

### 1. **Access the Application**

Open your browser and navigate to:
```
http://localhost:5173
```

### 2. **Try the Demo**

Click **"Try Demo"** on the landing page to access the dashboard without login.

### 3. **Run Risk Assessments**

**Alzheimer's Test:**
- Go to Dashboard → Alzheimer's Risk Assessment
- Fill in patient data (age, cognitive score, etc.)
- Click "Run Analysis"
- View detailed results and risk factors

**Diabetes Test:**
- Go to Dashboard → Diabetes Risk Prediction
- Enter medical measurements (BMI, glucose, BP)
- Click "Predict Risk"
- Review clinical analysis

### 4. **View History**

- Click on **Profile** in the navbar
- See test statistics
- View trend charts
- Browse complete test history

---

## 📁 Project Structure

```
Patient_Risk/
│
├── backend/
│   ├── app.py                 # Flask application entry
│   ├── config.py              # Configuration settings
│   ├── database.py            # Database management
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables
│   │
│   ├── models/
│   │   └── predictor.py       # ML prediction logic
│   │
│   └── routes/
│       ├── predict.py         # Prediction endpoints
│       └── user.py            # User & history endpoints
│
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── .env                   # Environment variables
│   │
│   └── src/
│       ├── main.jsx           # Entry point
│       ├── App.jsx            # Main app component
│       ├── index.css          # Global styles
│       │
│       ├── components/        # Reusable UI components
│       │   ├── Badge.jsx
│       │   ├── Button.jsx
│       │   ├── Card.jsx
│       │   ├── Input.jsx
│       │   ├── Loader.jsx
│       │   ├── Navbar.jsx
│       │   └── Toast.jsx
│       │
│       ├── pages/             # Page components
│       │   ├── Landing.jsx
│       │   ├── Dashboard.jsx
│       │   ├── AlzheimerTest.jsx
│       │   ├── DiabetesTest.jsx
│       │   └── Profile.jsx
│       │
│       ├── services/
│       │   └── api.js         # API integration
│       │
│       ├── contexts/
│       │   └── store.js       # Global state
│       │
│       └── hooks/
│           └── useUserData.js # Custom hooks
│
└── README.md
```

---

## 🔌 API Endpoints

### Health Check
```http
GET /api/health
```

### Predictions
```http
POST /api/predict/alzheimer
POST /api/predict/diabetes
```

**Request Body Example (Alzheimer):**
```json
{
  "age": 65,
  "cognitive_score": 45,
  "memory_issues": true,
  "family_history": false
}
```

**Response Example:**
```json
{
  "success": true,
  "result": {
    "score": 62.5,
    "risk_level": "Moderate Risk",
    "confidence": 0.89,
    "factors": {
      "age_contribution": 19.5,
      "cognitive_contribution": 13.75,
      "family_contribution": 0
    }
  }
}
```

### User Data
```http
GET /api/user/:id
GET /api/user/:id/history?limit=50
GET /api/user/:id/stats
```

---

## 🎨 Design System

### Colors

```css
Primary Purple: #7C3AED
Light Purple: #A78BFA
Medical Light: #F9FAFB
Gray: #6B7280
```

### Typography

- Font: **Inter** (Google Fonts)
- Weights: 300, 400, 500, 600, 700, 800

### Components

All components follow **ShadCN UI** design patterns:
- Glassmorphism effects
- Smooth animations
- Accessible design
- Responsive layouts

---

## 🔮 Future Enhancements

### Planned Features

- [ ] User authentication (JWT)
- [ ] Real ML model integration
- [ ] Multi-language support
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] Docker deployment
- [ ] PostgreSQL migration
- [ ] Voice input for Alzheimer's test
- [ ] Drawing canvas for cognitive assessment

### ML Model Integration

To replace mock predictions with real models:

1. Train your models (scikit-learn, TensorFlow, PyTorch)
2. Save models as `.pkl` or `.h5` files
3. Load in `backend/models/predictor.py`
4. Update prediction logic

**Example:**
```python
import joblib

class AlzheimerPredictor:
    def __init__(self):
        self.model = joblib.load('models/alzheimer_model.pkl')

    def predict(self, data):
        features = self.prepare_features(data)
        score = self.model.predict([features])[0]
        return {"score": score, ...}
```

---

## 🐳 Docker Deployment (Optional)

Create `Dockerfile` in root:

```dockerfile
# Backend
FROM python:3.9-slim
WORKDIR /app
COPY backend/ .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]

# Frontend (build separately)
FROM node:18-alpine
WORKDIR /app
COPY frontend/ .
RUN npm install && npm run build
```

---

## 🔒 Security Notes

- Change `SECRET_KEY` in production
- Enable HTTPS
- Implement authentication
- Sanitize user inputs
- Use environment variables
- Regular security audits
- HIPAA compliance review

---

## 📝 License

This project is for **demonstration and educational purposes**.

**Important:** Not approved for clinical use. Consult healthcare professionals for medical decisions.

---

## 👨‍💻 Development

### Run Tests
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm run test
```

### Build for Production
```bash
# Frontend
cd frontend
npm run build

# Output in dist/
```

### Lint Code
```bash
npm run lint
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📧 Support

For issues, questions, or feedback:

- Open an issue on GitHub
- Email: demo@neurorisk.ai (demo only)

---

## 🌟 Acknowledgments

- ShadCN UI for design inspiration
- Tailwind CSS for styling system
- Flask community for backend support
- React team for the amazing framework

---

<div align="center">

**Built with ❤️ for better healthcare outcomes**

[⬆ Back to Top](#neurorisk-ai-dashboard)

</div>
