# La Bandita 217 · Emergencia: «mi biblioteca desapareció»

*El susto más grande: abres la app y no hay nada. Casi siempre se recupera. Estos son los pasos, en orden, sin hacer nada irreversible.*

## 1 · Primero: no hagas nada que borre
- No desinstales.
- No borres datos de la app.
- No la actualices ahora mismo.

## 2 · Comprueba lo básico
1. ¿Estás en el perfil/usuario correcto de la app?
2. ¿Cambió la app (actualización) justo antes?
3. ¿Es una categoría oculta o un filtro activo («solo leídos», «búsqueda vacía»)?
4. ¿Cambiaste de almacenamiento (SD) o de carpeta?

## 3 · Recupera con respaldo (el camino bueno)
1. Busca tu último respaldo (zip/tachibk/JSON) y su fecha.
2. Ajustes → Datos → Restaurar → elige el archivo.
3. Verifica los números (series, capítulos, categorías).
4. Si falla: prueba uno anterior (a veces el último está a medias).

## 4 · Si no hay respaldo
- Mira si la app guarda copias automáticas (muchas sí, en su carpeta).
- Revisa la carpeta de la app (con permisos) por ficheros .bak, .db, .zip.
- ¿Tienes la app en otro dispositivo con rastreador sincronizado? Importa desde el rastreador.
- Último recurso: recuperar la base de datos (sqlite) con herramientas de recuperación, si no está corrupta.

## 5 · Lo que NO se debe hacer
- Restaurar el respaldo de OTRA app esperando que funcione (a veces, pero puede mezclar).
- Instalar encima otra versión sin respaldo.
- Asumir «se borró todo» sin mirar carpeta y rastreador.

## 6 · Después: prevenir
- Respaldo automático mensual (parte 209).
- Restauración probada (parte 203).
- Progreso también en un rastreador (parte 28).

## 7 · En esta casa (medido)
- Un respaldo grande puede matar la app al restaurarse (OOM): usa respaldos más pequeños o una versión con streaming.
- Se comprobó que restaurar un respaldo entre apps compatibles funciona, con pérdidas declaradas.
- Los formatos más comunes: .tachibk (protobuf), JSON/ZIP.

## 8 · Ejercicio de hoy
Simula el susto (en una copia):
1. Copia tu biblioteca a un sitio seguro.
2. Borra un registro de prueba.
3. Restaura del respaldo.
4. Verifica que volvió.
Ese simulacro, hecho hoy, vale por mil tranquilidades mañana.

## 9 · Preguntas del susto

**¿Y si el respaldo también falla?**
Prueba con uno anterior: los respaldos se corrompen a veces y por eso se guardan varios. Si ninguno abre, recupera la base de datos de la app (con ayuda de alguien técnico) antes de desinstalar.

**¿La desinstalación arregla algo?**
Casi nunca: borra los datos que quieres recuperar. Solo después de tener todo importado.

**¿Cuánto tarda en recuperarse?**
Un respaldo normal, minutos. Si la app se cierra al restaurar (memoria), trocea o usa otra versión.

**¿Pierdo las descargas?**
Depende: suelen vivir en otra carpeta. Respáldalas aparte antes de tocar nada.
