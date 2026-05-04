# Sequence Alignment Web App

Flask web app for Global Alignment and Local Alignment using dynamic programming.

## Run Locally

```powershell
pip install -r requirements.txt
python -m flask --app sequence_align_app.web.app run
```

Open `http://127.0.0.1:5000/`.

## Deploy On Render

Create a new Render Web Service from your GitHub repository.

- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Runtime: `Python 3`

The included `render.yaml` can also be used for Render Blueprint deployment.
