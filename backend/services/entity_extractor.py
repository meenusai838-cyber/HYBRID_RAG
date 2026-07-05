import json

from services.llm import llm


def extract_entities(text: str):

    prompt = f"""
Extract important entities from the text.

Return ONLY valid JSON.

Format:

{{
    "entities": [
        "Entity1",
        "Entity2"
    ]
}}

Text:
{text}
"""

    response = llm.invoke(prompt)

    try:
        data = json.loads(response.content)
        return data.get("entities", [])
    except:
        return []