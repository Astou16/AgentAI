# Nom du projet

## Objectif
Brève description de ce que fait l'agent.

## Approche
- LLM utilisé : Groq (Llama 3.3 70B)
- Architecture : agent avec function calling
- L'agent décide d'utiliser l'outil `search_info` quand c'est pertinent

## Installation
\`\`\`bash
pip install -r requirements.txt
\`\`\`

## Configuration
Créer un fichier `.env` avec :
\`\`\`
GROQ_API_KEY=votre_clé
\`\`\`

## Utilisation
\`\`\`bash
python main.py
\`\`\`

## Limites et améliorations possibles
- L'outil search_info est simulé, pourrait être remplacé par une vraie base de données
- Pas de mémoire de conversation entre les sessions