# La Bandita 57 · Qué es un hash y para qué sirve

*Lo has visto ya: `63d0d02d…`, `sha256`. Esta parte explica qué es, qué garantiza y qué no.*

---

## 1 · La idea, con Feynman

Un hash es la huella digital de un archivo: un código corto que cambia si cambia un solo byte.
Como la huella de una persona: identifica, pero no dice si la persona es buena. Solo si es la misma.

---

## 2 · Tres propiedades que lo hacen útil

1. **Misma entrada → misma huella** (siempre).
2. **Un cambio mínimo → huella totalmente distinta** (no «parecida»).
3. **No se puede volver atrás**: de la huella no se reconstruye el archivo (a propósito).

---

## 3 · Para qué se usa

- **Verificar descargas**: comparas la huella publicada con la tuya (`sha256sum app.apk`).
- **Detectar duplicados**: dos archivos iguales tienen la misma huella (los 10 muestras del taller se agrupan así).
- **Sellos de integridad**: si alguien cambia un archivo sellado, la huella no cuadra.
- **Encadenar lotes**: el sello de hoy lleva dentro la huella de ayer (así un cambio en el pasado se detecta).
- **Contraseñas**: se guarda la huella, no la contraseña (aunque para eso se usa otra variante lenta, por seguridad).

## 4 · Lo que el hash NO garantiza

- No dice si el archivo es seguro, bueno o legal.
- No firma: cualquiera puede calcular la huella de cualquier cosa.
- No impide cambiar el archivo: solo lo revela si comparas con la huella buena.

Por eso el hash va con la **firma** (la llave, parte 58): la firma dice *quién*; el hash dice *qué*.

## 5 · Las trampas

- **Confiar en la huella que viene con la descarga** (si el archivo fue cambiado, la huella también). La huella buena viene de una fuente independiente.
- **Usar MD5 por costumbre**: para integridad seria, SHA-256.
- **Comparar huellas «a ojo»**: se comparan completas o con herramienta (`sha256sum -c`).
- **Confundir huella de archivo con identificador de commit**: en git, el hash identifica contenido, no persona.

## 6 · En esta casa (medido)

- El sello de la-bandita: 14.538 archivos con su huella encadenada al lote anterior (`atestar.py`).
- El respaldo del ZIP se verificó por SHA-256 antes de usarlo: 14.537 OK, 0 alterados.
- Las muestras de 46 KB con el mismo párrafo repetido: se detectaron por medición, no por hash (el hash dice «igual», la medición dice «cuánto útil»).

## 7 · Ejercicio de hoy

En el terminal:
1. `echo hola > a.txt; sha256sum a.txt` → ______
2. `echo hola! > a.txt; sha256sum a.txt` → ______
3. ¿Se parecen las dos huellas? ______

Esa es la propiedad 2, vista con tus ojos: un carácter más, huella completamente distinta.
