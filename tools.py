from ddgs import DDGS

def buscar_oportunidades_remotas(query: str) -> str:
    """Busca oportunidades freelance/remotas reales."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(f"{query} freelance remoto", max_results=8))
    except Exception as e:
        return f"Error en búsqueda: {e}"
    if not results:
        return "No se encontraron resultados."
    out = []
    for r in results:
        out.append(
            f"• {r.get('title','')}\n  {r.get('href','')}\n  {r.get('body','')[:160]}...\n"
        )
    return "\n".join(out)

def generar_contenido_vibes(tema: str) -> str:
    """Devuelve una plantilla de guion con 'vibes' para redes."""
    return (
        f"🎬 GUION PARA REEL/TIKTOK — {tema}\n\n"
        f"[HOOK 3s] «¿Sabías que lo que comes puede estar poniendo en riesgo tu salud sin que lo sepas?»\n\n"
        f"[CUERPO 30s] Explica {tema} con lenguaje cotidiano + 1 caso real.\n\n"
        f"[CTA 5s] «Soy experto en seguridad alimentaria. Escríbeme para asesoría por hora.»\n\n"
        f"#Farmacovigilancia #SeguridadAlimentaria #SaludPublica #ElSalvador"
    )
