from ddgs import DDGS

def buscar_oportunidades_remotas(query: str) -> str:
    """Intenta DDG; si falla, devuelve '' para que el modelo use su criterio."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(f"{query} freelance remoto", max_results=8))
        out = []
        for r in results:
            out.append(f"• {r.get('title','')}\n  {r.get('href','')}\n  {r.get('body','')[:160]}...\n")
        return "\n".join(out)
    except Exception:
        return ""  # vacío -> el modelo da plataformas + consejos

def generar_contenido_vibes(tema: str) -> str:
    """Plantilla base; el modelo la enriquece."""
    return (f"TEMA: {tema}. "
            "Genera 5 HOOKS distintos (3 seg), un CUERPO de 30 seg con lenguaje "
            "cotidiano + 1 caso real, un CTA de 5 seg para asesoría por hora, "
            "y 8 hashtags (incluye #ElSalvador #Farmacovigilancia #SeguridadAlimentaria).")

def empaquetar_servicios(perfil: str) -> str:
    """Base para que el modelo cree 3 servicios vendibles."""
    return (f"PERFIL: {perfil}. "
            "Crea 3 SERVICIOS vendibles por hora, sin inversión inicial. Para cada uno: "
            "nombre, a quién va dirigido, qué entregas exactamente, precio sugerido en USD/hora, "
            "y el primer paso para conseguir el cliente.")

def redactar_propuesta(oferta: str) -> str:
    """Recibe el texto/link de la oferta que pegó el usuario."""
    return (f"OFERTA ENCONTRADA POR EL USUARIO: {oferta}\n\n"
            "Redacta un correo de aplicación profesional y cercano en español para este puesto "
            "(regente / farmacovigilancia / seguridad alimentaria, desde El Salvador). "
            "Incluye: ASUNTO, saludo, párrafo de gancho (por qué encajas), "
            "3 viñetas con valor concreto, cierre con llamada a la acción y firma con [Tu Nombre]. "
            "Máximo 180 palabras. Listo para copiar y pegar.")
