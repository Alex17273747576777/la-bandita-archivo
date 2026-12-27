# La Bandita 190 · Los comandos del sistema que valen oro

*Cinco familias de comandos que sirven para todo (sin root, desde ADB o Shizuku). Con ellos se diagnostica la mitad de los problemas.*

---

## 1 · `getprop` · lo que el teléfono declara

```bash
getprop ro.product.model
getprop ro.build.version.release
getprop ro.product.cpu.abi
```
Cuando una app dice «dispositivo no compatible», aquí se ve la verdad.

## 2 · `dumpsys` · el estado de cada servicio

```bash
dumpsys meminfo <paquete> | head -12
dumpsys battery
dumpsys package <paquete> | grep -i version
dumpsys deviceidle | head -5
```
Es el monitor del sistema: memoria, batería, versión de la app, doze.

## 3 · `pm` · paquetes

```bash
pm list packages | wc -l
pm list packages -d          # deshabilitadas
pm disable-user <paquete>     # congelar (reversible: pm enable)
pm uninstall -k --user 0 <paquete>   # quitar para tu usuario
cmd package install-existing <paquete>  # devolverla
```

## 4 · `am` · actividades

```bash
am start -n paquete/.Actividad    # abrir
am force-stop <paquete>          # cerrar de verdad
```

## 5 · `settings` y `wm` · ajustes

```bash
settings get global window_animation_scale
settings put global window_animation_scale 0.5
wm density        # y wm density reset
wm size
```

## 6 · Las trampas

- `pm uninstall` sin saber reinstalar: apunta el comando de vuelta.
- `settings put` sin anotar el valor original.
- Usar comandos sin entender qué cambian.

## 7 · En esta casa (medido)

- AniZen: 18 permisos leídos del manifest; ShinKu: 6 issues contrastados con la API.
- El estado vivo de la cuenta: 13 repos, cabezas y fecha.

## 8 · Ejercicio de hoy

```bash
getprop ro.product.model; dumpsys battery | head -3; pm list packages | wc -l
```
1. Modelo: ______ 2. Batería: ______ 3. Paquetes: ______
