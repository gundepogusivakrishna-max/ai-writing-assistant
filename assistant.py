"""Prompt templates and provider adapters for the writing assistant."""
import os

from dotenv import load_dotenv

load_dotenv()

TEMPLATES = {
    "Blog writing": {
        "description": "Create a structured blog article.",
        "instruction": "Write a blog article with an engaging title, introduction, useful sections, and conclusion. Avoid inventing facts or citations.",
        "example": "An introduction to urban gardening for beginners",
    },
    "Email drafting": {
        "description": "Draft an email with a clear subject and call to action.",
        "instruction": "Draft an email with a subject line, greeting, concise body, clear next step, and sign-off. Use placeholders for missing names.",
        "example": "Follow up with a project team about a meeting next week",
    },
    "Code explanation": {
        "description": "Explain code supplied by you in accessible language.",
        "instruction": "Explain the supplied code's purpose, main steps, inputs and outputs in clear language. Note assumptions and avoid inventing behavior.",
        "example": "Paste the code you want explained here",
    },
    "Social media post": {
        "description": "Write a concise post tailored to your audience.",
        "instruction": "Write one engaging social media post with a clear hook and call to action. Include a few relevant hashtags when appropriate.",
        "example": "Announce a school art club exhibition on Instagram",
    },
}

FORMATS = {"Markdown": "md", "Plain text": "txt", "JSON": "json"}


def make_prompt(task, topic, audience, tone, details, output_format):
    format_instruction = {
        "Markdown": "Return Markdown with appropriate headings and lists.",
        "Plain text": "Return plain text without Markdown formatting.",
        "JSON": 'Return only a valid JSON object with a "title" string and a "content" string. Do not use code fences.',
    }[output_format]
    return (
        f"{TEMPLATES[task]['instruction']}\n{format_instruction}\n"
        f"Audience: {audience}\nTone: {tone}\nAdditional instructions: {details or 'None'}\n"
        f"Source material follows:\n{topic}"
    )


def generate(provider, model, temperature, prompt):
    if provider == "OpenAI":
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError("Set OPENAI_API_KEY in your environment or .env file.")
        from openai import OpenAI
        with OpenAI(api_key=key) as client:
            response = client.chat.completions.create(
                model=model, temperature=temperature,
                messages=[{"role": "user", "content": prompt}],
            )
        result = response.choices[0].message.content
    elif provider == "Gemini":
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError("Set GEMINI_API_KEY in your environment or .env file.")
        from google import genai
        with genai.Client(api_key=key) as client:
            response = client.models.generate_content(
                model=model, contents=prompt, config={"temperature": temperature}
            )
        result = response.text
    else:
        raise ValueError("Unknown provider.")
    if not result or not result.strip():
        raise ValueError("The provider returned no text. Check the model and request.")
    return result.strip()
