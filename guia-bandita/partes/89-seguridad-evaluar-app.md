# La Bandita 89 · Seguridad: cómo evaluar una app que pide Shizuku

*Dar el permiso es entregar poder. Esta parte es la lista de comprobación antes de entregarlo, sin alarmismo y sin ingenuidad.*

---

## 1 · La idea, con Feynman

Es como dejar entrar a un técnico: miras su identificación (quién es), qué herramientas trae (qué pide) y si tienes forma de echarlo (cómo se revoca).
Con las tres respuestas, decides.

---

## 2 · Las siete preguntas antes de instalar

1. **¿Quién la hace?** Repo público, autor identificable, historial.
2. **¿Está viva?** Último push, releases (parte 87).
3. **¿Qué licencia?** Sin licencia clara → solo consulta (parte 13).
4. **¿Qué pide al sistema?** Su manifest: ¿solo lo que necesita?
5. **¿Qué hace con el permiso?** README + código si es abierto.
6. **¿Cómo la revoco?** El permiso de Shizuku se quita por app; ¿sé hacerlo?
7. **¿Qué pasa si falla?** ¿Puedo deshacer el cambio?

Si alguna respuesta es «no sé», no instales todavía.

## 3 · Las banderas rojas

- APK suelto, sin repo ni release versionada.
- Firma distinta entre versiones (parte 21).
- Pide permisos sin relación con lo que hace.
- Promete lo imposible sin root: saltar verificación de Google, falsificar IMEI.
- Pide dinero por una función que en el repo es gratis.
- «Actualízate por este enlace de Telegram».

## 4 · Las banderas verdes

- Repo con licencia, releases firmadas y changelog.
- Código legible y pequeño.
- Issues atendidos.
- Permiso mínimo (solo lo que usa).
- Documentación honesta sobre lo que no puede hacer.

## 5 · Cómo se revoca (lo que casi nadie prepara)

1. Abre Shizuku → apps autorizadas.
2. Retira el permiso de la app que ya no uses.
3. Desinstálala si no la necesitas.
4. Reinicia si algo quedó raro (sin root, la puerta se cierra y se limpia).

## 6 · En esta casa (medido)

- Ninguna ficha de esta casa audita binarios: se declara la ausencia antes de que alguien instale.
- La regla de honestidad: un botón que dice «aplicado» sin aplicar es el peor fallo posible.
- La familia se mide hoy: tres repos con push de hoy, uno quieto, dos licencias cambiadas (se declaran).

## 7 · Ejercicio de hoy

Coge una app que uses y pasa las 7 preguntas:
1. Quién: ______ 2. Viva: ______ 3. Licencia: ______ 4. Permisos: ______
5. Qué hace: ______ 6. Revocar: ______ 7. Deshacer: ______
¿Cuántas sabes? Si son menos de 7, ya sabes qué investigar antes de conceder nada.
