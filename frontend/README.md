# Frontend

This folder contains a small Vue-based frontend for the Flask notes API.

## Files

- `index.html` — Vue-powered web UI for creating and listing notes
- `styles.css` — styling for the page
- `app.js` — Vue 3 application logic and API integration

## Setup

No build step is required. The frontend uses Vue 3 from a CDN.

1. Start the backend:
   ```bash
   python run.py
   ```
2. Open `frontend/index.html` in your browser.

## Usage

- The UI loads notes automatically.
- Submit the form to create a new note.
- Click refresh to reload the note list.

## Notes

- The frontend sends requests to `http://127.0.0.1:5000/notes`.
- This is a minimal Vue frontend for practice, not a production-ready app.
