# La Bandita 47 · Aprender de un proyecto ajeno sin copiarlo

*Estudiar el código de otro es legítimo y sano. Lo que no es legítimo es llevárselo sin permiso. Esta parte enseña el estudio con procedencia: aprender todo, copiar nada.*

---

## 1 · La idea, con Feynman

Estudiar un libro de otro y escribir tu resumen con tus palabras: es aprender. Fotocopiar el libro y firmar tu nombre: es copiar.
El código ajeno se estudia igual: se lee, se entiende, se apunta **de dónde salió**, y se escribe lo tuyo.

---

## 2 · El ciclo del estudio

1. **Lee** el código (y su README, y su issue).
2. **Entiende**: ¿por qué está así? ¿qué problema resolvía?
3. **Anota la procedencia**: repo, fichero, línea, commit, fecha.
4. **Reescribe** con tus palabras/estructura: ¿qué haría yo?
5. **Aplica** solo si la licencia lo permite (o implementa tu versión).
6. **Cita** en tu proyecto: «idea tomada de X (MIT)».

## 3 · Qué se puede aprender sin tocar el código

- Patrones de arquitectura (módulos, capas, nombres).
- Decisiones documentadas (ADRs, `docs/`).
- Historias de issues: cómo diagnosticaron, cómo probaron.
- Pruebas: qué casos cubrieron.

## 4 · La tabla de lo permitido

| Idea | Código | Texto | Datos |
|---|---|---|---|
| siempre | según licencia | según licencia | públicos sí; privados no |
| se aprende | se copia con su licencia | se cita | se mide |
| se implementa | con atribución | con cita | con fuente |

## 5 · Las trampas

- **Copiar de un repo sin licencia**: es violación de copyright, aunque el código esté «a la vista».
- **Copiar con licencia GPL a un proyecto cerrado**: no se puede.
- **Copiar sin atribuir**: aunque la licencia lo permita (MIT exige el aviso).
- **«Lo reescribí» cambiando nombres**: sigue siendo derivado.
- **Olvidar la procedencia**: dentro de un mes, ya no sabrás qué es tuyo.

## 6 · En esta casa (medido)

- Se estudia el árbol real de cada repo (ShinKu, AniZen, Kototoro, kisara…) y cada propuesta cita ficheros y líneas reales, con licencia respetada.
- Las copias entre repos llevan su `MANIFIESTO.sha256` con commit de origen.
- El kit de diseño cita sus referencias (Material Expressive, etc.) y no copia sus recursos.

## 7 · Plantilla de notas de estudio

```
Proyecto: ...  URL: ...  Licencia: ...
Commit: ...  Fecha: ...
Fichero: ...  Líneas: ...
Qué hace: ...
Por qué así: ...
Qué haría yo: ...
¿Se puede reutilizar? (licencia): sí / con atribución / no
```

## 8 · Ejercicio de hoy

Elige un proyecto que admire y escribe tres líneas de notas con la plantilla. Al terminar, tendrás una idea tuya con su procedencia, no una copia con suerte.
