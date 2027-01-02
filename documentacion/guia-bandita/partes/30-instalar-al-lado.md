# La Bandita 30 · Instalar al lado: applicationId y por qué dos apps no chocan

*Por qué puedes tener dos versiones de la misma app instaladas, cuándo no puedes, y qué pasa con tus datos cuando las tienes.*

---

## 1 · La idea, con Feynman

Cada app lleva un carné único: el `applicationId` (por ejemplo `com.shinku.reader`). Android no deja dos apps con el mismo carné en el mismo teléfono, igual que no hay dos personas con el mismo documento en la misma casa.
Los forks que quieren convivir cambian el carné (`.dev`, `.fork`, `.beta`): entonces son dos apps distintas, con dos carpetas de datos distintas, y se instalan al lado.

---

## 2 · Los tres casos

| Caso | Carné | Qué pasa |
|---|---|---|
| Misma app, actualización | igual | se actualiza encima; conserva datos; exige la **misma firma** |
| Fork con carné cambiado | distinto | convive al lado; **datos separados** |
| Fork sin cambiar carné | igual | choca: «app no instalada» o «firma distinta» |

Ese tercer caso es el clásico: alguien repackageó la app sin cambiar el carné → Android te pide desinstalar la original → pierdes datos si no hay respaldo.

---

## 3 · Cómo lo compruebas

```bash
aapt dump badging app.apk | head -1     # package: name='...'
apksigner verify --print-certs app.apk  # quién la firmó
```

- Mismo nombre + misma firma = actualización.
- Mismo nombre + distinta firma = conflicto (desinstala la otra o no instala).
- Distinto nombre = conviven.

---

## 4 · Consecuencias de tener las dos

- **Datos separados**: lo que lees en una no aparece en la otra. Se migra con respaldo.
- **Doble espacio**: dos copias, dos cachés.
- **Confusión de notificaciones**: dos apps avisando de lo mismo.
- **Actualizaciones separadas**: cada una por su lado.

Para probar un fork sin perder nada, tener las dos un tiempo es lo más seguro; luego se decide.

---

## 5 · Las trampas

- **Desinstalar la original para instalar el fork sin respaldo** → se pierden biblioteca e historial. Respaldo primero.
- **Confundir «versionCode igual» con «misma app»**: el carné manda.
- **Instalar un APK repackageado de un mod**: puede tener el mismo carné y otra firma: conflicto y riesgo.
- **Ajustes del sistema mezclados**: algunas apps comparten cuentas del sistema; no pasa nada, es normal.

---

## 6 · En esta casa (medido)

- kisara usa `com.raen.kisara` (+ `.dev` en dev): puede convivir con Komikku.
- AniZen usa `app.anizen`: convive con Anikku oficial.
- AntiGem usa `ai.antigem` y su versión de desarrollo `ai.antidev`.

Y cuando se cambió un paquete en el kit de diseño, se subió como commit y se leyó de vuelta: los cambios de identidad se documentan.

---

## 7 · Ejercicio de hoy

- App principal: carné ______ firma (primeros 8) ______
- Fork que quieras probar: carné ______
- ¿Conviven? ______
- Respaldo hecho: sí / no

Si el respaldo está hecho, puedes probar sin miedo.

*💓 La Bandita informa. Lo que no se midió, aquí no se escribe.*
