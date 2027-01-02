# La Bandita 275 · El proceso técnico que produce esta pieza (y cómo se prueba)

*Por dentro: de la pieza vieja del archivo a la publicación validada. Con el diagrama, los comandos y lo que cada prueba comprueba.*

---

## 1 · El diagrama del flujo

```
archivo viejo (HTML)
   │  extraer texto
   ▼
_trabajo/vieja-NN.txt  ──►  partes/NNN-tema.md  ──►  ensamblar (cabecera + partes + cierre)
   │  re-verificar datos hoy                           │  wc -m
   │  (API de GitHub, MusicBrainz…)                    ▼
   │                                       publicaciones/NN-tema.md
   │                                                  │  validar_publicacion.py (13 comprobaciones)
   │                                                  │  revisar_contenido.py (ortografía, tonos, emojis, puntos)
   │                                                  ▼
   │                                       variantes: META (0 enlaces) · PRIVADA (confianza)
   ▼                                                  │
datos fechados en la pieza            ◄────────────────┘  comparar.py --sincronizar subir (lectura de vuelta)
```

## 2 · Los comandos, uno por uno

```bash
# 1. validar el molde (13 comprobaciones + rango)
python3 herramientas/validar_publicacion.py publicaciones/15-grabar-llamadas.md

# 2. comprobar el contenido (ortografía es, tonos, emojis, puntos)
python3 herramientas/revisar_contenido.py publicaciones/15-grabar-llamadas.md

# 3. clasificar los enlaces por riesgo
python3 herramientas/clasificar_enlaces_meta.py publicaciones/15-grabar-llamadas.md

# 4. generar las tres variantes
python3 herramientas/generar_variantes.py publicaciones/15-grabar-llamadas.md

# 5. subir y leer de vuelta
python3 herramientas/comparar.py --repo Alex17273747576777/guia-bandita --carpeta ~/projects/guia-bandita --sincronizar subir
```

## 3 · Qué comprueba cada prueba (resumen)

| Prueba | Comprueba | Puede fallar |
|---|---|---|
| molde | cabecera, mapa real, firma, meme, remate, fichas, enlaces, longitud, secciones nuevas | sí (se probó con sabotajes) |
| contenido | ortografía con aspell-es, 6 tonos, emojis declarados, puntos que no forman enlaces | sí (10 pruebas) |
| enlaces | SEGURO / REVISAR / ALTO RIESGO por dominio | sí (casos en la tabla) |
| variantes | Meta 0 enlaces y sin dominios; privada solo confianza | sí (C22) |

## 4 · Lo que este proceso NO garantiza

- No garantiza que el contenido sea *útil*: eso lo decide el lector.
- No audita los binarios de las apps que cita.
- No mide leyes ni países concretos: orienta y avisa.

## 5 · Por qué el proceso importa

Una pieza sin proceso es una opinión con buen formato. Con proceso: cada cifra tiene comando, cada afirmación una prueba, y cada hueco su declaración. Es la diferencia entre creer y poder comprobar.

## 6 · En esta casa (medido el 17-dic)

- El clasificador de enlaces se reescribió en Rust: **82 ms frente a 732 ms** en Python sobre 2,2 MB, salida idéntica.
- Las herramientas del taller: 26 ficheros subidos y leídos de vuelta.
- La guía: 15 publicaciones, 12 en rango, 1 corta por hechos, 2 en curso.

## 7 · Ejercicio de hoy

Elige una afirmación de esta pieza y sigue su rastro: ¿de qué comando o tabla sale? Escríbelo:
Afirmación: ______ → Fuente: ______
