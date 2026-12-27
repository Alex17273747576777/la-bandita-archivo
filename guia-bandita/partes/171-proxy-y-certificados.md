# La Bandita 171 · Proxy y certificados: por qué a veces no conecta

*Un proxy mal puesto (o un certificado que no cuadra) da errores raros: «no conecta», «certificado inválido», «timeout». Esto los separa.*

---

## 1 · La idea, con Feynman

El proxy es un intermediario que reenvía tus cartas. Si la dirección del intermediario está mal, las cartas no llegan aunque el destinatario exista.
El certificado es el sello del destinatario: si no cuadra, el navegador desconfía (y hace bien).

## 2 · Los errores y su causa

| Error | Causa probable |
|---|---|
| `Connection refused` | nada escucha en ese puerto (proxy/servidor) |
| `Connection timed out` | red o firewall bloquea |
| `Could not resolve host` | DNS (parte 170) |
| `certificate verify failed` | certificado caducado, proxy que intercepta o reloj mal |
| `407 Proxy Authentication Required` | el proxy pide usuario/contraseña |
| `502 Bad Gateway` | el proxy no llega al destino |

## 3 · Las variables del proxy

```bash
echo "$HTTP_PROXY" "$HTTPS_PROXY" "$NO_PROXY"
curl -I --max-time 20 https://example.com   # con proxy
curl -I --noproxy '*' --max-time 20 https://example.com   # sin proxy
```
Compara: si sin proxy funciona y con proxy no, el proxy es el culpable.

## 4 · El certificado

- Caducado: el sitio debe renovarlo (no es tu problema).
- Reloj mal: el teléfono cree otra fecha → «caducado» falso.
- Proxy que intercepta: su certificado no está en tu confianza → aviso.

## 5 · Las trampas

- Desactivar la verificación (`-k`) para que «funcione»: haces el error invisible, no lo arreglas.
- Culpar a la app.
- Instalar certificados de cualquiera: el que intercepta podría leer todo.

## 6 · Ejercicio de hoy

```bash
echo "$HTTPS_PROXY"
curl -sI --max-time 15 https://github.com | head -1
```
1. Proxy configurado: ______ 2. Código sin proxy: ______ 3. Conclusión: ______
