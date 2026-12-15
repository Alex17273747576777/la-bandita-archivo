# La Bandita 70 · El issue perfecto, desmontado

*Un issue bien hecho consigue que un desconocido reproduzca tu problema en su teléfono. Uno mal hecho consigue que el mantenedor pregunte «¿y eso qué es?» tres veces.*

---

## 1 · La idea, con Feynman

Un issue es una carta a alguien ocupado: si le pones todos los datos, te contesta; si le haces adivinar, te ignora.
La plantilla del repo es el sobre ya preparado: úsala.

---

## 2 · El issue perfecto, pieza por pieza

```
Título: [Bug]: la restauración se cierra con respaldos de más de 100 MB (OOM)

1 · Qué haces y qué esperas
   Importo un respaldo de 120 MB. Esperaba la biblioteca restaurada.

2 · Qué pasa
   Se cierra al validar. Error literal:
   java.lang.OutOfMemoryError ... (pegar las 5-8 líneas clave)

3 · Pasos
   1. Descargar la app X.Y.Z
   2. Ajustes → Datos → Restaurar → elegir el archivo
   3. Ver el cierre

4 · Entorno
   AntiGem/ShinKu X.Y.Z (159) · TECNO BG7 · Android 13 (API 33) · heap 512 MB

5 · Qué ya probé
   - Con un respaldo de 30 MB sí funciona.
   - Con 100 MB se cierra siempre.

6 · Log
   (adjunto, no captura)

7 · Lo que no pude verificar
   - Si pasa con todos los respaldos grandes o solo con algunos.
```

## 3 · Las reglas del formato

- **Título**: tipo + qué + dónde (bug/extensions/browse…), en el idioma del repo.
- **Error literal**: copiado, no descrito.
- **Un problema por issue**: dos problemas son dos issues.
- **Versión y entorno**: sin ellos no se reproducen.
- **Qué probaste**: lo que descarta causas.
- **Lo no verificado**: declarado, no oculto.

## 4 · Las trampas

- «No funciona» sin datos.
- Captura de pantalla del log (no se puede buscar).
- Pegar 500 líneas de log (pega el trozo).
- Pedir algo sin caso de uso.
- Reabrir lo mismo cinco veces.
- Incluir tokens o datos personales.

## 5 · Antes de enviar: la lista de 6

- [ ] ¿Buscaste si ya existe?
- [ ] ¿Usaste su plantilla?
- [ ] ¿Va el error literal?
- [ ] ¿Va la versión y el teléfono?
- [ ] ¿Es un problema (no una pregunta)?
- [ ] ¿Está limpio de datos personales?

## 6 · En esta casa (medido)

- El #305 se publicó con este molde y, al medir más, se corrigió a sí mismo (reconociendo que el mantenedor tenía razón). Eso también es parte de un buen issue: admitir cuando el bug eras tú.
- El #75 se abrió con 9 hallazgos, cada uno con fichero y línea, y cómo medirlo.
- El #68 se respondió con ficheros y líneas reales.

## 7 · Ejercicio de hoy

Coge un issue tuyo y pásalo por la lista de 6. Si falla alguna casilla, complétalo antes de pedir ayuda.
