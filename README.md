# MoodFlix AI

MoodFlix AI is an emotion-based movie recommendation system powered by facial emotion analysis.
The app uses a webcam feed, OpenCV, and DeepFace to detect emotions in real time, then recommends movies using the OMDb API.

## Features
- Modern Flask web app with Bootstrap 5 UI
- Webcam-based emotion detection from browser
- Emotion stabilization using 30-frame majority voting
- Movie recommendations mapped by emotion
- OMDb API integration for live movie metadata
- Emotion history stored in SQLite
- Analytics dashboard with Chart.js
- Mood improvement suggestions
- Responsive dark theme with glassmorphism styling

## Installation
1. Clone or copy the project into a local folder.
2. Create a Python virtual environment and activate it.

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Set your OMDb API key as an environment variable.

Windows PowerShell:
```powershell
$env:OMDB_API_KEY = 'YOUR_API_KEY'
$env:FLASK_SECRET_KEY = 'your-secret-key'
```

5. Run the application.

```bash
python app.py
```

6. Open the browser at `http://127.0.0.1:5000`.

## Folder Structure
- `app.py` — Flask application entry point
- `config.py` — project configuration
- `database/` — SQLite database and initialization script
- `models/` — emotion detection, recommendation, history, analytics logic
- `services/` — OMDb and recommendation helpers
- `static/` — CSS, JavaScript, images
- `templates/` — HTML views

## Notes
- Ensure your webcam is available and that the browser allows camera permissions.
- The OMDb API key must be valid to fetch movie metadata.
- The first run will create `database/moodflix.db` automatically.
