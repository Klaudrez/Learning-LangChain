import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Crear el modelo como una instancia (igual a `llm`)
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama3-8b-8192",
    temperature=0.7
)

#prompt template chat
prompt = ChatPromptTemplate.from_messages([
    MessagesPlaceholder(variable_name="chat_history"),
    ("human","{input}")
])

#Cadena de Conversación
chain = prompt | llm

def ejecutar_chatbot():
    print("Bienvenido a mi chatbot con LangChain. Escribe 'salir' para terminar\n")
    #lista historial de conversación
    chat_history = []

    while True:
        #Obtenemos la entrada del usuario
        user_input = input("Tú: ")
        if user_input.lower() == "salir":
            print("Chatbot: ¡Hasta luego!")
            break
        response = chain.invoke({
            "input": user_input,
            "chat_history": chat_history
        })
        #Actualizamos el historial
        chat_history.append(HumanMessage(content = user_input))
        chat_history.append(AIMessage(content = response.content))

        print(f"Chatbot: {response.content}")

if __name__ == "__main__":
    ejecutar_chatbot()