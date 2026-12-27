import requests
import streamlit as st
from ddgs import DDGS

def _adzuna(country, what, remote=False):
    app_id = st.secrets.get("ADZUNA_APP_ID")
    app_key = st.secrets.get("ADZUNA_APP_KEY")
    if not app_id or not app_key:
        return "⚠️ Faltan ADZUNA_APP_ID / ADZUNA_APP_KEY en Secrets."
    url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/1"
    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what": what,
        "results_per_page": 10,
        "content-type": "application/json",
    }
    if remote:
        params["remote"] = "true"
    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        return f"Error Adzuna: {e}"
    out = []
    for j in data.get("results", []):
        title = j.get("title", "")
        link = j.get("redirect_url", "")
        comp = j.get("company", {}).get("display_name", "")
        loc = j.get("location", {}).get("display_name", "")
        sal = j.get("salary_min", "")
        desc = (j.get("description", "") or "")[:160]
        line = f"• [{title}]({link}) — {comp} — {loc}"
        if sal:
            line += f" — ${sal}/año"
        line += f"\n  {desc}...\n"
        out.append(line)
    return "\n".join(out) if out else "Adzuna no devolvió resultados para esa búsqueda."

def buscar_oportunidades_remotas(query: str) -> str:
    """Oportunidades remotas de farmacovigilancia + seguridad alimentaria (Adzuna global)."""
    a = _adzuna("us", "pharmacovigilance", remote=True)
    b = _adzuna("us", "food safety", remote=True)
    return (a + "\n" + b) if (a and b) else "No se encontraron resultados."

def buscar_farmacia_remoto(query: str = "farmacia remoto") -> str:
    """Farmacia / telefarmacia / farmacovigilancia remoto (Adzuna US + UK)."""
    a = _adzuna("us", "pharmacy", remote=True)
    b = _adzuna("gb", "pharmacovigilance", remote=True)
    return (a + "\n" + b) if (a and b) else "No se encontraron resultados."

def buscar_regente_el_salvador(query: str = "regente farmacia") -> str:
    """Regente en El Salvador (Adzuna no cubre SV → DDG con fallback)."""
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
                results = list(ddgs.text(q, max_results=6))
            for r in results:
                url = r.get("href", "")
                if not url or url in vistos:
                    continue
                vistos.add(url)
                out.append(f"• {r.get('title','')}\n  {url}\n  {r.get('body','')[:180]}...\n")
    except Exception as e:
        return f"Error en búsqueda: {e}"
    if not out:
        return ("No salieron ofertas de regente ahora. "
                "Revisa Computrabajo.com.sv / OpcionTrabajo.com.sv manualmente.")
    return "\n".join(out)

def generar_contenido_vibes(tema: str) -> str:
    """Plantilla de guion con 'vibes' para redes."""
    return (
        f"🎬 GUION PARA REEL/TIKTOK — {tema}\n\n"
        f"[HOOK 3s] «¿Sabías que lo que comes o el medicamento que tomas puede estar poniendo en riesgo tu salud sin que lo sepas?»\n\n"
        f"[CUERPO 30s] Explica {tema} con lenguaje cotidiano + 1 caso real.\n\n"
        f"[CTA 5s] «Soy experto en seguridad alimentaria y farmacovigilancia. Escríbeme para asesoría por hora.»\n\n"
        f"#Farmacovigilancia #SeguridadAlimentaria #SaludPublica #ElSalvador"
    )
