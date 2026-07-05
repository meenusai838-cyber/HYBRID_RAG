import json

from services.llm import llm


def extract_relationships(text: str):
    prompt = f"""
Extract entities and relationships from the following text.

Return ONLY valid JSON.

Example:

{{
  "relationships":[
    {{
      "source":"India",
      "relationship":"PRODUCES",
      "target":"Cotton"
    }},
    {{
      "source":"Cotton",
      "relationship":"USED_IN",
      "target":"Textile Industry"
    }}
  ]
}}

Text:
{text}
"""

    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)["relationships"]
    except:
        return []