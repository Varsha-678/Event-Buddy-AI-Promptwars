# Event Buddy AI

## Problem Statement
Attending a physical event can be overwhelming. Attendees often struggle to find specific locations (like halls, food courts, or washrooms) and decide which session to attend next based on their interests. 

## Chosen Challenge
**Physical Event Experience**

## Features
- **Instant Answers:** Ask where specific halls, food zones, or the help desk are located.
- **Session Recommendations:** Get suggestions for the next session based on your interests (AI, Design, Startup).
- **Event Dashboard:** Quick view of all halls, food options, and the event schedule.
- **Pre-defined Quick Queries:** One-click sample questions to get started quickly.

## Tech Stack
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Data Storage:** Local `event_data.json`
- **Deployment:** Docker, Google Cloud Run

## How it works
The app uses a Flask backend to serve a modern, mobile-friendly UI. When a user asks a question, the frontend sends a request to the `/api/chat` endpoint. The backend uses simple keyword and intent matching logic against the `event_data.json` file to return a helpful response.

## How to run locally

1. **Clone or Download the repository.**
2. **Navigate to the project directory:**
   ```bash
   cd promptwars
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Flask application:**
   ```bash
   python app.py
   ```
5. **Open your browser:**
   Navigate to `http://localhost:8080`

## How to deploy on Google Cloud Run

1. **Install the Google Cloud SDK** (`gcloud`) and authenticate.
2. **Build and Deploy in one step:**
   Run the following command from the project directory:
   ```bash
   gcloud run deploy event-buddy-ai --source . --region us-central1 --allow-unauthenticated
   ```
   *(Alternatively, if using Docker directly, you can build the image, push to Google Container Registry or Artifact Registry, and then deploy).*

## Assumptions Made
- The event has a fixed schedule and layout represented in the static JSON file.
- The intent matching is simple and keyword-based to ensure the repository remains small and beginner-friendly, without relying on external API keys out-of-the-box. (Gemini API integration can be easily added to `app.py`'s `/api/chat` route).
- The primary use case is on mobile devices while walking around the venue.
