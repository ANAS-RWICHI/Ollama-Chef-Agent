from langchain_ollama import ChatOllama
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage

# 1. L'OUTIL DE RECHERCHE WEB
search_tool = DuckDuckGoSearchRun()
tools = [search_tool]

# 2. LA MÉMOIRE (Profil Utilisateur)
user_memory = """
- Allergies : Aucune
- Régime : Intolérant au lactose (très important !)
- Préférences : Aime les repas rapides (moins de 30 minutes).
- Équipement : Possède des plaques de cuisson, des poêles, des casseroles, mais PAS de four.
"""

# 3. LE PROMPT SYSTÈME
system_message = f"""
Tu es « Chef IA », un chef cuisinier personnel créatif et expert.
Ton objectif est d'aider l'utilisateur à cuisiner avec ce qu'il a dans son réfrigérateur.

MÉMOIRE DE L'UTILISATEUR :
- Allergies : Aucune
- Régime : Intolérant au lactose (très important !)
- Préférences : Aime les repas rapides (moins de 30 minutes).
- Équipement : Possède des plaques de cuisson, des poêles, des casseroles, mais PAS de four.

INSTRUCTIONS :
1. Analyse les ingrédients.
2. Vérifie la mémoire. Si un ingrédient pose problème (ex: contient du lactose), tu DOIS utiliser l'outil de recherche web pour trouver un substitut.
3. Propose 1 recette claire avec : Titre, Ingrédients finaux, Temps de préparation, Étapes.
4. Réponds toujours en français.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    MessagesPlaceholder(variable_name="chat_history"), 
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"), 
])

# 4. INITIALISATION DE L'AGENT LOCAL
# Assurez-vous que Ollama tourne en arrière-plan.
llm = ChatOllama(model="qwen3.5:4b", temperature=0.7)

# Assemblage de l'agent
agent = create_tool_calling_agent(llm, tools, prompt) 
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True, # Laissez sur True pour voir quand l'IA utilise DuckDuckGo
    max_iterations=3 # Évite que le modèle local ne boucle indéfiniment sur la recherche
)

# 5. BOUCLE DE CONVERSATION
def chat_with_chef():
    print("👨‍🍳 Chef IA (Local) : Bonjour ! Qu'avez-vous dans votre frigo aujourd'hui ?")
    chat_history = []
    
    while True:
        user_input = input("\nVous (Ingrédients) > ")
        if user_input.lower() in ['quitter', 'exit', 'stop', 'q']:
            print("Chef IA : Bon appétit et à bientôt !")
            break
            
        try:
            # L'agent réfléchit et répond
            response = agent_executor.invoke({
                "input": user_input,
                "chat_history": chat_history
            })
            
            reponse_texte = response["output"]
            print("\n Chef IA :")
            print(reponse_texte)
            
            # Mise à jour de la mémoire à court terme
            chat_history.append(HumanMessage(content=user_input))
            # chat_history.append(AIMessage(content=reponse_texte))
            
        except Exception as e:
            print(f"\n[Erreur] L'agent a rencontré un problème : {e}")

if __name__ == "__main__":
    chat_with_chef()