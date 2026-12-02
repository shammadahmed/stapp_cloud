# Python Teacher: FastAPI backend + Streamlit frontend (cloud ready)

Same app as before, with two changes for the cloud:
- the Dockerfiles read the port from the PORT variable (default 8000 / 8501)
- render.yaml tells Render how to build and run the two services

## On your laptop (unchanged)
1. cp .env.example .env   (then put your Groq key in .env)
2. docker compose up -d --build
3. open http://localhost:8501

## In the cloud (Render)
See the lecture notebook, Part 3. Short version:
1. Push this folder to a GitHub repository (the .env file must NOT be in it).
2. Render dashboard: New > Blueprint > choose the repository > Apply.
3. Enter GROQ_API_KEY for teacher-backend.
4. Copy the backend's public URL and enter it as BACKEND_URL for teacher-frontend.
5. Open the frontend's URL.
