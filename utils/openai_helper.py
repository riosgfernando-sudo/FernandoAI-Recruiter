from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

def analizar_vacante(texto):
    prompt = f"""
Eres un reclutador experto.

Analiza esta vacante para Fernando Ríos, quien tiene experiencia en:
análisis financiero, SAP Business One, Power BI, reportes financieros,
inventarios, costos, KPIs y análisis de datos.

Devuelve:
- Resumen de la vacante
- Compatibilidad estimada en porcentaje
- Fortalezas de Fernando
- Brechas o puntos débiles
- Recomendación final: Aplicar / Aplicar si se adapta CV / No aplicar

Vacante:
{texto}
"""

    respuesta = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return respuesta.text