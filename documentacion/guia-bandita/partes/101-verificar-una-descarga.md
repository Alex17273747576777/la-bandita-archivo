# La Bandita 101 · Verificar una descarga (hash y firma, en la práctica)

*Te bajaste un APK o un ZIP. ¿Es el que el autor publicó? Esto se hace en un minuto y evita el 90 % de los sustos.*

---

## 1 · La idea, con Feynman

El hash es la huella del archivo; la firma es el sello del autor. La huella dice «es el mismo contenido»; el sello dice «lo hizo él». Las dos juntas: es suyo y está entero.

## 2 · Los comandos

```bash
sha256sum archivo.apk
```
Compara con el hash que publica el autor (en la release, en SHA256SUMS.txt, en el README).

Para APK, además:
```bash
apksigner verify --print-certs archivo.apk
aapt dump badging archivo.apk | head -3
```

## 3 · Dónde está el hash oficial

- En la página de la release (assets).
- En un archivo `SHA256SUMS.txt` o `.sha256`.
- En el README del proyecto (ojo: puede ser de una versión vieja).

Regla: el hash de la release manda, no el del README de hace un año.

## 4 · Las trampas

- Hash y archivo descargados del mismo sitio comprometido (no prueba independencia).
- Comparar «a ojo»: usa `sha256sum -c`.
- Confundir `md5` (débil) con sha256.
- Copiar el hash mal (un carácter cambia todo).
- Instalar sin verificar «porque la web parecía oficial».

## 5 · En esta casa (medido)

- El ZIP del SDK: SHA-256 del catálogo oficial comparado antes de usar (una descarga anterior llegó truncada, 78 MB en vez de 172).
- Los tarballs de repos: un clon fue truncado por timeout y se detectó comparando con la API.
- Los pushes propios: se leen de vuelta por API (sha del commit y tamaño de cada fichero) antes de decir «subido».

## 6 · La tabla de bolsillo

| Comprobación | Comando | Qué prueba |
|---|---|---|
| Huella | `sha256sum f` | integridad |
| Firma | `apksigner verify` | autor |
| Paquete | `aapt dump badging` | identidad |
| Enlaces | `curl -sI URL` | disponibilidad |

## 7 · Ejercicio de hoy

Descarga un APK open source de su release oficial y comprueba las cuatro filas de la tabla. Anota: hash publicado ______ / calculado ______ / ¿coinciden? ______
