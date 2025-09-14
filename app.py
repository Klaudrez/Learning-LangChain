import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Crear el modelo como una instancia (igual a `llm`)
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.7
)

# Plantilla de prompt
template = PromptTemplate(
    input_variables=["tema"],
    template = "Explica brevemente el siguiente tema de forma sencilla: {tema}"
)

#uso Template
def explicar_tema(tema):
    prompt = template.format(tema=tema)
    respuesta = llm.invoke(prompt)
    return respuesta.content

#Uso
if __name__ == "__main__":
    resultado = explicar_tema("Principios de la física cuántica")
    print(resultado)
