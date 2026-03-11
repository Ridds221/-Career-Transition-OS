# CareerOS 🚀

Your Personal Career Transition Assistant – a full‑stack web application that helps users analyze their skills, discover career matches, and plan their transition with bridge jobs, learning resources, and exportable plans.

![CareerOS Screenshot](screenshot.png) <!-- Add a screenshot later -->

---

## ✨ Features

- **Skill Assessment** – Rate your proficiency in key skills via interactive sliders.
- **Career Matching** – Get personalized career suggestions with match percentages, salary ranges, and typical roles.
- **Skill Gap Analysis** – Visualize gaps between your current skills and those required for your target career.
- **Bridge Jobs** – Discover intermediate roles that can help you transition, with timelines and salary info.
- **Learning Resources** – Find curated courses for each skill gap (real data from backend or demo fallback).
- **Export Plan** – Download your career transition plan as a text file (PDF ready for future enhancement).
- **Beautiful UI** – Glass morphism design with smooth animations and fully responsive layout.

---

## 🛠️ Tech Stack

### Frontend
- **Next.js 14** (App Router) – React framework
- **TypeScript** – Type safety
- **Plain CSS** – Custom styles with glass morphism and animations (no Tailwind)
- **React Hot Toast** – Elegant toast notifications

### Backend
- **FastAPI** – High‑performance Python web framework
- **Pydantic** – Data validation
- **Uvicorn** – ASGI server

---

## 🚦 Getting Started

### Prerequisites
- Node.js 18+ and npm
- Python 3.9+ and pip
- Git

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/career-os.git
cd career-os

2. Backend Setup
bash
cd backend
python -m venv venv
# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install fastapi uvicorn
# (Add any other dependencies you may have used)
Start the backend server:

bash
uvicorn app.main:app --reload --port 8000
The API will be available at http://localhost:8000.
Interactive docs (Swagger UI) at http://localhost:8000/docs.

3. Frontend Setup
bash
cd ../frontend
npm install
Create a .env.local file (if needed) – currently the frontend hardcodes http://localhost:8000.
Start the development server:

bash
npm run dev
Open http://localhost:3000 in your browser.

📁 Project Structure
text
career-os/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app & CORS
│   │   ├── routers/
│   │   │   └── career.py         # All career endpoints
│   │   ├── models/                # (optional) Pydantic models
│   │   └── services/              # (optional) business logic
│   └── requirements.txt           # Python dependencies
├── frontend/
│   ├── app/
│   │   ├── layout.tsx             # Root layout + Toaster
│   │   ├── page.tsx               # Main page (all UI + logic)
│   │   └── globals.css            # All custom styles
│   ├── public/                     # Static assets
│   └── package.json                # npm dependencies
└── README.md
🔌 API Endpoints
All endpoints are prefixed with /career.

Method	Endpoint	Description
GET	/list	List all available careers
GET	/{career_name}	Get details of a specific career
POST	/analyze	Analyze skills and return career matches
GET	/bridge-jobs?current_career=...&target_career=...	Get bridge jobs between two careers
GET	/learning-resources?skills=...	Get learning resources for a comma‑separated list of skills
POST	/export-pdf	(Placeholder) Export plan as PDF – currently returns a text file
Request/Response examples can be explored via the Swagger UI at /docs.

🌐 Environment Variables
Currently the frontend directly calls http://localhost:8000. For production, you should set an environment variable:

Create .env.local in the frontend folder:

text
NEXT_PUBLIC_API_URL=https://your-backend.com
Then update all fetch calls to use process.env.NEXT_PUBLIC_API_URL instead of the hardcoded URL.

🚀 Deployment
Frontend (Vercel)
Push your code to a GitHub repository.

Import the project on Vercel.

Set the root directory to frontend.

Add environment variable NEXT_PUBLIC_API_URL pointing to your deployed backend.

Deploy.

Backend (Render / Railway / Any VPS)
Push the backend folder to a separate repository or include it in the same repo.

On Render, create a new Web Service, point it to the backend directory.

Set the build command to pip install -r requirements.txt and start command to uvicorn app.main:app --host 0.0.0.0 --port $PORT.

Add environment variables if needed.

Deploy.

🧪 Testing
Frontend: npm run lint (if you have ESLint set up)

Backend: You can use pytest (if you write tests) or simply test manually via Swagger.

🤝 Contributing
Contributions are welcome! Please follow these steps:

Fork the repository.

Create a feature branch (git checkout -b feature/amazing-feature).

Commit your changes (git commit -m 'Add some amazing feature').

Push to the branch (git push origin feature/amazing-feature).

Open a Pull Request.

📄 License
This project is licensed under the MIT License – see the LICENSE file for details.

🙏 Acknowledgements
FastAPI

Next.js

React Hot Toast

Inspiration from career change communities

Built with ❤️ by Riddhima Kaushik