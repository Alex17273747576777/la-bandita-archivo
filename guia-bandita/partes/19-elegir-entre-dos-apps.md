# La Bandita 19 · Cómo elegir entre dos apps que hacen lo mismo

*Tienes dos candidatas, ambas parecen buenas. Esto decide con criterios, en orden, y sin dejarse llevar por la portada.*

---

## 1 · La idea, con Feynman

Elegir entre dos apps es como elegir entre dos cuchillos: no gana el más brillante, gana el que corta y el que no se te rompe en la mano.
El brillo (capturas bonitas, estrellas) se ve en la portada; el filo y la resistencia (código, mantenimiento, permisos) se comprueban.

---

## 2 · Los criterios, en orden

### 1 · ¿Hace de verdad lo que necesito? (el caso de uso)
Escríbelo antes: «necesito descargar capítulos para leer sin internet». La app que no lo haga, se descarta, por bonita que sea.

### 2 · ¿Es segura y transparente?
- Licencia clara, repo abierto.
- Permisos coherentes con lo que hace.
- Sin telemetría rara (si es open source, se puede mirar).

### 3 · ¿Está viva?
- Último commit, releases, issues que se responden (ver la parte de proyecto vivo).
- Dos apps iguales de rendimiento: gana la que se actualiza.

### 4 · ¿Tus datos salen si te vas?
- ¿Puede exportar tu biblioteca?
- ¿En qué formato, y otra app lo puede importar?
- Una app que secuestra tus datos no es buena aunque sea rápida.

### 5 · El rendimiento real (en TU teléfono)
- Abre la misma serie en las dos y compara: tiempo de carga, consumo, tirones.
- Los benchmarks generales engañan: lo que importa es tu equipo y tu uso.

### 6 · La experiencia
- ¿Se entiende sin manual?
- ¿Las opciones están donde las buscas?
- ¿Tiene estados vacíos que ayudan (no solo «no hay datos»)?

### 7 · La comunidad
- ¿Hay donde preguntar (foro, Discord) y responden?
- ¿La documentación existe?

---

## 3 · La tabla de decisión

Puntúa de 1 a 5 en cada criterio y suma:

```
                    App A   App B
1 caso de uso        _       _
2 seguridad          _       _
3 vida               _       _
4 tus datos          _       _
5 rendimiento        _       _
6 experiencia        _       _
7 comunidad          _       _
TOTAL                _       _
```

**Regla de la casa:** si empatan, gana la que puedas auditar (open source) y la que exporte tus datos. Esas dos no se negocian.

---

## 4 · Las trampas

- **Elegir por estrellas**: es popularidad, no calidad.
- **Elegir por capturas**: el diseño se puede fingir; el código no.
- **Quedarse por pereza**: si la app que usas está abandonada y hay otra viva, migrar con respaldo a tiempo es más barato que esperar al fallo.
- **No probar el respaldo**: una exportación que nunca restauraste no es una copia: es una esperanza.
- **Instalar las dos con el mismo applicationId**: no se puede; algunas apps usan sufijos (`.dev`) para convivir.

---

## 5 · El orden seguro de migración

1. Respaldo completo en la app vieja.
2. Instala la nueva **al lado** si puede convivir.
3. Importa el respaldo en la nueva.
4. Comprueba: biblioteca, historial, marcadores.
5. Solo entonces, borra la vieja (o guárdala un tiempo).

Si el paso 4 falla, no borres nada y vuelve a la vieja: el respaldo te salva.

---

## 6 · Ejercicio de hoy

Compara dos apps que ya uses con la tabla (aunque sea mentalmente) y escribe el total. Si descubres que usas la peor por costumbre, ya sabes más que antes.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
