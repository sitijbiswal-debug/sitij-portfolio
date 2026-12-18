# Sitij Biswal — AI & ML Portfolio

A personal portfolio built with Python and Flask.

## Project structure

- `app.py` — Flask application and routes.
- `templates/` — Jinja templates rendered by Flask.
- `requirements.txt` — runtime dependencies.
- `vercel.json` — Vercel framework selection.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

## Deploy to Vercel

1. Import this GitHub repository into Vercel.
2. Keep the project root as the Root Directory.
3. Let Vercel detect the Flask framework and install `requirements.txt`.
4. Deploy. Flask is supported by Vercel's Python runtime; no custom routing/build command is required.

Static assets should be placed in `public/` and referenced with root-relative URLs (for example, `/profile.jpg`). Replace the sample portrait URL in `templates/index.html` with `/profile.jpg` after adding a real, non-empty image to `public/`. Add a real `resume.pdf` to `public/` only when you want to publish it.

## Contact form

The form currently validates submissions but does not send or store them. Connect a trusted email provider or backend before describing it as a working contact channel. Personal form contents are not written to application logs.

## Checks

Run the smoke tests with:

```bash
python -m unittest discover -s tests -v
```
