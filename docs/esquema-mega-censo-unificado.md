# Esquema del Mega-Documento Censado Unificado (v1.0-borrador)

> **Objeto:** Estructura oficial del documento único que integrará toda la base de conocimiento del proyecto La Bandita (publicaciones, reglas, censos, commits, repositorios GitHub/GitLab, bitácoras, auditorías, diagramas y decisiones). Este esquema es la plantilla que se completará fase por fase conforme al plan del **Mega-Censo Unificado**.

---

## 0. Portada y metadatos del documento

| Campo | Valor |
|-------|-------|
| Título | Mega-Documento Censado Unificado — La Bandita Archivo |
| Versión | v1.0-borrador |
| Fecha de creación | 2027-01-01 |
| Responsable | Partícula-1 (Agente La Bandita) |
| Estado | Borrador pendiente de validación |
| Licencia | CC-BY-4.0 |
| Checksum SHA-256 | *(pendiente de generación en fase 4)* |

---

## 1. Tabla de contenido automática

*(Se rellena automáticamente al cerrar el documento con los índices temático, alfabético y de palabras clave.)*

---

## 2. Glosario de términos y acrónimos

*(Definición de cada término técnico, abreviatura, acrónimo y concepto clave utilizado en el documento. Fuente trazable: norma interna, estándar ISO, documento fuente.)*

---

## 3. Ámbito y marco normativo

### 3.1. Reglas de la casa (vigentes)
1. Sin URLs de sitios de lectura: solo nombres de fuente en backticks.
2. Etiquetas tipo fuente: (oficial), (fansub), (scanlation), (agregador).
3. Límites de tamaño: META ≤48k; pública/privada 50k-84k.
4. Categorización por paquete: .es. (dedicado) vs .all. (general).
5. Tipo de fuente y tipo de formato son preguntas separadas.

### 3.2. Normativas aplicables
- ISO 27001 (seguridad de la información)
- ISO 9001 (gestión de calidad)
- Reglamento interno de documentación de La Bandita

---

## 4. Inventario de activos (resultado del Paso 1 – Auditoría)

### 4.1. Repositorios locales auditados
| Repositorio | Archivos totales | Bytes totales | Branches | Tags | Último commit |
|-------------|-----------------|---------------|----------|------|---------------|
| la-bandita-archivo | N | X | Y | Z | hash SHA-1 |
| entorno-de-herramientas-de-trabajo | N | X | Y | Z | hash SHA-1 |

### 4.2. Repositorios remotos (GitHub + GitLab)
| Origen | Repositorio | Descripción | Última actividad | Lenguaje | Estado |
|--------|-------------|-------------|------------------|----------|--------|
| GitHub | la-bandita-archivo | ... | ... | HTML | activo |
| GitHub | entorno-de-herramientas-de-trabajo | ... | ... | Rust | activo |
| GitLab | la-bandita-archivo | ... | ... | ... | espejo |
| ... | ... | ... | ... | ... | ... |

### 4.3. Archivos por tipo de extensión
| Extensión | Cantidad | Tamaño total (bytes) |
|-----------|----------|----------------------|
| .md | N | X |
| .py | N | X |
| .json | N | X |
| ... | ... | ... |

### 4.4. Archivos con bloques de censo y cobertura de formatos
| Archivo | Censo del Proyecto Nox | Cobertura de formatos |
|---------|------------------------|-----------------------|
| publicaciones/25-extensiones-en-espanol-manga-anime-novela.md | Sí | Sí |
| ... | ... | ... |

---

## 5. Matriz de trazabilidad (Ítem → Origen)

| Ítem/documento | Origen (correo/ticket/repo/PR/commit/reunión) | SHA-1 / GUID | Fecha | Responsable | Normativa respaldante | Estado |
|----------------|-----------------------------------------------|--------------|-------|-------------|----------------------|--------|
| Publicación 25 (tipos de fuente) | commit ddbed1b36 | ddbed1b36 | ... | Partícula-1 | Reglas de la casa | Activo |
| Publicación 25 (cobertura formatos) | commit 83f5bbe1b | 83f5bbe1b | ... | Partícula-1 | Reglas de la casa | Activo |
| Censo Project Nox | commit 36c2cd08b | 36c2cd08b | ... | Partícula-1 | Reglas de la casa | Activo |
| Enriquecimiento global | commit 521a5d65a | 521a5d65a | ... | Partícula-1 | Reglas de la casa | Activo |
| Procedimiento Censado Universal | commit 1bcdb37e5 | 1bcdb37e5 | ... | Partícula-1 | Reglas de la casa | Activo |
| ... | ... | ... | ... | ... | ... | ... |

---

## 6. Matriz RACI (Responsable, Aprobador, Consultado, Informado)

| Tarea | Responsable | Aprobador | Consultado | Informado |
|-------|-------------|-----------|------------|-----------|
| Recolección de datos (censo) | ... | ... | ... | ... |
| Validación cruzada | ... | ... | ... | ... |
| Publicación del mega-documento | ... | ... | ... | ... |
| Actualización trimestral CI/CD | ... | ... | ... | ... |

---

## 7. Esquema de capítulos y subcapítulos

| Capítulo | Subcapítulos | Descripción breve |
|----------|--------------|-------------------|
| 1. Introducción y alcance | 1.1 Objetivo, 1.2 Alcance, 1.3 Limitaciones | Qué cubre el documento y qué no. |
| 2. Marco normativo | 2.1 Reglas de la casa, 2.2 ISO/reglamentos internos | Normas obligatorias. |
| 3. Metodología Feynman | 3.1 Descomposición de conceptos, 3.2 Ejemplos concretos | Cómo se explica cada proceso paso a paso. |
| 4. Censo de datos | 4.1 Índices JSON, 4.2 Scripts de extracción, 4.3 Estadísticas | Proceso de recolección y validación. |
| 5. Publicaciones (inventario) | 5.1 Publicación 25, 5.2 Resto (01-27), 5.3 Variantes META/PRIVADA | Detalle de cada pieza. |
| 6. Repositorios remotos | 6.1 GitHub, 6.2 GitLab, 6.3 Forks, 6.4 Bitbucket/Azure DevOps | Mapeo completo. |
| 7. Trazabilidad | 7.1 Matriz ítem→origen, 7.2 SHA-1, 7.3 Historial de commits | Auditoría. |
| 8. Plan de mantenimiento | 8.1 Ciclo trimestral, 8.2 CI/CD, 8.3 Alertas, 8.4 KPIs | Cómo se mantiene vigente. |
| Apéndices | A. Glosario, B. Checksums SHA-256, C. FAQ, D. Diagramas BPMN/Gantt/PERT | Material de apoyo. |

---

## 8. Plan de fases y hitos (Paso 2 – Planificación)

| Fase | Hito | Entregable | Fecha límite estimada | KPI |
|------|------|------------|-----------------------|-----|
| 1 | Auditoría local y remota | JSON de auditoría + matriz de inventario | 7 días hábiles | #archivos auditados |
| 2 | Mapeo de repositorios remotos | Lista de repos GitHub/GitLab con metadatos | 7 días hábiles | #repos mapeados |
| 3 | Diseño del esquema (este documento) | Esquema markdown v1.0 | 10 días | #secciones definidas |
| 4 | Consolidación y publicación | Mega-documento final + checksum SHA-256 + backup 3-2-1 | 30 días | Documento íntegro publicado |
| 5 | Revisión trimestral | Actualización vía CI/CD + alertas | Cada 3 meses | Tasa de cumplimiento |

---

## 9. Métricas y KPIs de calidad

| Indicador | Meta | Frecuencia de medición |
|-----------|------|------------------------|
| % de ítems censados | 100 % | Cada ciclo |
| Errores detectados y corregidos | 0 residuales | Cada ciclo |
| Tiempo medio de revisión por ítem | < 4 horas | Cada ciclo |
| Tasa de cumplimiento de plazos | ≥ 95 % | Cada ciclo |

---

## 10. Diagrames y artefactos visuales (pendientes de dibujo)

- Diagrama BPMN: flujo de censado universal.
- Diagrama de secuencia: validación de datos entre scripts y repositorios.
- Diagrama de Gantt: plan de fases del mega-documento.
- Diagrama PERT: dependencias entre hitos.
- Diagrama de arquitectura: repositorios locales ↔ remotos ↔ mega-documento.

---

## 11. Apéndices

- **A.** Glosario detallado.
- **B.** Tabla de checksums SHA-256 de cada sección del documento.
- **C.** Preguntas frecuentes (FAQ).
- **D.** Índice de palabras clave.
- **E.** Historial de cambios (changelog) con fecha, responsable y descripción.

---

> **Nota:** Este esquema es el esqueleto oficial. Cada capítulo se rellenará con los datos extraídos en las fases del Mega-Censo Unificado, aplicando el método Feynman (desglose paso a paso, ejemplos concretos, contraejemplos, lenguaje sencillo) y la trazabilidad completa requerida.
