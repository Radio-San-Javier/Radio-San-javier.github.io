# Escribir noticias desde tu computadora

Escribís la noticia y le mandás los archivos a la persona que publica el sitio.
No necesitás una cuenta de GitHub, entrar a Netlify ni compartir contraseñas.
Guardar el archivo en tu computadora **no publica nada en internet**.

## 1. Preparar una noticia

1. Pedile a quien publica una copia de la carpeta `plantillas/noticia/`.
2. Duplicá la carpeta para cada noticia. No escribas sobre la plantilla original.
3. Renombrá la copia con un nombre corto, sin espacios, tildes ni ñ. Por ejemplo: `encuentro-de-la-radio`.
4. Abrí el archivo `index.md` con un editor de texto, como Obsidian o VS Code.

No hace falta instalar Hugo ni Git. No uses Word para guardar este archivo.
Si usás TextEdit, elegí texto sin formato. El archivo debe seguir llamándose
`index.md`, no `index.md.txt`.

## 2. Completar el texto

El bloque entre las dos líneas `---` contiene los datos de la noticia:

```yaml
---
title: "Título de la noticia"
description: "Resumen breve de la noticia en una o dos frases."
draft: true
---
```

- Cambiá el texto de `title` por el título.
- Cambiá el texto de `description` por un resumen.
- Conservá las comillas y las líneas `---`. Dentro de esos campos podés usar comillas latinas: «una cita».
- Dejá `draft: true`. Significa borrador; quien publica lo cambiará después de revisar.

Debajo del segundo `---`, reemplazá el texto de ejemplo por la noticia.
La fecha de publicación la completa quien publica, no el editor.

Markdown es texto con algunas marcas sencillas:

| Para escribir | Usá |
|---|---|
| Un párrafo nuevo | Una línea en blanco entre párrafos |
| Un subtítulo | `## Más información` |
| Negrita | `**texto importante**` |
| Cursiva | `*texto en cursiva*` |
| Un elemento de lista | `- Primer punto` |
| Un enlace | `[Nombre del sitio](https://ejemplo.com)` |

No hace falta repetir el título al comienzo del cuerpo: el sitio ya lo muestra.

## 3. Agregar fotos (opcional)

Guardá las fotos dentro de la misma carpeta que `index.md`.
Para la foto principal usá el nombre `featured.jpg`, `featured.png` o `featured.webp`,
según el formato real. El sitio la reconoce automáticamente. Elegí una sola foto principal.

No cambies `.png` por `.jpg` para convertir una imagen: conservá su extensión real.
Si no tenés foto principal, no agregues ningún archivo; el sitio usa su imagen predeterminada.

Para mostrar otra foto dentro del texto, guardala como `entrevista.jpg`, por ejemplo, y escribí:

```md
![Integrantes de la radio durante la entrevista](entrevista.jpg)
```

El texto entre corchetes describe la foto para quienes no pueden verla.
Usá imágenes propias o con permiso y mandá también el crédito cuando corresponda.
No pegues imágenes desde Word: enviá los archivos de imagen.

## 4. Enviar para revisión

La carpeta puede quedar así:

```text
encuentro-de-la-radio/
├── index.md
├── featured.jpg       (opcional)
└── entrevista.jpg     (opcional)
```

Comprimí la carpeta como ZIP y mandala por el canal que acuerden.
Incluí solo el texto y las imágenes, no la configuración del editor.
Indicá tu nombre, si es una noticia nueva o una corrección, y cuándo querés publicarla.
Si corregís una noticia existente, mandá también su enlace.

Revisá antes de enviar:

- [ ] El título y el resumen están completos.
- [ ] Reemplazaste todos los textos de ejemplo.
- [ ] Los nombres, fechas y enlaces son correctos.
- [ ] Las fotos están incluidas y sus nombres coinciden con los del texto.
- [ ] Incluiste las fuentes y los créditos necesarios.
- [ ] El archivo sigue siendo `index.md` y tiene `draft: true`.

## Para quien publica

1. Revisá el texto, los enlaces y las imágenes recibidas.
2. Para una noticia nueva, copiá su carpeta dentro de `content/posts/`. Comprobá que no exista otra con el mismo nombre; no sobrescribas una noticia por accidente.
3. Para una corrección, ubicá la carpeta original y compará los cambios antes de reemplazar archivos. Conservá su nombre para no cambiar el enlace publicado.
4. Para una noticia nueva, agregá `date` dentro del bloque `---`. Usá la fecha y hora reales de publicación en Argentina, sin poner una fecha futura. Ejemplo de formato: `date: 2026-12-31T12:00:00-03:00`. Para una corrección, conservá la fecha original salvo decisión editorial.
5. Con Hugo 0.173.2, ejecutá `hugo server -D` y revisá la noticia localmente. `-D` permite ver borradores. Detené ese servidor cuando termines.
6. Cuando esté aprobada, cambiá únicamente `draft: true` por `draft: false` en esa noticia.
7. Ejecutá `hugo --gc --minify --panicOnWarning` y `python3 -m unittest discover -s tests`.
8. Revisá el diff y guardá el cambio en GitHub por el procedimiento habitual. Si Netlify está conectado a esa rama, reconstruirá el sitio. Confirmá el resultado en la web publicada.

La plantilla está fuera de `content/`: no se publica como noticia.
El acceso existente de Decap no se cambia con este procedimiento.
