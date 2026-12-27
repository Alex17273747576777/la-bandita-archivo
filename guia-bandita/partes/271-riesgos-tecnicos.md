# La Bandita 271 · Los riesgos técnicos, medidos

*Lo que puede salir mal técnicamente, con su probabilidad cuando se conoce y su antídoto.*

---

## 1 · La tabla

| Riesgo | Cuándo | Antídoto |
|---|---|---|
| El micrófono graba solo tu voz | si el canal no es accesible | usar altavoz, o aceptar |
| Se corta la grabación | llamada larga / app en segundo plano | servicio en primer plano, pantalla encendida |
| Se pierde al reiniciar | la puerta se cierra | volver a activar Shizuku |
| El fichero no se oye | códec del teléfono / canal | probar otro formato si la app lo permite |
| Se queda en caché | borrado incompleto | buscar en 4 sitios (parte 266) |
| La app pide demasiado | permisos raros | revisar antes de conceder |
| La actualización rompe | nueva versión | guardar la anterior |

## 2 · Lo que se midió aquí

- Shizuku no da `/system` ni kernel: los límites son del sistema.
- El proceso de fondo puede morir: el estado en disco es lo que queda.
- Un APK de canal raro no es el original: comprobar firma.

## 3 · Lo que no se ha medido

- La calidad exacta de audio en este teléfono (no se ejecutó la app aquí).
- La compatibilidad exacta por fabricante: depende del modelo.

## 4 · La regla de la casa

Lo que no se midió se declara; lo que depende del aparato se dice «depende» y se da la prueba.

## 5 · Ejercicio de hoy

De la tabla, marca el riesgo que más te preocupa y su antídoto:
Me preocupa: ______ Antídoto: ______
