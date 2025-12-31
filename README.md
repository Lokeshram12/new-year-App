# New Year Wishes

A small Streamlit app that generates short motivational New Year quotes using an LLM API (GROQ). It supports English and Telugu, caches generated quotes per session, and logs requests for troubleshooting.

**Features**
- **Web UI:** Simple Streamlit interface in `app.py` to choose language and request a quote.
- **LLM generation:** Sends prompts to the GROQ chat/completions endpoint to produce short motivational quotes.
- **Languages:** English (optionally with a famous-person name) and Telugu (predefined prompt).
- **Caching:** Per-session cache to avoid repeated API calls for the same name+language.
- **Logging:** Info and error logs for request timings and failures.

**Requirements**
- **Python:** 3.8+
- **Packages:** `streamlit`, `requests`, `python-dotenv`

**Setup**
1. Clone the repo and change into the project directory.
2. Create a virtual environment and install packages:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit requests python-dotenv
```

**Environment**
- Create a `.env` file in the project root (this repository includes an example `.env` file).
- Required variable:
	- **GROQ_API_KEY:** API key used by `app.py` to call the GROQ LLM endpoint.
- Optional (used by `test_sample.py`):
	- **HF_API_TOKEN:** Hugging Face token for the example script.

Example `.env`:
```
GROQ_API_KEY="sk_..."
HF_API_TOKEN="hf_..."
```

**Run**
- Start the Streamlit app:
```bash
streamlit run app.py
```
This opens a web UI (default at http://localhost:8501).

**Usage**
- Select language (`English` or `Telugu`).
- For English, optionally enter a famous personality's name to get a quote in their style (or a real quote if known).
- Click the action button to generate and display the quote. English results may include the provided name; Telugu uses a fixed prompt.

**Behavior & Fallbacks**
- On API success the generated quote is shown and cached for the session.
- If the GROQ API call fails, the app returns a short default greeting:
	- English: "Wishing you a joyful New Year!"
	- Telugu: "నూతన సంవత్సరం శుభాకాంక్షలు!"

**Troubleshooting**
- If the app reports `GROQ_API_KEY not set`, ensure `.env` is present and contains `GROQ_API_KEY` or export the variable in your shell.
- API errors are logged to the console; check the terminal running Streamlit for details.
- For quick testing of Hugging Face model calls, see `test_sample.py` (requires `HF_API_TOKEN`).

If you'd like, I can add a `requirements.txt` or a short demo GIF—tell me which and I'll add it.