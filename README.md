# 💊 Chatbot Inteligente de Análisis de Medicamentos

## 📋 Descripción General

Aplicación web con **Streamlit** que combina **Google Gemini Vision** (análisis de imágenes) y **Groq Llama 4 Scout** (chat farmacéutico) para proporcionar análisis profesional de medicamentos.

**Capacidades:**
- 📷 **Visión Real**: Reconoce específicamente cada medicamento en imágenes
- 💬 **Chat Inteligente**: Responde preguntas farmacéuticas detalladas
- ⚡ **Velocidad**: Respuestas instantáneas sin bucles infinitos
- 🎨 **Interfaz Limpia**: Diseño profesional y fácil de usar

---

## 🚀 Inicio Rápido

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar API Keys

Crea `apikey_gemini.py`:
```python
# Groq API Key (para chat general)
groq_apikey = "gsk_XXXXXXXXXXXXXXXXXXXXXXXXXX"

# Google Gemini API Key (para análisis de imágenes con visión)
gemini_apikey = "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
```

**Obtén tus claves:**
- 🔑 **Groq**: https://console.groq.com/keys
- 🔑 **Gemini**: https://ai.google.dev

### 3. Ejecutar

```bash
streamlit run app_medicamentos_gemini.py
```

### 4. Abrir en navegador

```
http://localhost:8501
```

---

## 📸 Cómo Usar

### Tab 1: Análisis de Imágenes 📷

1. Sube una imagen de medicamento o proporciona URL
2. Haz clic en "🔍 Analizar Medicamento"
3. Recibe análisis detallado:
   - Identificación del medicamento
   - Características físicas
   - Usos principales
   - Dosis recomendada
   - Contraindicaciones
   - Efectos secundarios
   - Advertencias especiales

### Tab 2: Chat General 💬

1. Escribe tu pregunta
2. Presiona Enter o haz clic en "📤 Enviar"
3. Recibe respuesta instantánea

---

## 🔧 Tecnología

| Función | Modelo | Proveedor |
|---------|--------|-----------|
| **Visión** | Gemini 2.0 Flash | Google |
| **Chat** | Llama 4 Scout | Groq |
| **Frontend** | Streamlit | Python |

---

## 📁 Archivos

- `app_medicamentos_gemini.py` - 🎯 App Principal
- `apikey_gemini.py` - 🔑 API Keys
- `requirements.txt` - 📦 Dependencias
- `Paracetamol.png` - 📷 Imagen de prueba
- `README_FINAL.md` - 📖 Documentación Completa

---

## 💡 Ejemplos de Preguntas

- "¿Cuáles son los efectos secundarios del paracetamol?"
- "¿Puedo tomar esto si estoy embarazada?"
- "¿Cuál es la dosis recomendada para adultos?"
- "¿Qué medicamentos no debo combinar?"

---

## ⚠️ Disclaimer Importante

**⚠️ INFORMACIÓN EDUCATIVA ÚNICAMENTE**

**NO reemplaza:**
- ❌ Consulta médica profesional
- ❌ Diagnóstico de especialista
- ❌ Receta médica
- ❌ Asesoramiento farmacéutico personal

**SIEMPRE consulta con un profesional de salud**

---

## 🎯 Características

✅ Análisis de imágenes con visión real  
✅ Identifica medicamentos automáticamente  
✅ Chat farmacéutico inteligente  
✅ Historial de conversaciones  
✅ Interface limpia y profesional  
✅ Sin bucles infinitos  
✅ Respuestas instantáneas  

---

## 📞 Soporte

- 🔧 **Groq**: https://console.groq.com/docs
- 🤖 **Gemini**: https://ai.google.dev/docs
- 📚 **Streamlit**: https://docs.streamlit.io

---

**Versión**: 1.0 ✅  
**Estado**: Completo y Funcional  

**¡Listo para usar!** Carga una imagen de medicamento. 💊✨
