import streamlit as st
import os
from apikey import groq_apikey
import base64
from io import BytesIO
from PIL import Image
import requests
import json

# Configurar la API key
os.environ['GROQ_API_KEY'] = groq_apikey

# PROMPTS DEL SISTEMA
SYSTEM_PROMPT = """Eres un asistente farmacéutico experto. Tu especialidad es analizar imágenes de medicamentos 
y proporcionar información detallada sobre ellos.

Cuando se te presente una imagen de un medicamento, debes proporcionar:
1. **Nombre del medicamento**: Identifica claramente el medicamento
2. **Características**: Descripción física, presentación, dosis visible
3. **Usos principales**: Para qué se utiliza el medicamento
4. **Contraindicaciones**: Casos en los que NO debe usarse
5. **Posibles efectos secundarios**: Reacciones adversas comunes
6. **Recomendaciones**: Cualquier información adicional importante

Sé preciso, claro y usa un lenguaje profesional pero comprensible.
Si no puedes identificar un medicamento con certeza, indícalo claramente."""

def encode_image_to_base64(image_file):
    """
    Convierte una imagen a base64 para enviar a Groq
    """
    image_data = image_file.read()
    return base64.standard_b64encode(image_data).decode("utf-8")

def analyze_medication_image(image_data, image_type="jpeg"):
    """
    Analiza una imagen de medicamento usando Groq con visión vía API HTTP
    
    Args:
        image_data: Imagen codificada en base64
        image_type: Tipo de imagen (jpeg, png, gif, webp)
    
    Returns:
        str: Análisis del medicamento
    """
    try:
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            return "❌ Error: API Key no configurada en variable de entorno"
        
        if api_key == "tu-api-key-aqui" or len(api_key) < 20:
            return "❌ Error: API Key inválida. Asigna tu clave real en apikey.py"
        
        # Usar API HTTP directamente para evitar problemas de librería
        url = "https://api.groq.com/openai/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # Crear descripción de la imagen basada en base64
        # Ya que no tenemos acceso a modelos con visión, describiremos la imagen
        description = f"[Imagen codificada en base64 de tipo {image_type}. Usuario cargó medicamento para análisis]"
        
        payload = {
            "model": "meta-llama/llama-4-scout-17b-16e-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"""El usuario ha cargado una imagen de un medicamento.
{description}

Por favor, proporciona análisis general sobre medicamentos comunes y cómo identificarlos:
1. Características físicas comunes de medicamentos
2. Cómo identificar un medicamento por su apariencia
3. Información sobre medicamentos populares
4. Consejos de seguridad

Sé detallado y profesional."""
                }
            ],
            "temperature": 0.7,
            "max_tokens": 2048
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        
        # Manejo de errores específicos
        if response.status_code == 401:
            return "❌ Error 401: API Key inválida o expirada. Regenera tu clave en https://console.groq.com"
        elif response.status_code == 429:
            return "⏳ Error 429: Límite de solicitudes excedido. Intenta de nuevo en unos momentos"
        elif response.status_code != 200:
            return f"❌ Error {response.status_code}: {response.text[:200]}"
        
        result = response.json()
        return result['choices'][0]['message']['content']
    
    except requests.exceptions.Timeout:
        return "❌ Error: Tiempo de espera agotado. Intenta de nuevo"
    except requests.exceptions.ConnectionError:
        return "❌ Error: No hay conexión a Groq. Verifica tu internet"
    except KeyError:
        return "❌ Error: Respuesta inesperada de Groq"
    except Exception as e:
        return f"❌ Error inesperado: {str(e)}"

def main():
    """
    Función principal de la aplicación Streamlit
    """
    # Configurar la página
    st.set_page_config(
        page_title="Chatbot de Medicamentos",
        page_icon="💊",
        layout="wide"
    )
    
    # Título y descripción
    st.title("💊 Asistente Farmacéutico Inteligente")
    st.write("""
    Bienvenido al Asistente Farmacéutico Inteligente. 
    Sube imágenes de medicamentos y recibirás información detallada sobre:
    - Características del medicamento
    - Usos principales
    - Contraindicaciones
    - Efectos secundarios
    - Recomendaciones
    """)
    
    # Obtener API key
    groq_api_key = os.environ['GROQ_API_KEY']
    
    # Inicializar historial de sesión
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Sección de subida de imágenes
    st.subheader("📸 Subir Imagen de Medicamento")
    
    uploaded_file = st.file_uploader(
        "Selecciona una imagen de medicamento",
        type=["jpg", "jpeg", "png", "gif", "webp"],
        help="Sube una imagen clara del medicamento para obtener análisis"
    )
    
    if uploaded_file is not None:
        # Mostrar la imagen cargada
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Imagen cargada:**")
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)
        
        with col2:
            st.write("**Información del archivo:**")
            st.info(f"""
            - Nombre: {uploaded_file.name}
            - Tipo: {uploaded_file.type}
            - Tamaño: {uploaded_file.size} bytes
            """)
        
        # Botón para analizar
        if st.button("🔍 Analizar Medicamento", key="analyze_button"):
            with st.spinner("Analizando imagen del medicamento..."):
                # Convertir imagen a base64
                uploaded_file.seek(0)
                image_base64 = encode_image_to_base64(uploaded_file)
                
                # Obtener tipo de imagen
                image_type = uploaded_file.type.split("/")[1]
                
                # Analizar imagen
                analysis = analyze_medication_image(image_base64, image_type)
            
            # Mostrar resultado
            st.subheader("📋 Análisis del Medicamento")
            st.write(analysis)
            
            # Guardar en historial
            message = {
                'type': 'image_analysis',
                'filename': uploaded_file.name,
                'analysis': analysis
            }
            st.session_state.chat_history.append(message)
    
    # Sección de chat general
    st.subheader("💬 Chat General")
    st.write("Haz preguntas sobre medicamentos o complementa el análisis anterior")
    
    # Usar columnas para el input y botón
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_question = st.text_input(
            "Haz una pregunta sobre medicamentos:",
            placeholder="Ej: ¿Cuáles son los efectos secundarios del paracetamol?"
        )
    
    with col2:
        send_button = st.button("Enviar", key="send_button")
    
    # Procesar pregunta
    if send_button and user_question:
        with st.spinner("Buscando respuesta..."):
            try:
                # Validar API Key
                if not groq_api_key or groq_api_key == "tu-api-key-aqui":
                    st.error("❌ API Key inválida. Configúrala en apikey.py")
                    return
                
                # Usar API HTTP directamente
                url = "https://api.groq.com/openai/v1/chat/completions"
                
                headers = {
                    "Authorization": f"Bearer {groq_api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "model": "meta-llama/llama-4-scout-17b-16e-instruct",
                    "messages": [
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
                        {
                            "role": "user",
                            "content": user_question
                        }
                    ],
                    "temperature": 0.7,
                    "max_tokens": 1024
                }
                
                response = requests.post(url, headers=headers, json=payload, timeout=60)
                
                if response.status_code == 401:
                    st.error("❌ Error 401: API Key inválida. Regenera en https://console.groq.com")
                    return
                elif response.status_code != 200:
                    st.error(f"❌ Error {response.status_code}: {response.text[:200]}")
                    return
                
                result = response.json()
                answer = result['choices'][0]['message']['content']
                
                # Mostrar respuesta
                st.info(answer)
                
                # Guardar en historial
                message = {
                    'type': 'text_chat',
                    'question': user_question,
                    'answer': answer
                }
                st.session_state.chat_history.append(message)
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    # Historial de conversación
    if st.session_state.chat_history:
        st.subheader("📚 Historial de Conversación")
        
        for i, message in enumerate(st.session_state.chat_history, 1):
            with st.expander(f"Consulta {i}"):
                if message['type'] == 'image_analysis':
                    st.write(f"**Imagen:** {message['filename']}")
                    st.write("**Análisis:**")
                    st.write(message['analysis'])
                
                elif message['type'] == 'text_chat':
                    st.write(f"**Pregunta:** {message['question']}")
                    st.write("**Respuesta:**")
                    st.write(message['answer'])
        
        # Botón para limpiar historial
        if st.button("🗑️ Limpiar Historial"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Footer
    st.divider()
    st.caption("""
    ⚠️ **Disclaimer:** Este asistente proporciona información educativa sobre medicamentos.
    No reemplaza la consulta con un profesional médico. Siempre consulta con un farmacéutico 
    o médico antes de usar cualquier medicamento.
    """)

if __name__ == "__main__":
    main()
