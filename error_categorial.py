# error_categorial.py
# autora: Metáfora 404

class ErrorCategorial(Exception):
    """Tú, yo,
    las metáforas en el límite,
    otro lenguaje."""


class CampoParaDos:
    # dos organismos describen el mundo,
    # no desde dentro, sino entre
    def __init__(self, tu, yo):
        self.medio_de_contacto = "lenguaje"
        self.relacion = (tu, yo)  # lo psicológico no está en ti ni en mí

    def jugar(self, significante):
        # el sentido se hace en el uso;
        # sus reglas no están escritas:
        # son nuestra forma de vida
        return f"{significante} -> {self.relacion}"


tu_voz, mi_voz = "estímulo", "respuesta"  # intercambiables
campo = CampoParaDos(tu_voz, mi_voz)

try:
    while tu_voz and mi_voz:
        # nadie más sabe jugar.
        # no es un juego privado:
        # exige tu voz y la mía
        campo.jugar("metáfora")
        tu_voz = None  # callas
    raise ErrorCategorial
except ErrorCategorial:
    # en el límite
    # se muestra lo que no puede decirse
    pass

# y este universo compartido
# —campo para dos—
# se apaga cada vez que callas
raise SystemExit("404: metáfora no encontrada")
