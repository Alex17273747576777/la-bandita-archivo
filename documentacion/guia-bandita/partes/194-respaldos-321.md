# La Bandita 194 · Respaldos 3-2-1 para tu colección

*La regla que sobrevive a todo: tres copias, dos soportes, una fuera de casa. Esta parte la hace práctica en un teléfono.*

---

## 1 · La regla, con Feynman

Es como guardar las llaves de casa: una en tu bolsillo, una en un cajón, una con un vecino de confianza. Si pierdes una, hay otra.
3 copias · 2 soportes distintos · 1 fuera de casa.

## 2 · En un teléfono, en la práctica

| Copia | Dónde |
|---|---|
| 1 · la original | tu teléfono |
| 2 · local | tarjeta SD o USB OTG (o PC) |
| 3 · fuera | nube, o el PC de otro sitio, o disco en otra casa |

Dos soportes: teléfono + SD/USB. Fuera: nube o disco externo guardado en otro sitio.

## 3 · Qué respaldar

- La biblioteca exportada de cada app (parte 30).
- Tus carpetas de originales.
- Tus documentos (notas, claves en un gestor cifrado).
- Lo que te costó años conseguir (no lo que se descarga en un minuto).

## 4 · Cada cuánto

- Lo importante: semanal.
- Lo irreemplazable: al cambiarlo.
- Después de cada mudanza de app: inmediato.

## 5 · Cómo se verifica (lo que casi nadie hace)

```bash
sha256sum archivo.zip > archivo.zip.sha256
sha256sum -c archivo.zip.sha256
```
Y un día: **restaura** una copia a una carpeta temporal y comprueba que abre. Un respaldo nunca restaurado es una esperanza (ya escrito en la casa).

## 6 · Las trampas

- Las tres copias en el mismo teléfono (una caída las borra todas).
- La nube de una sola cuenta (una contraseña perdida las pierde).
- Respaldos viejos (un backup de hace un año no tiene lo de hoy).
- No saber el hash (no sabes si se corrompió).

## 7 · En esta casa (medido)

- El respaldo del archivo: ZIP de 92 MB, 19.289 entradas, `unzip -t` OK, sha256 guardado al lado.
- La segunda copia está declarada como pendiente (mismo teléfono no cuenta como soporte distinto).

## 8 · Ejercicio de hoy

Dibuja tus tres copias:
1. ______ 2. ______ 3. ______
¿Están en soportes distintos? ¿Una fuera de casa?
