# La Bandita 165 · El mapa del taller completo (25 herramientas)

*Última pieza de esta serie: el estante entero en una tabla. Cada herramienta, qué hace y qué la prueba.*

---

## 1 · El estante

| # | Herramienta | Qué hace | Su prueba |
|---|---|---|---|
| 1 | `espejo.py` | estado de 13 repos por API, historial JSONL | autoprueba 12 |
| 2 | `sonda_sync.py` | sabe si el espejo distingue cambio de ruido | 6 comprobaciones |
| 3 | `vigia_issues.py` | busca el commit que cierra, no el síntoma | 16 |
| 4 | `compuertas` (vara) | 21+ puertas de una casa de reglas | 110 pruebas |
| 5 | `acta.py` | registra con estado y no borra filas en 0 | autoprueba 8 |
| 6 | `portero-taller.py` | 12 comprobaciones antes de trabajar | LISTO hoy |
| 7 | `validador_publicacion.py` | 13 comprobaciones del molde | 13 pruebas |
| 8 | `clasificar_enlaces_meta.py` | riesgo de enlaces por plataforma | corrido hoy |
| 9 | `recortar_meta.py` | recorta Meta al corte medido (48k) | 8 piezas |
| 10 | `empujar_carpeta.py` | sube carpeta por API + lectura de vuelta | 10+ pushes |
| 11 | `empujar_por_api.py` | sube ficheros concretos, genérico | compila |
| 12 | `comparar.py` | local vs remoto por sha de blob | 13 repos |
| 13 | `sincronizar.sh` | remoto → local, con candado | 47 ficheros |
| 14 | `ojo_indices.py` | rastrea índices a profundidad acotada | 124 enlaces |
| 15 | `clasificar_arbol.py` | árbol de 3 ramas (actual/viejo/beta) | 115/6/3 |
| 16 | `verificar_enlaces.py` | enlaces de la guía maestra | 141 URLs |
| 17 | `contar_herramientas.py` | la cifra desde un archivo | 2 pruebas |
| 18 | `retomar.sh` | reanudar tras apagón | ejecutado hoy |
| 19 | `portero-taller.py` | (véase 6) | |
| 20 | `validar_publicacion.py` | (véase 7) | |
| 21 | `inventario_entorno.py` | el entorno, generado | 25/25 |
| 22 | `doctor.py` | diagnóstico del taller | LISTO |
| 23 | `v2/*` (bancos) | pruebas de lógica portada (15 bancos) | JUnit consola |
| 24 | `ojear.py` | estado real de issues propios | vivo |
| 25 | `plan.py` | el plan de hoy, no el de ayer | 13 |

*(Se cuentan los programas; los números de prueba son los que cada uno imprime hoy.)*

## 2 · Lo que comparten

- Salida de herramienta como prueba.
- Fecha al lado del dato.
- Fallan en voz alta, no en silencio.

## 3 · Lo que no son

No son la app: son el taller de verificación. No publican nada en repos ajenos sin permiso. No sustituyen tu criterio.

## 4 · La regla del estante

Una herramienta sin prueba no entra. Una rota no se usa: se arregla. El índice se regenera (nunca se recuerda).

## 5 · Ejercicio de hoy

Elige tres del estante y léelas (su docstring dice qué hacen). ¿Cuál usarías mañana?
1. ______ 2. ______ 3. ______

## 6 · Cómo se instala el taller en otro teléfono

1. Termux (o AntiGem) con `git`, `python`, `gh` y `jq`: `pkg install git python gh jq`.
2. Autenticar `gh`: `gh auth login`.
3. Traer el taller: `gh repo clone Alex17273747576777/entorno-de-herramientas-de-trabajo` (o tu propio fork).
4. Entrar en `taller-herramientas/` y ejecutar el portero: `python3 portero-taller.py` (debe decir LISTO).
5. Configurar las rutas con variables, no con memoria: `ESPEJO_TOKENS`, `ARBOL_ENTRADA`, `GUIA_DIR` (cada herramienta tiene la suya).
6. Primera pasada segura: `python3 espejo.py --autoprueba` (no toca la red de verdad: es la prueba).
7. Y solo entonces, la pasada real.

En 10 minutos tienes el mismo taller, y con las mismas reglas: cada herramienta con su prueba y cada dato con su fecha.

Y una última cosa: si alguna herramienta de este estante no te sirve, no la uses; si una te miente, repórtalo con su salida; y si mejoras alguna, mándala de vuelta con su prueba. El taller no es mío: es de quien lo use con cuidado.
Y recuerda: el objetivo de este taller no es tener muchas herramientas, sino que cada cosa que publiques tenga detrás una salida que la sostenga.
Ese es el criterio: la salida primero, la opinión después.
Ese es el criterio que sostiene todo el estante: la salida de la herramienta primero, y la opinión solo después de que hable la medida.
