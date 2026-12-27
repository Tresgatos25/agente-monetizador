from langchain.tools import tool
from duckduckgo_search import DDGS

@tool
def buscar_oportunidades_remotas(query: str) -> str:
    """Busca oportunidades freelance/remotas de seguridad alimentaria o farmacovigilancia."""
    keywords = f"{query} freelance remoto seguridad alimentaria farmacovigilancia"
    with DDGS() as ddgs:
        results = list(ddgs.text(keywords, max_results=8))
    
    salidas = []
    for r in results:
        salidas.append(f"• {r['title']}\n  {r['href']}\n  {r['body'][:150]}...\n")
    return "\n".join(salidas) if salidas else "No se encontraron resultados."

@tool
def generar_contenido_vibes(tema: str) -> str:
    """Genera un guion corto con 'vibes' para redes sociales sobre un tema técnico."""
    return f"""🎬 GUION PARA REEL/TIKTOK - {tema}

[HOOK - 3 seg]
"¿Sabías que lo que comes/pueden estar poniendo en riesgo tu salud sin que lo sepas?"

[CUERPO - 30 seg]
Explicación clara del tema técnico con lenguaje cotidiano.
Ejemplo real o caso de estudio.

[CTA - 5 seg]
"Soy [Tu Nombre], experto en seguridad alimentaria. Escríbeme para asesoría por hora."

#Farmacovigilancia #SeguridadAlimentaria #SaludPublica #ElSalvador
"""
