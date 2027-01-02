# La Bandita 222 · Firmas y actualizaciones de extensiones (por qué una se marca obsoleta)

*Actualizaste una extensión y la app sigue diciendo «actualizar». Esto explica por qué y qué es una firma en este mundo.*

---

## 1 · Los tres datos de una extensión

1. `pkgName`: quién es.
2. `versionCode`: qué tan nueva es (número).
3. `libVersion` / firma: con qué API se compiló y quién la firmó.

La app compara: si `versionCode` sube → actualiza. Si la firma no coincide → conflicto.

## 2 · El issue real del linaje

Se documentó: tras actualizar, la app seguía ofreciendo actualizar. Causa medida: la comparación incluía `libVersion` (una versión inferida del nombre) además del `versionCode`, y una firma distinta marcaba la extensión obsoleta.
Es un caso perfecto de «el estado no significa lo que la app supone».

## 3 · Dos repositorios, mismo paquete

Si dos repos publican el mismo paquete con firmas distintas, verás la extensión dos veces (o una imposible de actualizar). La solución medida: una fila por paquete, con la firma del instalado.

## 4 · Qué puedes hacer tú

- Actualizar desde el mismo repositorio del que instalaste.
- Si una extensión no actualiza: desinstalar e instalar de una sola fuente (con la biblioteca respaldada).
- Reportar con: paquete, versión instalada, versión ofrecida, firma (si la app la muestra).

## 5 · Las trampas

- Mezclar repos con el mismo paquete.
- Forzar la instalación de un APK con otra firma (falla o duplica).
- Creer que «actualizar» siempre funciona.

## 6 · En esta casa (medido)

- Los issues propios #116 (AniZen) y #123 tratan justo esto, con propuestas medidas.
- El catálogo de extensiones debe tener una fila por paquete: la solución que se propuso.

## 7 · Ejercicio de hoy

En tu app de extensiones:
1. Una que se quede pidiendo actualizar: ______
2. Su versión instalada / ofrecida: ______
3. ¿Mismo repositorio?: ______
