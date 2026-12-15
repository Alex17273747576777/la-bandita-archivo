# Regla de longitud de las publicaciones

**Fijada el 2026-12-13 por el dueño. Ampliada el 2026-12-15: mínimo 50.000, máximo 84.000.**

| Límite | Valor |
|---|---|
| Mínimo | **50.000** caracteres |
| Máximo | **84.000** caracteres |

Nota: el rango también aplica por plataforma, y cada una tiene su tramo:
- **WhatsApp**: 50.000–84.000
- **Facebook**: **50.000–65.000** (corregido el 2026-12-15)
- **Archivo / documento**: 50.000–84.000

Si una pieza pasa del máximo de una plataforma, se parte para esa plataforma; no se recorta el contenido.

## La excepción medida de Meta (15-dic-2026)

Meta no acepta entradas de 50.000 exactos: medido, cortó la publicación 01-META en el carácter **49.166 de 50.148**. Por eso:

- Las versiones **Meta** se recortan a **48.000** (margen de ~1.100) con `herramientas/recortar_meta.py`, que quita partes enteras del cuerpo, conserva el cierre (firma, meme, notas) y declara lo omitido.
- Se validan con `--minimo 0 --maximo 48000`: en Meta el mínimo de la casa no cabe, y se declara en vez de fingir.
- Las demás redes (versiones privadas) no tienen ese problema: mantienen el rango de la casa.

Cada publicación (cada parte de la guía, cada pieza) debe quedar **dentro del rango**. Ni corta ni por encima del máximo.

## Cómo se mide (no se estima)

```bash
wc -m archivo.md        # caracteres, no bytes
cat parte-*.md | wc -m   # una publicación repartida en varias partes
```

Se mide **antes** de decir «lista». Una cifra estimada no es una cifra.

## Qué se busca con la longitud

No es rellenar: es **exhaustividad**. La guía debe ser lo más completa posible:

1. Partir de lo ya aprendido (métodos mejorados, recursos incorporados).
2. Revisar **todo lo ya enlistado**.
3. Buscar y revisar **recursos nuevos**, verificándolos hoy (enlace vivo, licencia, por qué vale).
4. Actualizar lo que envejeció: un enlace muerto se retira o se sustituye con su nota.
5. Mantener el rigor: cada recurso con su porqué y cómo se confirma.

## Estado medido hoy (2026-12-13)

- Guía de la bandita: **45.314** caracteres en 11 partes → **DENTRO del rango** (45.000–62.000).
- Se sigue ampliando hacia la exhaustividad sin pasar de 62.000: cada parte nueva se mide con `wc -m` al añadirse.

## Lo que no se hace

- No se rellena con párrafos repetidos (se detecta: el relleno es texto ya dicho).
- No se inventan recursos ni enlaces: cada uno se verifica.
- No se dice «en rango» sin `wc -m` al lado.
