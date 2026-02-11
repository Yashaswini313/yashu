from openai import OpenAI
from config.settings import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def extract_skills_using_llm(text):
    prompt = f"""
    Extract technical skills from the following text.
    Return only a comma-separated list.

    Text:
    {text[:3000]}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    skills = response.choices[0].message.content
    return [s.strip() for s in skills.split(",") if s.strip()]
