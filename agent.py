import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def load_prompt(path="prompts/system_prompt.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def search_info(query: str) -> str:
    """Outil simulé — à adapter selon le sujet du test."""
    fake_db = {
        "pauvreté": "Le taux de pauvreté mondiale a baissé de 10% en 2024.",
        "climat": "Les émissions de CO2 ont augmenté de 2% en 2025."
    }
    for key in fake_db:
        if key in query.lower():
            return fake_db[key]
    return "Aucune information trouvée."

# Description de l'outil pour que le LLM sache qu'il existe
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_info",
            "description": "Recherche une information sur un sujet de développement (pauvreté, climat...)",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Le sujet à rechercher"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

def run_agent(user_input: str):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    system_prompt = load_prompt()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]

    # Premier appel : le LLM décide s'il a besoin de l'outil
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0.3
    )

    message = response.choices[0].message

    # Si le LLM veut utiliser un outil
    if message.tool_calls:
        messages.append(message)

        for tool_call in message.tool_calls:
            if tool_call.function.name == "search_info":
                args = json.loads(tool_call.function.arguments)
                print(f"[Agent utilise l'outil: search_info('{args['query']}')]")
                result = search_info(args["query"])

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        # Deuxième appel : le LLM formule sa réponse finale avec le résultat
        final_response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        return final_response.choices[0].message.content

    # Sinon, réponse directe sans outil
    return message.content