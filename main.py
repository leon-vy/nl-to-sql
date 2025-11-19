from interface import NLToSQLAgent
import json

if __name__ == "__main__":
    print("=" * 80)
    print("🤖 AGENT NL-TO-SQL AVEC FOLLOW-UP QUESTIONS")
    print("=" * 80)
    
    agent = NLToSQLAgent()
    
    # # Exemple 1: Requête claire - devrait générer du SQL directement
    # print("\n📝 Exemple 1: Requête claire")
    # print("-" * 80)
    # result1 = agent.query("Liste tous les utilisateurs créés en 2024")
    # print(json.dumps(result1, indent=2, ensure_ascii=False))
    
    # Exemple 2: Requête ambiguë - devrait poser des questions
    print("\n\n📝 Exemple 2: Requête ambiguë (devrait demander clarification)")
    print("-" * 80)
    result2 = agent.query("Donne-moi les commandes récentes")
    print(json.dumps(result2, indent=2, ensure_ascii=False))