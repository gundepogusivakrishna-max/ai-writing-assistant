import json

import streamlit as st

from assistant import FORMATS, TEMPLATES, generate, make_prompt


st.set_page_config(page_title="Writing Assistant", page_icon="✍️", layout="wide")
st.title("AI Writing Assistant")
st.caption("Draft, refine, and export writing with OpenAI or Gemini.")

with st.sidebar:
    st.header("Settings")
    provider = st.selectbox("Provider", ["OpenAI", "Gemini"])
    default_model = "gpt-4o-mini" if provider == "OpenAI" else "gemini-2.5-flash"
    model = st.text_input("Model", value=default_model, key=f"model_{provider}")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1,
                            help="Lower values favor consistency. Higher values encourage variety.")
    output_format = st.selectbox("Output format", list(FORMATS))
    st.caption("API keys are read from environment variables or a local .env file.")

task = st.selectbox("Writing task", list(TEMPLATES))
st.write(TEMPLATES[task]["description"])
with st.form("writing_form"):
    topic = st.text_area("Topic or source material", height=180,
                         placeholder=TEMPLATES[task]["example"])
    audience = st.text_input("Audience", value="General readers")
    tone = st.selectbox("Tone", ["Professional", "Friendly", "Casual", "Formal", "Persuasive", "Educational"])
    details = st.text_area("Additional instructions (optional)", height=80)
    submitted = st.form_submit_button("Generate", type="primary")

if submitted:
    if not topic.strip() or not model.strip():
        st.error("Enter source material and a model name.")
    else:
        prompt = make_prompt(task, topic, audience, tone, details, output_format)
        try:
            with st.spinner("Generating draft…"):
                result = generate(provider, model.strip(), temperature, prompt)
            st.session_state["draft"] = result
            st.session_state["draft_format"] = output_format
        except Exception as exc:
            st.error(f"Generation failed: {exc}")

if "draft" in st.session_state:
    draft = st.session_state["draft"]
    fmt = st.session_state["draft_format"]
    st.subheader("Generated draft")
    if fmt == "JSON":
        try:
            st.json(json.loads(draft))
        except json.JSONDecodeError:
            st.warning("The response is not valid JSON. The raw response is shown below.")
            st.code(draft)
    elif fmt == "Markdown":
        st.markdown(draft)
    else:
        st.text(draft)
    st.download_button("Download draft", draft,
                       file_name="draft." + FORMATS[fmt],
                       mime={"Markdown": "text/markdown", "Plain text": "text/plain", "JSON": "application/json"}[fmt])
