# La Bandita 166 · ARM contra x86: por qué un binario no corre en otro sitio

*El error «Exec format error» no es un bug: es que el programa fue hecho para otra arquitectura. Esto lo explica con la analogía correcta y lo que se puede medir.*

---

## 1 · La idea, con Feynman

Un binario es un libro escrito en un idioma de máquina (su arquitectura). ARM (aarch64) y x86-64 son dos idiomas distintos: el lector de x86 no entiende el libro de ARM.
`file binario` te dice el idioma; `uname -m` el del lector.

## 2 · Las dos arquitecturas

- **aarch64/ARM64**: la de tu teléfono (y los Mac M, y muchos servidores).
- **x86-64**: la de la mayoría de PCs y servidores Intel/AMD.

Un binario x86 en un ARM: no corre (salvo emulación, lenta).

## 3 · Lo medido en esta casa

- `platform-tools/adb` oficial → `ELF 64-bit x86-64` → «Exec format error» en el teléfono.
- `android` (cmdline-tools nuevo) → x86-64 → no ejecuta.
- `dart` del contenedor Ubuntu → requiere el intérprete de Ubuntu (por eso se ejecuta dentro de proot, no fuera).

## 4 · Qué sí funciona

- Los binarios aarch64 (Termux: `adb`, `aapt2` propios).
- Los basados en Java (`d8`, `android.jar`).
- Los del contenedor Ubuntu (aarch64) ejecutados **dentro** del proot.

## 5 · Las trampas

- Descargar «linux» y suponer que corre: mira la arquitectura.
- Instalar un APK x86 en un teléfono ARM.
- Culpar a la app de un error de arquitectura.

## 6 · Ejercicio de hoy

```bash
uname -m
file $(command -v python)
```
1. Arquitectura del teléfono: ______
2. Arquitectura de un binario: ______
3. ¿Coinciden? ______
