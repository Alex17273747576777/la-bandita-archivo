# La Bandita 71 · Documentar un proyecto para que otro lo entienda

*Hay una prueba infalible de si un proyecto está bien documentado: que un desconocido pueda usarlo sin preguntarte nada. Esta parte enseña a lograr eso.*

---

## 1 · La idea, con Feynman

Documentar es dejar el mapa antes de irte de viaje: si vuelves (o viene otro), no empieza de cero.
La prueba: entrégaselo a alguien que no sabe nada y que lo use. Si pregunta qué es, qué falta es el mapa.

---

## 2 · Los documentos, por prioridad

1. **README**: qué es, para qué sirve, cómo se instala, cómo se usa, con un ejemplo mínimo.
2. **LICENSE**: la licencia (sin ella, no hay permiso).
3. **CONTRIBUTING**: cómo se ayuda (reglas, ramas, formato).
4. **CHANGELOG**: qué cambió y cuándo.
5. **docs/**: la guía detallada, la arquitectura, las decisiones.
6. **AGENTS.md** (si hay agentes): límites y reglas de la máquina.
7. **Issue guide**: cómo reportar.

## 3 · El README que funciona (molde)

```
# Nombre
[una frase: qué hace y para quién]

## Instalar
[los pasos mínimos, probados]

## Uso
[un ejemplo mínimo que funciona]

## Capturas / demo
[si aplica]

## Requisitos
[versión de lo que necesite]

## Licencia
[la suya] · ## Contribuir: [enlace]
```

Corto. Si algo más hace falta, va a docs/.

## 4 · Documentar decisiones (el «porqué»)

Una decisión sin su razón se deshace sola. El formato:
- Contexto: qué problema había.
- Decisión: qué se eligió.
- Consecuencia: qué se gana y qué se pierde.
- Alternativas descartadas: y por qué.

Esto es lo que un futuro mantenedor (o tú dentro de un año) agradecerá.

## 5 · Las trampas

- **README que describe otra versión**: peor que no tenerlo (engaña).
- **Documentación de memoria**: copiar enlaces que no se abrieron.
- **Explicar el «qué» y no el «por qué»**: dentro de tres meses no te acordarás.
- **Documentar todo menos cómo se prueba**: nadie puede verificar.
- **Sin fecha**: la documentación caduca sin avisar.

## 6 · En esta casa (medido)

- normas-de-diseno: 5 documentos rectores + 9 habilidades + 9 procedimientos + 4 suites.
- entorno-de-herramientas-de-trabajo: reglamento R1 con la historia de cada regla, armería con índice, matriz de versiones.
- la-bandita-archivo: CORAZON con el protocolo del sello, ARQUITECTURA con las decisiones y la guía maestra de 12 capítulos.
- antigem: AGENTS.md con límites de agentes, ISSUE_GUIDE y CONTRIBUTING.
- Todas con su fecha y su verificación.

## 7 · Ejercicio de hoy

Elige un proyecto tuyo (aunque sea una carpeta) y escribe:
1. Una frase: qué es ______
2. El primer comando para usarlo ______
3. Qué le falta para que un desconocido lo use: ______

---

## 8 · Documentación viva: actualizarla sin morir

Una documentación que no se actualiza miente con el tiempo. Tres reglas para que siga viva:

1. **Se actualiza en el mismo cambio**: si tocas el código, toca su documento en el mismo commit («si un dato cambia, su fecha cambia»).
2. **Las cifras van generadas, no escritas a mano**: un número escrito a mano envejece; uno generado por un comando (`contar_herramientas.py`) no. Esta es la regla que resolvió el desfase 31/33/84.
3. **Cada documento declara su fecha**: una pieza sin fecha no sabes si sigue siendo cierta.

Y una prueba que vale más que un repaso: pídele a alguien (o a ti misma dentro de una semana) que siga el README sin ayuda. Cada pregunta que haga es un hueco que arreglar.

## 9 · Qué NO documentar

Documentar de más también cansa y envejece:

- **Lo obvio**: «pulsa el botón para pulsarlo».
- **El historial de cada intento**: el ruido de los errores que ya pasaron.
- **Los tokens y las claves**: nunca, ni en el ejemplo ni en el comentario.
- **Los datos personales**: ni de ti ni de nadie.
- **Las decisiones que ya viven en el código y en sus pruebas**: si el código lo dice, no hace falta repetirlo; si no lo dice, documéntalo.
- **Los enlaces sin abrir**: primero se comprueban, después se citan.

La regla del bibliotecario: cada documento en su estante, con su ficha y su porqué; lo que no aporta, fuera.

Y un último criterio, el que usa esta casa: si una frase de la documentación no se puede comprobar con un comando, un fichero o una fecha, o se comprueba o se quita. Un documento sin verificación es un deseo, y los deseos no se versionan: se miden o se retiran. Con eso, el mapa queda completo y cualquier lector nuevo puede seguir el viaje sin ti.
