# La Bandita 151 · El validador del molde: reglas que se ejecutan

*Duodécima herramienta. Una regla escrita en un documento se olvida; una regla escrita en un programa con pruebas se cumple.*

---

## 1 · La idea, con Feynman

El molde de las publicaciones tiene 13 comprobaciones (cabecera, mapa, FAQ, firma, meme, remate, fichas, prohibiciones, promesas, enlaces, longitud…). El validador es el que las ejecuta en vez de que alguien las recuerde.

## 2 · Sus 13 comprobaciones (C1–C13 + las nuevas)

- C1 cabecera: NN de dos dígitos + fecha.
- C2/C2b mapa: 5–12 secciones y **todas existen** de verdad.
- C3/C4/C5 firma y FAQ.
- C6 meme antes de firma; C7 remate después.
- C8 fichas: ★N con URL, fecha y licencia en su línea.
- C9 prohibidas; C10 promesas de vigilancia; C13 meta-comentarios.
- C11 enlaces del cuerpo = sección de enlaces (código excluido).
- C12/C14 longitud (máx/mín de la casa); C16 plataforma; C17 secciones nuevas obligatorias.
- C15 notas al pie con fecha.

## 3 · Lo que enseñó construirlo

Las pruebas del propio validador encontraron **fallos en el validador**: el mapa se comparaba consigo mismo, la FAQ contaba todo el documento, los conjuntos de enlaces se restaban mal. Se corrigió a sí mismo 3 veces antes de aprobar una pieza.

## 4 · Por qué muerde

- Se prueba a propósito la pieza mala (sin firma, con superlativo, con promesa): debe ponerse roja.
- 13 pruebas hoy, todas verdes.

## 5 · Las trampas

- Ajustar el validador a la pieza (en vez de la pieza al molde).
- Falsos positivos que se «arreglan» debilitando la regla.
- No ejecutarlo antes de publicar.

## 6 · Ejercicio de hoy

Toma una regla que te hayas puesto («no como frente a la pantalla») y escríbela como comprobación:
1. Cómo se mide: ______
2. Cuándo es rojo: ______
3. Cómo lo saboteas para probarla: ______
