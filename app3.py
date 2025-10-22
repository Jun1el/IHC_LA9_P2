import streamlit as st
import os
from groq import Groq
import random
from apikey import groq_apikey

# Configurar la API key
os.environ['GROQ_API_KEY'] = groq_apikey

# Imports de LangChain Classic (versión antigua compatible)
from langchain_classic.chains import LLMChain
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq


def main():
    """
    Esta función es el punto de entrada principal de la aplicación. 
    Configura el cliente, la interfaz de Streamlit, y maneja la interacción con el chatbot.
    """
    
    # Conseguimos la API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']

    # Mostramos el logo de groq
    spacer, col = st.columns([5, 1])  
    with col:  
        st.image('Groq_Logo_v1.jpg')

    # El título y mensaje de bienvenida de la aplicación Streamlit
    st.title("Chatea con Groq!")
    st.write("Hola! Soy un chatbot amistoso de Groq. Puedo ayudar a responder tus preguntas, proveer información, o simplemente chatear. También soy super rápido! Comencemos nuestra conversación!")

    # Agregar opciones de personalización a la barra lateral
    st.sidebar.title('Personalización')
    system_prompt = st.sidebar.text_input(
        "Prompt del Sistema:", 
        value="Eres un asistente útil y amigable."
    )
    model = st.sidebar.selectbox(
        'Escoja un Modelo',
        ['openai/gpt-oss-20b', 'llama3-70b-8192', 'mixtral-8x7b-32768', 'gemma-7b-it']
    )
    conversational_memory_length = st.sidebar.slider(
        'Longitud de la memoria conversacional:', 
        1, 10, value=5
    )

    # Inicializar memoria conversacional
    memory = ConversationBufferWindowMemory(
        k=conversational_memory_length, 
        memory_key="chat_history", 
        return_messages=True
    )

    user_question = st.text_input("Haga una pregunta:")

    # Variable de estado de la sesión
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    else:
        for message in st.session_state.chat_history:
            memory.save_context(
                {'input': message['human']},
                {'output': message['AI']}
            )

    # Inicializar el objeto para chat de Groq con LangChain 
    groq_chat = ChatGroq(
        groq_api_key=groq_api_key, 
        model_name=model
    )

    # Si el Usuario hizo una pregunta
    if user_question:
        # Construir una plantilla ChatPromptTemplate usando varios componentes
        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(
                    content=system_prompt
                ),  # Prompt del sistema persistente

                MessagesPlaceholder(
                    variable_name="chat_history"
                ),  # Placeholder para el historial del chat

                HumanMessagePromptTemplate.from_template(
                    "{human_input}"
                ),  # Plantilla para la entrada del usuario
            ]
        )

        # Crear una cadena de conversación usando LLMChain 
        conversation = LLMChain(
            llm=groq_chat,  # El objeto de chat de LangChain para Groq
            prompt=prompt,  # La plantilla construida para el prompt
            verbose=True,   # Salida detallada para depuración
            memory=memory,  # Objeto de memoria conversacional
        )
        
        # Generar la respuesta del chatbot
        response = conversation.predict(human_input=user_question)
        message = {'human': user_question, 'AI': response}
        st.session_state.chat_history.append(message)
        st.write("Chatbot:", response)


if __name__ == "__main__":
    main()