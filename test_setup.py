"""
Script de prueba para verificar la configuración de la aplicación
Ejecuta: python test_setup.py
"""

import os
import sys

def check_imports():
    """Verifica que todas las librerías necesarias estén instaladas"""
    print("=" * 60)
    print("VERIFICANDO IMPORTACIONES")
    print("=" * 60)
    
    required_packages = {
        'streamlit': 'Streamlit',
        'groq': 'Groq SDK',
        'PIL': 'Pillow (PIL)',
    }
    
    all_good = True
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✅ {name}: Instalado correctamente")
        except ImportError:
            print(f"❌ {name}: NO instalado")
            print(f"   Instala con: pip install {package}")
            all_good = False
    
    return all_good

def check_api_key():
    """Verifica que el archivo apikey.py exista y tenga la clave"""
    print("\n" + "=" * 60)
    print("VERIFICANDO API KEY")
    print("=" * 60)
    
    try:
        from apikey import groq_apikey
        
        if groq_apikey and len(groq_apikey) > 0:
            # Mostrar parcialmente por seguridad
            key_preview = groq_apikey[:10] + "..." + groq_apikey[-5:]
            print(f"✅ API Key encontrada: {key_preview}")
            return True
        else:
            print("❌ API Key está vacía")
            return False
            
    except ImportError:
        print("❌ Archivo apikey.py no encontrado")
        print("   Crea el archivo apikey.py con:")
        print("   groq_apikey = 'tu-clave-aqui'")
        return False

def check_paracetamol_image():
    """Verifica que la imagen de prueba exista"""
    print("\n" + "=" * 60)
    print("VERIFICANDO IMAGEN DE PRUEBA")
    print("=" * 60)
    
    if os.path.exists('Paracetamol.png'):
        size = os.path.getsize('Paracetamol.png')
        print(f"✅ Paracetamol.png encontrado ({size} bytes)")
        return True
    else:
        print("⚠️ Paracetamol.png no encontrado")
        print("   Aunque puedes cargar otras imágenes de medicamentos")
        return True  # No es crítico

def check_app_file():
    """Verifica que el archivo de la aplicación exista"""
    print("\n" + "=" * 60)
    print("VERIFICANDO ARCHIVO DE APLICACIÓN")
    print("=" * 60)
    
    if os.path.exists('app_medicamentos.py'):
        size = os.path.getsize('app_medicamentos.py')
        print(f"✅ app_medicamentos.py encontrado ({size} bytes)")
        return True
    else:
        print("❌ app_medicamentos.py no encontrado")
        return False

def test_groq_connection():
    """Intenta conectar con Groq para verificar API key"""
    print("\n" + "=" * 60)
    print("PROBANDO CONEXIÓN CON GROQ")
    print("=" * 60)
    
    try:
        from groq import Groq
        from apikey import groq_apikey
        
        client = Groq(api_key=groq_apikey)
        
        # Hacer una llamada simple de prueba
        completion = client.chat.completions.create(
            model="llama-4-scout-vision-latest",
            messages=[
                {
                    "role": "user",
                    "content": "Responde solo con 'OK'"
                }
            ],
            max_tokens=10,
        )
        
        response = completion.choices[0].message.content
        if response:
            print(f"✅ Conexión exitosa con Groq")
            print(f"   Respuesta: {response}")
            print(f"   Modelo: llama-4-scout-vision-latest")
            return True
        else:
            print("❌ Respuesta vacía de Groq")
            return False
            
    except Exception as e:
        print(f"❌ Error conectando con Groq:")
        print(f"   {str(e)}")
        return False

def print_summary(results):
    """Imprime un resumen de los resultados"""
    print("\n" + "=" * 60)
    print("RESUMEN")
    print("=" * 60)
    
    total = len(results)
    passed = sum(results.values())
    failed = total - passed
    
    print(f"✅ Verificaciones pasadas: {passed}/{total}")
    print(f"❌ Verificaciones fallidas: {failed}/{total}")
    
    if failed == 0:
        print("\n🎉 ¡TODO ESTÁ CONFIGURADO CORRECTAMENTE!")
        print("\nPuedes iniciar la aplicación con:")
        print("  streamlit run app_medicamentos.py")
    else:
        print("\n⚠️ Hay algunos problemas a resolver")
        print("Lee los mensajes anteriores para más detalles")
    
    print("=" * 60)

def main():
    """Función principal"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + "VERIFICADOR DE CONFIGURACIÓN - Asistente Farmacéutico".center(58) + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n")
    
    results = {
        'Importaciones': check_imports(),
        'API Key': check_api_key(),
        'Archivo app': check_app_file(),
        'Imagen de prueba': check_paracetamol_image(),
        'Conexión Groq': test_groq_connection(),
    }
    
    print_summary(results)
    
    # Retornar código de salida
    return 0 if sum(results.values()) == len(results) else 1

if __name__ == "__main__":
    sys.exit(main())
