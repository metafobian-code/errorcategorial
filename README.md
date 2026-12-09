# Kernel panic

## Error categorial

Un poema escrito en dos idiomas: en verso y en Python.

Conceptos que no deberían mezclarse y que, aun así, se entienden.

**Léelo en negro:** https://metafobian-code.github.io/errorcategorial/

## El poema

> Tú, yo,
> las metáforas en el límite,
> otro lenguaje.
>
> Dos organismos describen el mundo,
> no desde dentro, sino entre:
> el lenguaje como medio de contacto,
> tu función estímulo, mi función respuesta,
> intercambiables.
> Habitamos un solo campo;
> lo psicológico no está en ti ni en mí,
> sino en la relación.
>
> El sentido de los significantes
> se hace en el uso,
> en el juego que jugamos.
> Sus reglas no están escritas:
> son nuestra forma de vida.
>
> Nadie más sabe jugar.
> No es un juego privado:
> exige tu voz y la mía.
> En el límite
> se muestra lo que no puede decirse.
>
> Y este universo compartido
> —campo para dos—
> se apaga cada vez que callas.

## El código

```python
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
```

## Córrelo tú

Copia el código, pégalo en Python y ejecútalo.

¿No tienes Python instalado? Pégalo en cualquier intérprete de Python en línea.

O pídele a una IA que lo ejecute por ti: pégale el código y escribe «ejecuta este código y dime cómo termina». El poema también puede correr en otra mente.

O descarga el archivo y escribe:

```bash
python3 error_categorial.py
```

Lo que pase al final es parte del poema.

---

*Metáfora 404*
