# AI Writing Assistant

A local Streamlit app for blog articles, emails, code explanations, and social posts. Choose OpenAI or Gemini, adjust temperature, and download the result as Markdown, text, or JSON.

## Setup

Install Python 3.10 or newer. From this directory, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY` and/or `GEMINI_API_KEY`. You only need a key for the selected provider. You can also set these environment variables in your shell. Keep keys private and never commit `.env`.

Start the app

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed by Streamlit. Select a task and provider, enter your material, and choose Generate. Requests send the supplied material to the selected provider and may incur API charges.

## Models and formatting

The default models are `gpt-4o-mini` and `gemini-2.5-flash`. Edit the model field to use another available model. Temperature support varies by model, so select one that accepts temperature if the provider rejects the setting.

JSON output is requested through the prompt and validated for display. If the model returns invalid JSON, the app displays the raw response. Review generated content before publishing.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

Tests run without API keys or network access. Live generation requires a valid provider key and network access.
