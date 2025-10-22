#!/usr/bin/env python
"""
Script para verificar que la API Key esté correcta
"""

import os
import sys

try:
    from apikey import groq_apikey
    
    print("=" * 60)
    print("VERIFICACIÓN DE API KEY")
    print("=" * 60)
    
    if not groq_apikey or groq_apikey == "tu-api-key-aqui":
        print("❌ ERROR: apikey.py no tiene una clave real")
        print("   Asigna tu clave en apikey.py")
        sys.exit(1)
    
    if len(groq_apikey) < 20:
        print("❌ ERROR: La clave parece demasiado corta")
        print(f"   Longitud: {len(groq_apikey)} caracteres")
        sys.exit(1)
    
    # Mostrar preview seguro de la clave
    preview = groq_apikey[:10] + "..." + groq_apikey[-5:]
    print(f"✅ API Key encontrada: {preview}")
    print(f"✅ Longitud: {len(groq_apikey)} caracteres")
    
    # Probar conexión
    import requests
    
    headers = {
        "Authorization": f"Bearer {groq_apikey}",
        "Content-Type": "application/json"
    }
    
    test_payload = {
        "model": "llama-4-scout-vision-latest",
        "messages": [{"role": "user", "content": "Hola"}],
        "max_tokens": 10
    }
    
    print("\n🔍 Probando conexión a Groq API...")
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=test_payload,
        timeout=10
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ ¡Conexión exitosa!")
        print("✅ Tu API Key es válida")
    elif response.status_code == 401:
        print("❌ ERROR 401: API Key inválida o expirada")
        print("   Regenera tu clave en https://console.groq.com")
    else:
        print(f"⚠️ Código de error: {response.status_code}")
        print(f"Respuesta: {response.text}")
    
    print("=" * 60)
    
except ImportError:
    print("❌ ERROR: No se encontró archivo apikey.py")
    print("   Crea el archivo apikey.py con tu clave Groq")
    sys.exit(1)
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    sys.exit(1)
