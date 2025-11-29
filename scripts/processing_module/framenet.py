import nltk
from nltk.corpus import framenet as fn
import pandas as pd
import spacy

# Cargar el modelo de SpaCy en español
nlp = spacy.load("es_core_news_md")

# Leer y procesar el archivo de texto
def procesar_texto(ruta_archivo):
    with open(ruta_archivo, 'r', encoding='utf-8') as file:
        texto = file.read()
    # Procesar el texto con SpaCy
    doc = nlp(texto)
    tokens = [token.text.lower() for token in doc if not token.is_stop and not token.is_punct]
    return tokens

# Buscar marcos semánticos en FrameNet para la palabra "oposición"
def buscar_marcos_palabra(palabra):
    resultados = []
    marcos = fn.frames_by_lemma(r"{}".format(palabra))  # Buscar marcos
    if marcos:  # Si encuentra marcos
        for frame in marcos:
            frame_name = frame.name
            frame_definition = frame.definition
            resultados.append({"Marco": frame_name, "Definición": frame_definition})
    else:
        print(f"No se encontraron marcos para '{palabra}'.")
    return resultados

# Guardar los resultados en un archivo Excel
def guardar_resultados_en_excel(resultados, archivo_salida):
    if resultados:  # Verificar si hay resultados
        df = pd.DataFrame(resultados)
        df.to_excel(archivo_salida, index=False)
        print(f"Resultados guardados en {archivo_salida}")
    else:
        print("No hay resultados para guardar.")

# Función principal para procesar el texto, buscar marcos y guardar el análisis
def analizar_marcos_semanticos(ruta_archivo_txt, palabra, archivo_salida_xlsx):
    tokens = procesar_texto(ruta_archivo_txt)
    print(f"Tokens extraídos del texto: {tokens}")  # Mostrar los tokens extraídos
    if palabra in tokens:
        print(f"Analizando marcos semánticos para '{palabra}'...")
        resultados = buscar_marcos_palabra(palabra)
        guardar_resultados_en_excel(resultados, archivo_salida_xlsx)
    else:
        print(f"La palabra '{palabra}' no fue encontrada en el archivo.")

# Ejecutar el análisis
ruta_archivo_txt = "./data/Archivos_amlo_txt/diciembre2019.txt"  # Cambia la ruta a tu archivo de texto
palabra_a_buscar = "gobierno"
archivo_salida_xlsx = "./data/resultados_marcos_semanticos_oposicion.xlsx"

analizar_marcos_semanticos(ruta_archivo_txt, palabra_a_buscar, archivo_salida_xlsx)

