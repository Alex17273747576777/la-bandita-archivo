# La Bandita 88 · El taller: montar tus herramientas sin caos

*Una vez que decides usar Shizuku, el siguiente problema es práctico: dónde poner las apps, cómo recordar lo que cambiaste y cómo deshacerlo.*

---

## 1 · La idea, con Feynman

Un taller ordenado es una mesa con cajones etiquetados: no buscas el destornillador, lo tomas.
Sin orden: el permito mágico se convierte en un caos de apps que no recuerdas para qué instalaste.

---

## 2 · El método del cajón (20 minutos, por pisos)

**Piso 1 · una bandeja para leer** (1–2 apps): las que solo muestran datos.
**Piso 2 · una bandeja para ordenar** (1–2): congelar/descongelar, ajustes reversibles.
**Piso 3 · un cajón cerrado** (1): cambios del sistema.
**Piso 4 · un cajón con llave** (solo si de verdad lo necesitas): desinstaladores.
**Piso 5 · una caja fuerte** (nada, salvo proyecto de confianza): permisos/Device Owner.

Regla: **nunca dos apps en el mismo piso haciendo lo mismo**.

## 3 · La libreta del taller

Una nota (o un fichero) con una línea por cambio:
```
2026-12-15 · congelé com.ejemplo.app con X · para descongelar: pm enable com.ejemplo.app
```
Sin libreta, el caos vuelve en tres días. Con libreta, cada cambio es reversible.

## 4 · Deshacer (lo que casi nadie prepara)

- Congelar → `pm enable <paquete>`.
- Densidad → `wm density reset`.
- Ajuste global → devolver el valor original (usual: `settings delete global <clave>`).
- Desinstalado para usuario → `cmd package install-existing <paquete>`.
Antes de tocar: **escribe el comando de vuelta**. Es el criterio de un cambio reversible (parte 82).

## 5 · Las trampas

- Instalar por piso sin revisar qué hace.
- Congelar apps del sistema que el teléfono necesita.
- No anotar los cambios.
- Confundir lo que hace una app con lo que promete su nombre.

## 6 · En esta casa (medido)

- El taller tiene su propio método: una herramienta por tarea, pruebas por herramienta y registro de lo que se hace (este archivo es prueba).
- Los candados evitan que dos procesos escriban a la vez: también es orden del taller.

## 7 · Ejercicio de hoy

Monta tu cajón de verdad:
1. Apps que usan Shizuku: ______
2. Piso de cada una: ______
3. La primera que desinstalarás (repetida o insegura): ______
