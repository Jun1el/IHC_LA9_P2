"""
🏥 CHATBOT DE MEDICAMENTOS CON VISIÓN
Análisis de imágenes de medicamentos usando Google Gemini (visión)
Chat general y respuestas farmacéuticas usando Groq
"""

import streamlit as st
import os
import base64
from io import BytesIO
from PIL import Image
import requests
import json
import google.generativeai as genai

# Importar API keys
from apikey_gemini import groq_apikey, gemini_apikey

# ==================== CONFIGURACIÓN ====================

# Configurar página
st.set_page_config(
    page_title="💊 Análisis de Medicamentos",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configurar estilos
st.markdown("""
    <style>
    body {
        background-color: #f0f8f5;
    }
    .stTitle {
        color: #1e7e5d;
    }
    </style>
""", unsafe_allow_html=True)

# Configurar Gemini
genai.configure(api_key=gemini_apikey)

# ==================== PROMPTS ====================

SYSTEM_PROMPT = """Eres un experto farmacéutico y médico. Tu especialidad es:
1. Identificar medicamentos a partir de imágenes
2. Proporcionar información sobre características, usos y contraindiciones
3. Dar consejos de seguridad
4. Responder preguntas sobre medicamentos

Sé preciso, detallado y siempre recomienda consultar con un profesional médico."""

# ==================== FUNCIONES ====================

def encode_image_to_base64(image_file):
    """Convierte una imagen a base64"""
    return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_medication_with_gemini(image_data):
    """
    Analiza una imagen de medicamento usando Google Gemini (con visión real)
    
    Args:
        image_data: Datos de imagen en base64 o PIL Image
        
    Returns:
        str: Análisis del medicamento
    """
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        prompt = f"""Analiza detalladamente esta imagen de medicamento y proporciona:

1. **Identificación del Medicamento**: ¿Qué medicamento es? (nombre comercial y principio activo)
2. **Características Físicas**: Describe forma, color, tamaños, marcas o inscripciones
3. **Usos Principales**: ¿Para qué se utiliza?
4. **Dosis Recomendada**: ¿Cuál es la dosis típica?
5. **Contraindicaciones**: ¿Quién NO debe tomarlo?
6. **Efectos Secundarios**: ¿Cuáles son los efectos secundarios comunes?
7. **Advertencias Especiales**: Información importante de seguridad
8. **Recomendación Final**: Consulta siempre con un profesional de salud

Sé específico y profesional en tu respuesta."""

        # Usar la imagen directamente
        if isinstance(image_data, Image.Image):
            response = model.generate_content([prompt, image_data])
        else:
            # Si es bytes, convertir a imagen
            response = model.generate_content([prompt, image_data])
        
        return response.text
        
    except Exception as e:
        return f"❌ Error al analizar con Gemini: {str(e)}"

def chat_with_groq(question, conversation_history=[]):
    """
    Realiza chat general usando Groq
    
    Args:
        question: Pregunta del usuario
        conversation_history: Historial de conversación
        
    Returns:
        str: Respuesta del modelo
    """
    try:
        # Preparar historial de mensajes
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]
        
        # Agregar historial
        for msg in conversation_history[-5:]:  # Últimos 5 mensajes
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        # Agregar pregunta actual
        messages.append({
            "role": "user",
            "content": question
        })
        
        # Llamar a Groq API
        url = "https://api.groq.com/openai/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {groq_apikey}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "meta-llama/llama-4-scout-17b-16e-instruct",
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 1024
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        
        # Manejo de errores
        if response.status_code == 401:
            return "❌ Error 401: API Key inválida. Regenera en https://console.groq.com"
        elif response.status_code == 429:
            return "⏳ Error 429: Límite de solicitudes excedido. Intenta más tarde"
        elif response.status_code != 200:
            return f"❌ Error {response.status_code}: {response.text[:200]}"
        
        result = response.json()
        return result['choices'][0]['message']['content']
        
    except requests.exceptions.Timeout:
        return "❌ Error: Tiempo de espera agotado"
    except Exception as e:
        return f"❌ Error: {str(e)}"

# ==================== INTERFAZ STREAMLIT ====================

# Header
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.markdown("<h1 style='text-align: center; color: #1e7e5d;'>💊 CHATBOT DE MEDICAMENTOS</h1>", 
                unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #555;'>Análisis inteligente de medicamentos con visión artificial</p>", 
                unsafe_allow_html=True)

st.markdown("---")

# Tabs
tab1, tab2 = st.tabs(["📷 Análisis de Imágenes", "💬 Chat General"])

# ==================== TAB 1: ANÁLISIS DE IMÁGENES ====================

with tab1:
    st.subheader("📋 Análisis de Medicamentos por Imagen")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.write("**Carga una imagen de tu medicamento:**")
        uploaded_file = st.file_uploader(
            "Selecciona una imagen (JPG, PNG, GIF, WebP)",
            type=["jpg", "jpeg", "png", "gif", "webp"],
            key="image_upload"
        )
    
    with col2:
        st.write("**O ingresa URL de una imagen:**")
        image_url = st.text_input("URL de imagen", key="image_url")
    
    # Botón para analizar
    if st.button("🔍 Analizar Medicamento", key="analyze_btn", type="primary"):
        if uploaded_file:
            # Procesar archivo cargado
            image = Image.open(uploaded_file)
            st.image(image, caption="Imagen cargada", use_column_width=True)
            
            with st.spinner("🤖 Analizando imagen con Gemini Vision..."):
                analysis = analyze_medication_with_gemini(image)
            
            st.markdown("### 📊 Resultados del Análisis")
            st.info(analysis)
            
        elif image_url:
            # Procesar URL
            try:
                response = requests.get(image_url, timeout=10)
                image = Image.open(BytesIO(response.content))
                st.image(image, caption="Imagen cargada", use_column_width=True)
                
                with st.spinner("🤖 Analizando imagen con Gemini Vision..."):
                    analysis = analyze_medication_with_gemini(image)
                
                st.markdown("### 📊 Resultados del Análisis")
                st.info(analysis)
                
            except Exception as e:
                st.error(f"❌ Error al cargar URL: {str(e)}")
        else:
            st.warning("⚠️ Por favor, carga una imagen o proporciona una URL")

# ==================== TAB 2: CHAT GENERAL ====================

with tab2:
    st.subheader("💬 Chat Farmacéutico General")
    st.write("Haz preguntas sobre medicamentos, dosis, efectos secundarios, etc.")
    
    # Inicializar historial en session state
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Mostrar historial
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f"**👤 Tú:** {msg['content']}")
        else:
            st.markdown(f"**🤖 Asistente:** {msg['content']}")
        st.markdown("---")
    
    # Función para procesar la pregunta
    def handle_send():
        user_question = st.session_state.user_input
        
        if user_question.strip():
            # Agregar pregunta al historial
            st.session_state.chat_history.append({
                "role": "user",
                "content": user_question
            })
            
            # Obtener respuesta
            response = chat_with_groq(user_question, st.session_state.chat_history)
            
            # Agregar respuesta al historial
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })
            
            # Limpiar input
            st.session_state.user_input = ""
    
    # Input de usuario con callback
    col1, col2 = st.columns([4, 1])
    
    with col1:
        st.text_input(
            "Escribe tu pregunta...",
            key="user_input",
            placeholder="Ej: ¿Cuáles son los efectos secundarios del paracetamol?",
            on_change=handle_send
        )
    
    with col2:
        st.button("📤 Enviar", key="send_btn", type="primary", on_click=handle_send)

# ==================== SIDEBAR ====================

st.sidebar.markdown("---")
st.sidebar.title("ℹ️ Información")

st.sidebar.markdown("""
### 🎯 Características
- ✅ **Visión Artificial**: Gemini Vision analiza imágenes
- ✅ **Chat Inteligente**: Responde preguntas con Groq
- ✅ **Información Farmacéutica**: Detalles completos de medicamentos
- ✅ **Gratuito**: Usando APIs gratis

### 🔧 Modelos Utilizados
- **Imágenes**: Google Gemini 2.0 Flash (Visión)
- **Chat**: Llama 4 Scout (Groq)

### ⚠️ Disclaimer
Esta app es educativa. Siempre consulta con un profesional de salud.

### 🚀 Versión
v1.0 - Con Gemini Vision
""")

st.sidebar.markdown("---")
st.sidebar.write("💊 Creado para análisis farmacéutico")
