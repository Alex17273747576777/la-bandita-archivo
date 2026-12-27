# La Bandita 159 · El empujador por API: publicar sin git

*Vigésima herramienta. Cuando git no puede (falta el helper https), la API de git permite crear el commit y actualizar la rama. Y siempre se lee de vuelta.*

---

## 1 · Los pasos que hace

1. Lee la cabeza de la rama.
2. Lee su árbol base.
3. Sube cada fichero como blob.
4. Crea un árbol con la base + los blobs.
5. Crea el commit con padre la cabeza.
6. Actualiza la referencia (sin forzar).
7. **Lee de vuelta** cada fichero y compara tamaños.

## 2 · La mejora de hoy

Antes: atado a un repo y a una lista fija de ficheros. Ahora: `--repo`, `--raiz`, `--mensaje` y los ficheros que pidas. Y si la rama cambió mientras preparaba el commit (422), **reintenta una vez** releyendo la rama, sin forzar nunca.

## 3 · Lo que siempre hace

- No imprime el token.
- No borra nada del remoto.
- Lee de vuelta (regla B1: no se declara subido nada sin leerlo).

## 4 · Los resultados reales

- Unidades de cierre de la-bandita: `c008c88d` (9 ficheros), `3219b846` (kit), `80445369` (reglas 13–24).
- Publicación de la guía: docenas de ficheros en commits verificados.

## 5 · Las trampas

- Empujar en paralelo al mismo repo (422): de ahí el reintento.
- Olvidar la lectura de vuelta.
- Forzar la referencia (`force`): nunca.

## 6 · Ejercicio de hoy

¿Qué tres cosas comprobarías tras subir un fichero por API?
1. ______ 2. ______ 3. ______
