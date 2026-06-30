from agent import run_agent

if __name__ == "__main__":
    question = input("Pose ta question à l'agent : ")
    result = run_agent(question)
    print("\n--- Réponse de l'agent ---")
    print(result)