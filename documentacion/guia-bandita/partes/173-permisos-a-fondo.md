# La Bandita 173 · Permisos a fondo: quién puede hacer qué

*Cada archivo tiene un dueño y unos permisos; cada app tiene su usuario; cada permiso de Android es una llave. Todo junto explica la mitad de los «no me deja».*

---

## 1 · En el sistema de archivos

`ls -l` muestra `-rwxr-xr-x`: tipo, dueño, grupo, otros (r=leer, w=escribir, x=ejecutar).
- 600: solo el dueño (credenciales).
- 700: solo el dueño, carpeta.
- 644: todos leen.
- 755: ejecutables.
- 777: todos pueden todo (mal).

## 2 · Los usuarios

- `u0_a123`: tu app.
- `shell`: ADB/Shizuku.
- `root`: 0.
- Cada app, su usuario: por eso una no puede leer los datos de otra.

## 3 · Los permisos de Android

Declarados en el manifest y concedidos por ti (Ajustes → Permisos). Un permiso no concedido = una función que falla con un error concreto, no con magia.

## 4 · Las trampas

- Dar 777 «para que funcione».
- Conceder todos los permisos de golpe.
- Confundir dueño con permiso (un fichero de 600 puede ser del sistema y no tuyo).
- Olvidar que el almacenamiento compartido tiene sus reglas (SAF, MediaStore).

## 5 · En esta casa (medido)

- Los tokens: 600 y carpetas 700 (verificado por el portero).
- Un script que escribía en `/tmp` fallaba con permiso: no existía la carpeta (no era permiso del archivo, era ruta).

## 6 · Ejercicio de hoy

```bash
ls -l ~/.bashrc
ls -ld ~/.config
```
1. Permisos de .bashrc: ______ 2. De .config: ______ 3. ¿Hay algo con 777? ______
