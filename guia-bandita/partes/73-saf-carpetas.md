# La Bandita 73 · SAF: por qué una app te pide «elegir una carpeta»

*Cuando instalas o restauras algo y la app te abre el selector de carpetas de Android, está usando SAF (Storage Access Framework): el modo moderno y seguro de acceder a archivos sin pedir acceso total.*

---

## 1 · La idea, con Feynman

SAF es como un conserje: la app no entra a tu casa; el conserje va, toma lo que le señalas y se lo entrega.
Tú eliges qué carpeta compartir (una sola vez) y la app solo ve esa.

---

## 2 · Cuándo lo verás

- Al restaurar un respaldo («Selecciona el archivo .bk.zip»).
- Al crear un respaldo («Elige dónde guardar»).
- Al instalar una extensión desde un archivo.
- Al descargar contenido a una carpeta tuya.

## 3 · Por qué existe

Antes, las apps pedían acceso a todo el almacenamiento (riesgo enorme). SAF cambia eso:
- la app pide un documento o una carpeta concreta;
- tú la concedes;
- la app pierde acceso al cerrar la sesión (según el permiso).

## 4 · Lo que suele ir mal (y cómo se arregla)

| Problema | Causa | Arreglo |
|---|---|---|
| «No puedo escribir aquí» | la carpeta elegida no concede escritura | elige otra, o «permitir modificar» al conceder |
| «El archivo no se lee» | formato o archivo corrupto | prueba con otro archivo / verifica tamaño |
| «Se perdió el acceso» | reinicio de la app | vuelve a elegir la carpeta |
| «Descarga invisible» | guardó en carpeta privada | elige la carpeta con el selector |
| «No veo mi carpeta» | está en la raíz protegida | usa Download o Documents |

## 5 · Las trampas

- Dar acceso a la carpeta raíz del almacenamiento (expone todo): mejor una subcarpeta.
- Pensar que elegir la carpeta da permiso permanente (a veces solo «esta vez»).
- Restaurar un respaldo desde una carpeta que luego se mueve.
- Confundir el selector de Android con el gestor de archivos de la app.

## 6 · En esta casa (medido)

- Kototoro y AniZen usan SAF para descargas y respaldos: por eso ves el selector del sistema.
- En el taller, los scripts usan `$HOME` y `$TMPDIR` directamente porque son del propio entorno; las apps, en cambio, no pueden pedir eso: necesitan SAF.

## 7 · Ejercicio de hoy

Cuando la próxima app te abra el selector:
1. ¿Qué te pide: archivo o carpeta? ______
2. ¿Qué elegiste? ______
3. ¿Funcionó a la primera? ______
