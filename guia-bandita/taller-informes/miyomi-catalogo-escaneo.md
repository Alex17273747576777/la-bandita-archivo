# miyomi.app · escaneo de todo el catálogo y de lo que falta (2026-12-15)

Fuente: `https://miyomi.app/api/apps` y `/api/extensions` (200 OK hoy) + API de GitHub para cada repo del catálogo.

## El catálogo, medido entero
- **249 recursos** enlistados: 183 apps + 66 extensiones.
- De las apps, **175 tienen URL de repositorio** (el resto se declara sin URL, no se inventa).
- Medidos los repos: **187 líneas** (algunas entradas traen más de una URL), **10 no accesibles** (404/privado) y **7 archivados**.
- Los 10 clones del linaje (los forks más activos) ya escaneados aparte.

## Lo que NO está en el catálogo (y debería sugerirse)
De 21 proyectos conocidos por esta casa, **14 sí están** y **7 faltan**:

| Recurso | Qué es |
|---|---|
| `ifritraen/kisara` | lector de manga (fork de Komikku) |
| `NuvioMedia/NuvioMobile` | cliente de vídeo multiplataforma |
| `antigem/antigem` | la app de esta conversación |
| `ProjectNox-org/project-nox-app` | app de Project Nox |
| `ProjectNox-org/manga-extensoes` | extensiones de manga |
| `ProjectNox-org/anime-extensoes` | extensiones de anime |
| `ProjectNox-org/novel-extensoes` | extensiones de novela |

## El fallo del modo claro, investigado en el código
- El tema claro del sitio (`src/index.css:52`) es correcto en su base: texto `#0F172A` sobre fondo `#FFFDFA`.
- Candidatos medidos: **86 usos de `text-white`** en componentes (la mayoría sobre fondos de color, legítimos) y varios fondos fijos (`bg-black/10`, `bg-white/20 text-white` en `GuidesPage.tsx:251`).
- **No es concluyente por análisis estático**: hace falta saber en qué página se ve el fallo para reproducirlo y señalarlo con línea. Se declara en vez de adivinar.
