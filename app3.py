import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain.agents import initialize_agent, AgentType

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Crear el modelo como una instancia (igual a `llm`)
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.0
)

#Cargar herramientas
tools = load_tools(["llm-math"], llm = llm) 

#Agente. Llama3 no funciona bien con ReAct
agent = initialize_agent(
    tools,
    llm,
    agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose = True
)

respuesta = agent.run("¿Cuánto es (50/2) - (7*30)?")
print (respuesta)

