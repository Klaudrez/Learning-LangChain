#En proceso, problemas con la clase 'StringPromptValue'

import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableLambda
from langchain_community.agent_toolkits.load_tools import load_tools

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Crear el modelo como una instancia (igual a `llm`)
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.7
)
# 2. Cargar la herramienta llm-math
tools = load_tools(["llm-math"], llm=llm)
math_tool = tools[0]

prompt = PromptTemplate.from_template("Resuelve el siguiente cálculo matemático: {pregunta}")

def usar_math_tool(x):
    return math_tool.run(x["pregunta"])

# 4. Cadena como runnable pipeline
chain = prompt | RunnableLambda(usar_math_tool) 

# 5. Ejecutar
respuesta = chain.invoke({"pregunta": "(50/2) - (7*30)"})
print(respuesta.content) 