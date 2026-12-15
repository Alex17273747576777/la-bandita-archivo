# La Bandita 188 · APK instalable, módulo y extensión: no son lo mismo

*Tres cosas que se confunden y que se instalan distinto. La tabla lo aclara.*

---

## 1 · La tabla

| Cosa | Qué es | Cómo se instala | Ejemplo |
|---|---|---|---|
| App (APK) | programa completo | instalador de Android | tu lector |
| Extensión (APK/JAR) | fuente extra para una app | dentro de la app | extensiones de manga |
| Módulo (zip) | parche del sistema | Magisk/KernelSU (root) | un módulo de Magisk |
| Plugin de la casa | herramienta dentro de otra app | su sistema (MCP) | los conectores |

## 2 · Por qué importa

- Un módulo NO se instala como APK (Magisk lo flashea).
- Una extensión NO se abre sola: la usa su app.
- Una app normal tampoco se flashea.
- Instalar el tipo equivocado puede no hacer nada o romper.

## 3 · Cómo reconocerlos

```bash
file cosa.zip      # módulo: a menudo zip con META-INF/com/google/android/update-binary
unzip -l cosa.apk | head  # APK: AndroidManifest.xml y classes.dex
```
Un APK es un zip con `AndroidManifest.xml`; un módulo es un zip con scripts de instalación.

## 4 · Las trampas

- Instalar un módulo sin root (no hace nada, o error).
- Meter un APK en Magisk (falla).
- Extensiones de otra app (cada app su sistema).
- Plugins creídos apps.

## 5 · En esta casa (medido)

- Las extensiones de ShinKu y AniZen son APKs que se instalan dentro de la app.
- Los conectores MCP (los de este entorno) no son APKs: son herramientas de la app.
- El módulo de la mascota: es un pack de una app, no un APK instalable.

## 6 · Ejercicio de hoy

Mira un archivo que tengas descargado:
1. Nombre: ______
2. ¿Qué es (app/extensión/módulo)? ______
3. Cómo lo reconoces (comando): ______
