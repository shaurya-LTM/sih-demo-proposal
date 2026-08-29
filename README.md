# SIH26092 - Architecture-Driven Decision Support Platform

A modern, production-quality web platform combining Financial Intelligence, Geospatial Intelligence, and Government Scheme Matching with AI-powered prompt understanding and explainable recommendations.

## 🎯 Project Overview

This platform answers:
> **What opportunity should I pursue, why is it suitable, what schemes support it, what financial outcome can I expect, and how confident is the recommendation?**

### Core Architecture Principle

```
AI Understands
      ↓
Data Provides Evidence
      ↓
Algorithms Calculate
      ↓
Rules Decide
      ↓
AI Explains
```

**AI is ONLY responsible for:**
- Intent detection
- Entity extraction
- Missing parameter identification
- Explanation generation

**AI is NEVER responsible for:**
- ROI calculations
- Distance calculations
- Eligibility determination
- Recommendation scoring

---

## 🏗️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Python 3.12** - Core language
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Next.js 15** - React framework
- **React 19** - UI library
- **TypeScript** - Type safety
- **TailwindCSS** - Styling
- **shadcn/ui** - UI components
- **Recharts** - Data visualization
- **Leaflet** - Maps (OpenStreetMap)
- **React Hook Form** - Form handling
- **Zod** - Schema validation

### Data
- **JSON files** (MVP) - Schemes, facilities, locations, financial assumptions
- Future: PostgreSQL

---

## 📁 Project Structure

```
SIH26092/
├── backend/
│   ├── main.py                    # FastAPI application
│   ├── requirements.txt           # Python dependencies
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py             # API endpoints
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py            # Pydantic models
│   ├── services/
│   │   ├── normalization/        # Input standardization
│   │   ├── prompt_parser/        # NL prompt parsing
│   │   ├── financial_engine/     # ROI, profit calculations
│   │   ├── geo_engine/           # Haversine, facility matching
│   │   ├── scheme_engine/        # Eligibility, ranking
│   │   └── recommendation_engine/# Final scoring & explanation
│   ├── data/
│   │   ├── schemes.json          # 155 government schemes
│   │   ├── facilities.json       # 480 facilities
│   │   ├── locations.json        # 100+ cities
│   │   ├── financial_assumptions.json
│   │   └── generate_datasets.py  # Dataset generator
│   └── tests/
│       └── test_services.py      # Backend tests
│
├── frontend/
│   ├── app/
│   │   ├── layout.tsx            # Root layout
│   │   ├── page.tsx              # Home page
│   │   └── globals.css           # Global styles
│   ├── components/
│   │   ├── theme-provider.tsx    # Theme context
│   │   ├── theme-toggle.tsx      # Dark/light toggle
│   │   ├── input-form.tsx        # Prompt & form input
│   │   ├── dashboard.tsx         # Main dashboard
│   │   └── dashboard/
│   │       ├── user-summary.tsx
│   │       ├── financial-panel.tsx
│   │       ├── geo-panel.tsx
│   │       ├── scheme-panel.tsx
│   │       └── recommendation-panel.tsx
│   ├── services/
│   │   └── api.ts                # API client
│   ├── types/
│   │   └── index.ts              # TypeScript types
│   ├── lib/
│   │   └── utils.ts              # Helper functions
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   └── next.config.js
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- Node.js 18+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the FastAPI server:**
```bash
python main.py
# Or using uvicorn directly:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

4. **Verify backend is running:**
- API docs: http://localhost:8000/api/docs
- Health check: http://localhost:8000/api/v1/health

5. **Run tests:**
```bash
cd backend
python tests/test_services.py
```

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
# or
yarn install
```

3. **Create environment file:**
```bash
# Create .env.local with:
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

4. **Run the development server:**
```bash
npm run dev
# or
yarn dev
```

5. **Open the application:**
```
http://localhost:3000
```

---

## 🎨 Features

### 1. **Input Layer**
- **Natural Language Prompt**: "I have ₹5 lakh and want to start a dairy business near Pune."
- **Guided Form**: Structured input with validation

### 2. **Normalization Layer**
- Standardizes inputs from both sources
- Validates data
- Produces canonical schema

### 3. **Financial Engine**
Deterministic calculations:
- Annual Revenue, Cost, Profit
- ROI: `(Total Profit / Investment) × 100`
- Payback Period: `Investment / Annual Profit`
- Financial Score (0-100)

### 4. **Geo Engine**
- **Haversine Formula** for distance calculation
- Finds nearby facilities (Markets, Banks, Warehouses, Government Offices, Training Centers)
- Generates geo accessibility score

### 5. **Scheme Engine**
- Matches 155+ government schemes
- Evaluates eligibility (State, Category, Budget match)
- Ranks by match score

### 6. **Recommendation Engine**
**Overall Score Formula:**
```
Overall = 40% Financial + 25% Geo + 35% Scheme
```

**Categories:**
- 90-100: Highly Suitable
- 75-89: Suitable
- 60-74: Needs Evaluation
- 0-59: Not Recommended

### 7. **Explainability**
Every recommendation includes:
- Reasons
- Strengths
- Weaknesses
- Next Steps

---

## 📊 Dashboard Sections

### User Summary
- Budget, Category, Location, Time Horizon

### Financial Analysis
- Revenue, Cost, Profit, ROI, Payback
- Profit Projection Chart
- Revenue vs Cost Visualization

### Geospatial Analysis
- Interactive OpenStreetMap
- Nearby Facilities (distance table)
- Infrastructure accessibility score

### Scheme Analysis
- Eligible schemes list
- Match scores
- Benefits and investment ranges

### Recommendation Panel
- Overall score and category
- Confidence score
- Multi-dimensional radar chart
- Detailed explanation with next steps

---

## 🎨 Theme Support

The platform supports **Light** and **Dark** modes:
- **Light Mode**: Professional government dashboard
- **Dark Mode**: Modern SaaS interface
- Theme persists using localStorage
- Toggle in navbar

---

## 🔌 API Endpoints

### Base URL
```
http://localhost:8000/api/v1
```

### Endpoints

#### `POST /parse-prompt`
Parse natural language prompt
```json
{
  "prompt": "I have ₹5 lakh and want to start a dairy business near Pune."
}
```

#### `POST /analyze`
Complete analysis pipeline
```json
{
  "budget": 500000,
  "category": "Dairy",
  "location": "Pune",
  "time_horizon_years": 5
}
```

#### `POST /financial/analyze`
Financial analysis only

#### `POST /geospatial/analyze`
Geospatial analysis only

#### `POST /schemes/match`
Scheme matching only

#### `POST /recommendation/generate`
Generate recommendation from all analyses

#### `GET /health`
Health check

---

## 📦 Demo Databases

### Schemes (155)
- Agriculture, Dairy, Manufacturing, Services, Food Processing, Retail, Logistics
- Central and State-specific schemes
- Investment ranges, benefits, descriptions

### Facilities (480)
- Markets, Banks, Warehouses, Government Offices, Training Centers
- Distributed across 100+ cities
- Realistic coordinates

### Locations (100+)
- Major Indian cities
- Latitude/longitude coordinates
- State mapping

### Financial Assumptions
- Category-specific revenue/cost multipliers
- ROI multipliers
- Risk factors
- Payback baselines

---

## 🧪 Testing

### Backend Tests
```bash
cd backend
python tests/test_services.py
```

Tests cover:
- Prompt parser
- Financial engine
- Geo engine
- Scheme engine
- Recommendation engine

All tests passing ✓

---

## 🔧 Configuration

### Backend
- `backend/requirements.txt` - Python dependencies
- `backend/main.py` - FastAPI configuration

### Frontend
- `frontend/package.json` - Node dependencies
- `frontend/tailwind.config.js` - TailwindCSS theme
- `frontend/tsconfig.json` - TypeScript config
- `frontend/next.config.js` - Next.js config
- `frontend/.env.local` - Environment variables

---

## 🚢 Production Deployment

### Backend
```bash
# Using Gunicorn with Uvicorn workers
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend
```bash
# Build for production
npm run build

# Start production server
npm start
```

### Environment Variables
```bash
# Frontend
NEXT_PUBLIC_API_URL=https://your-api-domain.com/api/v1

# Backend (if using external DB in future)
DATABASE_URL=postgresql://user:pass@host:5432/db
```

---

## 📈 Future Enhancements

1. **Database Migration**
   - PostgreSQL for schemes, facilities, locations
   - Redis for caching

2. **Authentication**
   - User accounts
   - Saved analyses
   - History tracking

3. **Advanced Analytics**
   - Comparative analysis
   - Sensitivity analysis
   - Market trends integration

4. **AI Integration**
   - LLM-powered prompt parsing (OpenAI/Claude API)
   - Enhanced explanations
   - Conversational interface

5. **Export Features**
   - PDF reports
   - Excel exports
   - Share recommendations

---

## 📝 License

This project is developed for SIH26092.

---

## 👥 Contributors

Built with ❤️ for Smart India Hackathon 2026

---

## 📞 Support

For issues or questions:
- Check API documentation: http://localhost:8000/api/docs
- Review test cases: `backend/tests/test_services.py`
- Examine example data: `backend/data/*.json`

---

## ✅ Project Status

**MVP Complete** ✓
- ✅ Complete backend with all engines
- ✅ FastAPI with validated endpoints
- ✅ Next.js 15 frontend with theme support
- ✅ 155+ government schemes
- ✅ 480+ facilities across 100+ cities
- ✅ Comprehensive dashboard with visualizations
- ✅ All tests passing
- ✅ Production-ready architecture

**Ready for demo and deployment!**
