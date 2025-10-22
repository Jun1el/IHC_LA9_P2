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

**O manualmente:**
```bash
pip install streamlit>=1.20.0 requests>=2.28.0 pillow>=10.0.0 google-generativeai>=0.4.0
```

### 2. Configurar API Keys

Crea el archivo `apikey_gemini.py` en la carpeta del proyecto:

```python
# 🔑 API Keys para la App de Medicamentos

# Groq API Key (para chat general)
groq_apikey = "gsk_XXXXXXXXXXXXXXXXXXXXXXXXXX"

# Google Gemini API Key (para análisis de imágenes con visión)
gemini_apikey = "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
```

**Obtén tus API Keys:**
- 🔑 **Groq**: https://console.groq.com/keys
- 🔑 **Google Gemini**: https://ai.google.dev

### 3. Ejecutar la aplicación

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

1. **Sube una imagen** de tu medicamento (JPG, PNG, GIF, WebP)
   - O proporciona una URL de imagen

2. **Haz clic en "🔍 Analizar Medicamento"**

3. **Recibe análisis detallado:**
   - ✅ Identificación del medicamento
   - ✅ Características físicas
   - ✅ Usos principales
   - ✅ Dosis recomendada
   - ✅ Contraindicaciones
   - ✅ Efectos secundarios
   - ✅ Advertencias especiales

### Tab 2: Chat General 💬

1. **Escribe tu pregunta** en el campo de entrada
2. **Presiona Enter o haz clic en "📤 Enviar"**
3. **Recibe respuesta instantánea** sobre medicamentos, dosis, efectos secundarios, etc.

---

## 🔧 Tecnología

| Componente | Herramienta | Función |
|-----------|-----------|---------|
| **Análisis de Imágenes** | Google Gemini 2.0 Flash | Visión multimodal real |
| **Chat/Respuestas** | Groq Llama 4 Scout | Procesamiento de lenguaje |
| **Frontend** | Streamlit | Interfaz web interactiva |
| **Imagen** | PIL/Pillow | Procesamiento de imágenes |

---

## 📁 Archivos del Proyecto

```
├── app_medicamentos_gemini.py    ← 🎯 App Principal
├── apikey_gemini.py               ← 🔑 Configuración de API Keys
├── requirements.txt               ← 📦 Dependencias
├── Paracetamol.png               ← 📷 Imagen de prueba
├── README_FINAL.md               ← 📖 Este archivo
└── MODELOS_DISPONIBLES_GROQ.md   ← 📚 Info de modelos
```

---

## 🧪 Pruebas

Se incluye **Paracetamol.png** para pruebas iniciales.

**Qué identificará el modelo:**
- 📋 **Nombre**: Paracetamol / Acetaminofén
- 💊 **Forma**: Tabletas redondas o cápsulas
- 🎯 **Usos**: Alivio del dolor y la fiebre
- ⚠️ **Contraindicaciones**: Enfermedad hepática, alergia
- 😓 **Efectos secundarios**: Raramente nausea o erupción
- 💉 **Dosis**: Generalmente 500-1000 mg cada 4-6 horas

---

## 💡 Ejemplos de Preguntas

**Chat General:**
- "¿Cuáles son los efectos secundarios del paracetamol?"
- "¿Puedo tomar esto si estoy embarazada?"
- "¿Cuál es la dosis recomendada para adultos?"
- "¿Qué medicamentos no debo combinar con ibuprofeno?"
- "¿Cuáles son las contraindicaciones del omeprazol?"

---

## ⚠️ Disclaimer Importante

**⚠️ ESTO ES SOLO INFORMACIÓN EDUCATIVA**

Esta aplicación **NO reemplaza:**
- ❌ Consulta médica profesional
- ❌ Diagnóstico de un especialista
- ❌ Receta médica
- ❌ Asesoramiento farmacéutico personal

**SIEMPRE consulta con un profesional de salud antes de:**
- Tomar cualquier medicamento
- Cambiar dosis
- Mezclar medicamentos
- Si tienes dudas de seguridad

---

## 🎯 Características Principales

✅ **Análisis de Imágenes**
- Reconocimiento de medicamentos mediante Gemini Vision
- Información específica del medicamento identificado

✅ **Chat Farmacéutico**
- Respuestas inteligentes sobre medicamentos
- Información sobre dosis, efectos, contraindicaciones
- Historial de conversación persistente

✅ **Interfaz Profesional**
- Tabs para organizar funciones
- Diseño limpio y fácil de usar
- Respuestas estructuradas y formatadas

✅ **Respuestas Instantáneas**
- Sin bucles infinitos
- Un click = una respuesta
- Input se limpia automáticamente

---

## 🐛 Resolución de Problemas

### Error: "API Key inválida"
- Verifica que `apikey_gemini.py` esté en la carpeta correcta
- Asegúrate de que las claves sean correctas
- Regenera las claves en los consoles respectivos

### Error: "Timeout"
- Verifica tu conexión a internet
- Intenta de nuevo en unos segundos
- Groq/Gemini pueden tener limite de rate

### Error: "Modelo no encontrado"
- Usa siempre: `gemini-2.0-flash` para Gemini
- Usa siempre: `meta-llama/llama-4-scout-17b-16e-instruct` para Groq

### La app tarda mucho
- Es normal la primera vez (carga modelos)
- Las siguientes respuestas serán más rápidas
- Gemini Vision puede tardar 3-5 segundos

---

## 📊 Requisitos del Sistema

- **Python**: 3.8 o superior
- **RAM**: Mínimo 2GB recomendado
- **Internet**: Conexión estable requerida
- **SO**: Windows, macOS, Linux

---

## 🔗 Enlaces Útiles

- 📚 **Streamlit Docs**: https://docs.streamlit.io
- 🔑 **Groq Console**: https://console.groq.com
- 🤖 **Google AI Studio**: https://ai.google.dev
- 📖 **API Groq**: https://console.groq.com/docs
- 🧠 **Gemini API**: https://ai.google.dev/docs

---

## 📝 Notas Técnicas

### Modelos Utilizados

**Google Gemini 2.0 Flash** (Visión)
- Modelo: `gemini-2.0-flash`
- Capacidad: Análisis de imágenes con visión real
- Velocidad: ⚡ Muy rápida
- Costo: Gratis (tier gratuito)

**Groq Llama 4 Scout** (Chat)
- Modelo: `meta-llama/llama-4-scout-17b-16e-instruct`
- Capacidad: Procesamiento de lenguaje natural
- Velocidad: ⚡⚡ Extremadamente rápida (100+ tokens/s)
- Costo: Gratis (tier gratuito)

---

## 🎓 Aprendizajes Clave

Este proyecto demuestra:
- ✅ Integración de múltiples APIs
- ✅ Visión artificial con Gemini
- ✅ Procesamiento de lenguaje natural con Groq
- ✅ Streamlit para interfaces web
- ✅ Manejo de estado en aplicaciones web
- ✅ Callbacks y event handling

---

## 📧 Contacto / Soporte

Para problemas específicos:
- 🔧 **Groq**: support@groq.com
- 🤖 **Google**: google-generativeai-support

---

**Versión**: 1.0 Final  
**Última actualización**: Octubre 22, 2025  
**Estado**: ✅ Completo y Funcional

---

**¡Listo para usar!** 🚀 Carga una imagen de medicamento y comienza a explorar. 💊✨
