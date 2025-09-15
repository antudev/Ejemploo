# Paso 1: Crear un diccionario de términos modernos
meme_dict = {
    "LOL": "Una respuesta a algo gracioso",
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Ligera desaprobación",
    "CREEPY": "Aterrador, siniestro",
    "AGGRO": "Ponerse agresivo/enojado"
}

# Paso 2: Añadir un saludo e instrucciones
print("¡Hola! Bienvenido al diccionario de palabras modernas. 😄")
print("Escribe una palabra en mayúsculas para conocer su significado.")

# Paso 3: Crear un bucle para solicitar 5 palabras
for _ in range(5):
    word = input("\nEscribe una palabra que no entiendas (¡con mayúsculas!): ")

    # Paso 4: Procesar la solicitud del usuario
    if word in meme_dict:
        print(f"{word}: {meme_dict[word]}")
    else:
        print("Lo siento, no conozco esa palabra. 🙁")

print("\n¡Gracias por usar el diccionario de palabras modernas! 🚀")
