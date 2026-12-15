# La Bandita 201 · Respaldo en la nube: sí, pero con reglas

*La nube es una copia más, no la copia. Con estas reglas, el respaldo en la nube es útil; sin ellas, es una ilusión con factura.*

---

## 1 · La idea, con Feynman

La nube es una segunda casa: si la primera se incendia, tienes la segunda; pero si la segunda está cerrada con una llave que pierdes, no tienes nada.
La regla 3-2-1: 3 copias, 2 soportes, 1 fuera de casa. La nube suele ser la «fuera».

## 2 · Lo que una nube debe cumplir

- **Privacidad**: cifrado de extremo a extremo (si no, el proveedor puede leer).
- **Salida**: puedes bajar todo cuando quieras.
- **Versiones**: guarda la versión anterior (no sobrescribe tu único respaldo).
- **Probada**: has restaurado una vez.
- **No única**: hay otra copia local.

## 3 · Opciones que existen

| Tipo | Ejemplo | Ojo |
|---|---|---|
| Nube comercial | Drive, Dropbox, OneDrive | cifrado no E2E por defecto |
| Nube privada | Nextcloud propio, Syncthing | tú eres el admin |
| Respaldo cifrado | restic, rclone + cifrado | la llave se guarda aparte |
| Repo remoto | GitHub/GitLab (texto) | público/privado |

## 4 · El procedimiento mínimo

1. Cifra el respaldo (zip con contraseña o herramienta como restic).
2. Sube la copia cifrada.
3. Guarda la llave/contraseña **fuera** de la nube (papel o gestor).
4. Prueba restaurar una vez al mes.
5. Ten también la copia local.

## 5 · Las trampas

- Subir la carpeta sin cifrar con fotos y documentos.
- Confiar en «sincronizar» como respaldo: si borras local, se borra en la nube.
- Perder la llave del cifrado: el respaldo es irrecuperable.
- No probar la restauración nunca.

## 6 · En esta casa (medido)

- El respaldo del archivo: zip verificado (19.289 entradas, sha256) guardado junto al fichero sumas.
- El clon git del archivo: copia íntegra de la historia.
- Las credenciales viven fuera de los repos, con permisos 600.

## 7 · Ejercicio de hoy

1. ¿Tienes tu biblioteca en la nube? sí/no
2. ¿Está cifrada? sí/no
3. ¿La has restaurado alguna vez? sí/no
Si la 3 es no: no tienes respaldo, tienes esperanza.
