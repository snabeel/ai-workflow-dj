from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def parse_command(natural_text):
    prompt = f"""
    Interpret this user request:
    "{natural_text}"

    Output a JSON object with:
    - trigger: what starts the automation
    - conditions: any conditions or filters
    - actions: ordered list of steps to perform

    Format:
    {{
        "trigger": ..., 
        "conditions": [...],
        "actions": [...]
    }}
    """
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
