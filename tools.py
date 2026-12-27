from ddgs import DDGS

def buscar_oportunidades_remotas(query: str) -> str:
    """Busca oportunidades freelance/remotas de seguridad alimentaria o farmacovigilancia."""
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
    """Devuelve una plantilla de guion con 'vibes' para redes (seguridad alimentaria / farmacovigilancia)."""
    return (
        f"🎬 GUION PARA REEL/TIKTOK — {tema}\n\n"
        f"[HOOK 3s] «¿Sabías que lo que comes o el medicamento que tomas puede estar poniendo en riesgo tu salud sin que lo sepas?»\n\n"
        f"[CUERPO 30s] Explica {tema} con lenguaje cotidiano + 1 caso real.\n\n"
        f"[CTA 5s] «Soy experto en seguridad alimentaria y farmacovigilancia. Escríbeme para asesoría por hora.»\n\n"
        f"#Farmacovigilancia #SeguridadAlimentaria #SaludPublica #ElSalvador"
    )

def buscar_regente_el_salvador(query: str = "regente farmacia") -> str:
    """Busca ofertas de regente farmacéutico / regente de farmacia en El Salvador."""
    queries = [
        f'{query} empleo El Salvador site:computrabajo.com.sv',
        f'{query} vacante El Salvador site:opciontrabajo.com.sv',
        f'{query} farmacia trabajo El Salvador',
        'regente farmacéutico San Salvador oferta',
    ]
    vistos, out = set(), []
    try:
        for q in queries:
            with DDGS() as ddgs:
                results = list(ddgs.text(q, region="sv-es", max_results=6))
            for r in results:
                url = r.get("href", "")
                if not url or url in vistos:
                    continue
                vistos.add(url)
                out.append(
                    f"• {r.get('title','')}\n  {url}\n  {r.get('body','')[:180]}...\n"
                )
    except Exception as e:
        return f"Error en búsqueda: {e}"
    if not out:
        return ("No salieron ofertas de regente en este momento. "
                "Prueba con 'técnico farmacia' o revisa Computrabajo.com.sv manualmente.")
    return "\n".join(out)

def buscar_farmacia_remoto(query: str = "farmacia remoto") -> str:
    """Busca ofertas de trabajo remoto en farmacia / farmacéutico / telefarmacia."""
    queries = [
        'trabajo remoto farmacia farmacéutico',
        'empleo remoto farmacovigilancia',
        'remote pharmacy jobs work from home',
        'telefarmacia remoto empleo',
        'farmacovigilancia remoto LATAM',
        'pharmacovigilance remote jobs',
        'seguridad alimentaria remoto consultoría',
    ]
    vistos, out = set(), []
    try:
        for q in queries:
            with DDGS() as ddgs:
                results = list(ddgs.text(q, max_results=6))
            for r in results:
                url = r.get("href", "")
                if not url or url in vistos:
                    continue
                vistos.add(url)
                out.append(
                    f"• {r.get('title','')}\n  {url}\n  {r.get('body','')[:180]}...\n"
                )
    except Exception as e:
        return f"Error en búsqueda: {e}"
    if not out:
        return ("No salieron ofertas de farmacia remoto hoy. "
                "Prueba con 'remote pharmacist' o revisa Indeed/FlexJobs manualmente.")
    return "\n".join(out)
