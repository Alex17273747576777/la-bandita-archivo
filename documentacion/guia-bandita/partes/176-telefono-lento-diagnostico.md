# La Bandita 176 · «Mi teléfono va lento»: el diagnóstico completo

*Con todo lo aprendido, el caso completo: cuatro recursos, siete pasos, una conclusión.*

---

## 1 · Paso 1 · Reproducir
¿Cuándo va lento? Al abrir una app, al descargar, siempre. Con el caso, se puede medir.

## 2 · Paso 2 · Los cuatro recursos

```bash
free -m | head -2                  # memoria
df -h "$HOME" | tail -1            # disco
top -n 1 -b | head -12             # CPU
curl -s -o /dev/null -w '%{time_total}\n' https://example.com   # red
```

| Si falla… | Causa probable | Arreglo |
|---|---|---|
| memoria baja | muchas apps abiertas / fuga | cerrar apps, actualizar, reportar |
| disco lleno | caché, descargas, clones | limpiar (con lista), mover a /var/tmp |
| CPU alta | una app en bucle / compilación | ver qué proceso, parar o esperar |
| red lenta | DNS, servidor, datos | parte 170 |

## 3 · Paso 3 · Aislar
- ¿Con otra app? → es la app.
- ¿Con otra red? → es la red.
- ¿Tras reiniciar? → memoria o fuga.

## 4 · Paso 4 · Un cambio, una medida
Cambia UNA cosa y vuelve a medir. Si mejoró, se queda; si no, se deshace.

## 5 · Paso 5 · La conclusión
«Va lento al abrir AniZen con la biblioteca de 5.000 entradas; CPU de main alta; reproduce con 5.000 y no con 100 → probablemente consultas sin índice.»

## 6 · Paso 6 · Reportar (si es una app)
Con la conclusión, la versión y los números.

## 7 · Paso 7 · Verificar
Tras el cambio: los cuatro recursos otra vez. Antes/después.

---

## 8 · Los falsos culpables (medidos en esta casa)

- «El teléfono es viejo» → a veces es una caché de 483 MB.
- «La app se cuelga» → era el candado de Flutter (otros procesos).
- «No hay memoria» → había 750 MB; el proceso pedía 4 GB.
- «La red no va» → era DNS o un backtick pegado a la URL.

## 9 · Ejercicio de hoy

Haz los siete pasos con tu teléfono lento (o con una app lenta) y escribe la conclusión en una frase.
