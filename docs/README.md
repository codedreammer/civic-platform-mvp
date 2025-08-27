# 🗳️ Civic Platform MVP

A collaborative project to build a **citizen voting & issue reporting platform**.  
This MVP (Minimum Viable Product) focuses on authentication, transparency, party information, issue reporting, and charity features.

---

## 📂 Project Structure

civic-platform-mvp/
│── frontend/ # React frontend
│ ├── public/ # Static assets
│ ├── src/
│ │ ├── components/
│ │ │ └── page/
│ │ │ ├── issues.js
│ │ │ ├── login.js
│ │ │ └── parties.js
│ │ └── styles/
│ └── app.js
│── backend/ # Python (Flask/FastAPI/Django)
│ ├── main.py
│ ├── routes/
│ ├── models/
│ └── utils/
│── db/ # Database files (SQLite/Postgres)
│── docs/ # Documentation
│── README.md

<h2>2. Frontend (React)</h2>

cd frontend
npm install
npm start

<h2>3. Backend (Python - FastAPI Example)</h2>

cd backend
pip install -r requirements.txt
uvicorn main:app --reload
