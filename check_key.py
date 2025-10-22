from apikey import groq_apikey
print("API Key cargada:", groq_apikey[:20] + "..." if len(groq_apikey) > 20 else "MUY CORTA")
print("Longitud:", len(groq_apikey))
