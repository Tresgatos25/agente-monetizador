from ddgs import DDGS
import time

def _buscar(query: str, max_results: int = 8) -> list:
    """Helper con 2 reintentos para evitar el vacío de DDG."""
    for intento in range(2):
        try:
            with DDGS() as ddgs:
                res = list(ddgs.text(query, max_results=max_results))
            if res:
                return res
        except Exception:
            pass
        time.sleep(1.2)
    return []

def _formatear(results: list) -> str:
    out = []
    for r in results:
        out.append(
            f"• {r.get('title','')}\n  {r.get('href','')}\n  {r.get('body','')[:180]}...\n"
        )
    return "\n".join(out)

def buscar_oportunidades_remotas(query: str) -> str:
    """Oportunidades freelance/remotas (seguridad alimentaria + farmacovigilancia)."""
    queries = [
        f"{query} freelance remoto",
        "pharmacovigilance remote jobs",
        "food safety consultant remote LATAM",
        "farmacovigilancia remoto empleo",
    ]
    vistos, out = set(), []
    for q in queries:
        for r in _buscar(q):
            url = r.get("href", "")
            if url and url not in vistos:
                vistos.add(url)
                out.append(r)
    return _formatear(out) if out else "No se encontraron resultados."

def generar_contenido_vibes(tema: str) -> str:
    """Plantilla de guion con 'vibes' para redes."""
    return (
        f"🎬 GUION PARA REEL/TIKTOK — {tema}\n\n"
        f"[HOOK 3s] «¿Sabías que lo que comes o el medicamento que tomas puede estar poniendo en riesgo tu salud sin que lo sepas?»\n\n"
        f"[CUERPO 30s] Explica {tema} con lenguaje cotidiano + 1 caso real.\n\n"
        f"[CTA 5s] «Soy experto en seguridad alimentaria y farmacovigilancia. Escríbeme para asesoría por hora.»\n\n"
        f"#Farmacovigilancia #SeguridadAlimentaria #SaludPublica #ElSalvador"
    )

def buscar_regente_el_salvador(query: str = "regente farmacia") -> str:
    """Regente farmacéutico / farmacia en El Salvador."""
    queries = [
        f"{query} empleo El Salvador",
        f"{query} vacante San Salvador",
        "regente farmacéutico El Salvador oferta",
        "técnico farmacia trabajo El Salvador",
    ]
    vistos, out = set(), []
    for q in queries:
        for r in _buscar(q):
            url = r.get("href", "")
            if url and url not in vistos:
                vistos.add(url)
                out.append(r)
    return _formatear(out) if out else ("No salieron ofertas de regente ahora. "
        "Revisa Computrabajo.com.sv / OpcionTrabajo.com.sv manualmente.")

def buscar_farmacia_remoto(query: str = "farmacia remoto") -> str:
    """Farmacia / telefarmacia / farmacovigilancia remoto."""
    queries = [
        "trabajo remoto farmacia farmacéutico",
        "empleo remoto farmacovigilancia",
        "remote pharmacy jobs work from home",
        "pharmacovigilance remote jobs",
        "telefarmacia remoto empleo",
        "seguridad alimentaria remoto consultoría",
    ]
    vistos, out = set(), []
    for q in queries:
        for r in _buscar(q):
            url = r.get("href", "")
            if url and url not in vistos:
                vistos.add(url)
                out.append(r)
    return _formatear(out) if out else ("No salieron ofertas de farmacia remoto hoy. "
        "Revisa Indeed / FlexJobs / LinkedIn manualmente.")
