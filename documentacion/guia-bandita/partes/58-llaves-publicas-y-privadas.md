# La Bandita 58 · Llaves públicas y privadas (la criptografía, en claro)

*La firma de un APK, el candado del navegador, tu 2FA… todos usan el mismo truco: dos llaves. Esta parte lo explica con una analogía que no se olvida.*

---

## 1 · La idea, con Feynman

Imagina un buzón con dos llaves:
- la **pública**: la puedes dar a todo el mundo, sirve para **meter** cartas (cerrar el buzón);
- la **privada**: solo la tienes tú, sirve para **sacar** las cartas (abrir el buzón).

Cualquiera puede escribirte, solo tú leer. Eso es **cifrar**.

Y al revés para **firmar**: si cierras un sobre con TU llave privada, cualquiera con la pública comprueba que solo tú pudiste cerrarlo.

---

## 2 · Las dos funciones

| Quieres | Usa | Resultado |
|---|---|---|
| Que solo yo lea | pública del receptor para cerrar | solo su privada abre |
| Que todos sepan que fui yo | privada del autor para firmar | su pública verifica |

---

## 3 · Dónde lo usas sin saberlo

- **El candado del navegador (HTTPS)**: el sitio presenta un certificado firmado; tu navegador comprueba con la clave pública de la autoridad.
- **La firma del APK**: dice quién hizo la app (se comprueba con `apksigner`).
- **GitHub con SSH**: tu llave privada en el equipo, la pública registrada en tu cuenta.
- **2FA/TOTP**: un secreto compartido genera códigos (otro truco, pero primo hermano).
- **Firmas de releases** (Sigstore): verificar que un binario lo publicó quien dice.

## 4 · Las trampas (las que de verdad importan)

- **La privada NUNCA se comparte**: ni se pega, ni se sube a un repo, ni se manda por chat. La pública sí.
- **Perder la privada = perder la identidad**: se guarda con respaldo seguro.
- **El candado del navegador no dice «buen sitio»**: dice «este sitio es quien dice ser». Un estafador también puede tener candado.
- **Confundir cifrar con hashear**: el hash es una huella, no un buzón.
- **«Cifrado de extremo a extremo» sin más**: pregunta qué llaves y quién las tiene.

## 5 · En esta casa (medido)

- las llaves de las forjas viven en ficheros `600`/carpetas `700` y nunca se imprimen.
- La firma del APK de la app se verifica antes de publicar: cambiar de firma rompe las actualizaciones de quien ya la tiene.
- El sello de la-bandita se firma con Sigstore desde su CI, y se verifica sin llave (`atestacion_verificar.py`).

## 6 · Ejercicio de hoy

1. Encuentra un sitio HTTPS y pulsa el candado: quién emitió su certificado: ______
2. ¿Ese sitio tiene candado y es de confianza? (el candado no basta): ______
3. ¿Tu 2FA usa app o SMS? ______

El punto 2 es el que salva: el candado dice identidad, no bondad.
