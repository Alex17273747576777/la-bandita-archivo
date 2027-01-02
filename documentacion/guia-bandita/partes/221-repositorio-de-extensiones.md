# La Bandita 221 · El repositorio de extensiones por dentro

*La dirección que pegas en la app apunta a un índice. Qué es, qué contiene y por qué a veces «no carga».*

---

## 1 · Qué es un índice

Un fichero que lista todas las extensiones del repositorio, con sus datos:

- nombre, paquete, versión, idioma,
- URL del APK de cada una,
- firma/hash (en algunos),
- fecha de la versión.

Dos formatos típicos:
- `index.min.json` (texto, legible con `jq`).
- `index.pb` (protobuf, binario compacto).

## 2 · Por qué protobuf

Es más pequeño y más rápido de leer en el teléfono (miles de extensiones). El JSON se puede mirar a mano; el `.pb` se lee con la herramienta del proyecto.

## 3 · Qué pasa cuando «no carga»

1. La URL cambió de sitio (404).
2. El servidor está caído (5xx).
3. La extensión de la app que lo lee está vieja (no entiende el formato nuevo).
4. El índice está vacío (el repo se movió).
5. Sin red.

Diagnóstico: abre la URL en el navegador. Si responde con contenido → el problema es la app o la red; si 404 → la dirección.

## 4 · Lo que un índice NO es

- No es la app: es el catálogo.
- No garantiza que las extensiones funcionen (cada fuente se mide aparte).
- No es una aprobación: instalar extensiones de un repo desconocido es como instalar APKs desconocidos.

## 5 · La confianza

- Repo oficial del ecosistema: se usa.
- Repo comunitario: se mira quién lo mantiene y la fecha.
- Sin firmas ni fecha: sospecha.

## 6 · En esta casa (medido)

- Los tres índices del repositorio de Nox (manga `.pb`, anime `.min.json`, novela `.min.json`) respondieron 200 hoy.
- El `index.pb` se lee como binario: no se abre con el editor de texto; se usa la herramienta.

## 7 · Ejercicio de hoy

```bash
curl -s https://raw.githubusercontent.com/ProjectNox-org/manga-extensoes/repo/index.pb | head -c 60 | xxd | head -3
```
1. ¿Es texto o binario? ______ 2. ¿Qué esperabas? ______
