# Radio San Javier

Sitio web de Radio San Javier, hecho con [Hugo](https://gohugo.io/) y el tema Blowfish.

## Agregar contenido

El flujo inicial para los editores es escribir localmente y enviar la noticia para revisión.
No necesitan cuentas de GitHub ni dar acceso al repositorio a otro servicio:

- [Guía para escribir y enviar noticias](docs/escribir-noticias-localmente.md).
- [Carpeta modelo para duplicar](plantillas/noticia/), con `index.md` en borrador.

Quien publica revisa el material, completa la fecha y lo incorpora en `content/posts/`.
La plantilla está fuera de `content/` y no aparece en el sitio.

También sigue disponible la [guía del editor web Decap](docs/tutorial-agregar-contenido.md).
Esa guía incluye placeholders para capturas de pantalla en `docs/images/`.
El acceso existente no se desactiva ni se migra a DecapBridge con este flujo.

## Desarrollo local

Versiones comprobadas: **Hugo 0.173.2**, **Blowfish 3.17.0** y **Decap CMS 3.20.0**.
Instalar Hugo 0.173.2 desde sus [releases oficiales](https://github.com/gohugoio/hugo/releases/tag/v0.173.2).
El tema incluye sus recursos compilados; no hace falta instalar dependencias npm.

Después de clonar el repositorio, inicializar el tema en el commit fijado:

```bash
git submodule update --init --recursive
hugo version
hugo server -D
```

Luego abrir la URL local que indique Hugo. `-D` muestra borradores solo en desarrollo.

## Compilación y Netlify

`netlify.toml` fija Hugo 0.173.2, el comando `hugo --gc --minify` y la salida `public/`.
Git guarda el commit exacto de Blowfish en el submódulo `themes/blowfish/`.
No usar `git submodule update --remote` durante el despliegue: debe respetar ese commit.

Para comprobar una actualización antes de publicarla:

```bash
hugo --gc --minify --panicOnWarning
python3 -m unittest discover -s tests
```

Las pruebas necesitan Python 3. Revisan navegación, recursos JavaScript, búsqueda,
reproductores, RSS y la versión de Decap. No descargan ni reproducen audio.
Si se genera el sitio en otra carpeta, indicar su ruta con `SITE_OUTPUT` al ejecutar las pruebas.

Antes de integrar cambios en `main`, usar un Deploy Preview de una pull request, si
está habilitado en Netlify. Comprobar allí el menú en escritorio y móvil, la búsqueda,
las páginas de programas y los RSS. El acceso al panel privado de Netlify es necesario
para confirmar la rama de producción, los previews y cualquier ajuste de compilación
que no esté en este repositorio.

## Mantenimiento del editor

`static/admin/index.html` fija Decap CMS 3.20.0 para evitar cambios automáticos desde el CDN.
Actualizar esa versión por separado y comprobar el acceso y la edición antes de publicarla.

El backend actual sigue siendo `git-gateway`. [Netlify lo declaró obsoleto](https://docs.netlify.com/manage/security/secure-access-to-sites/git-gateway/):
continúa funcionando en sitios existentes, pero no recibe correcciones funcionales.
No desactivarlo antes de preparar y comprobar su reemplazo.

La migración queda pendiente. Primero hay que confirmar si cada editor puede usar una
cuenta de GitHub. Después se puede elegir el backend y configurar la autenticación.
Antes del cambio, comprobar con un editor autorizado: invitación o acceso, carga de
imágenes y guardado de un borrador. Esas comprobaciones pueden escribir en el repositorio;
no forman parte de las pruebas automáticas locales.

## Editor simple de contenido

El sitio usa Decap CMS para edición simple desde el navegador.

Archivos:

- `static/admin/index.html`
- `static/admin/config.yml`

Ruta pública:

```txt
/admin/
```

Desde ahí se pueden editar:

- noticias;
- páginas de programas;
- episodios de cada programa;
- datos de radio/streaming;
- publicidades.

Los episodios creados desde el CMS usan:

```yaml
cmsType: "episode"
```

Ese campo permite que Decap muestre episodios sin confundirlos con los `_index.md` de los programas.

## Reglas generales

- No editar `public/` a mano: es salida generada por Hugo.
- No editar `themes/blowfish/` salvo que sea estrictamente necesario.
- Para cambiar contenido editorial, usar `content/`.
- Para cambiar datos estructurados como programación, publicidades, clima o streaming, usar `data/`.
- Para episodios/podcasts, usar páginas dentro de `content/programas/<programa>/<episodio>/index.md`.

---

## Datos del sitio (`/data`)

La carpeta `data/` contiene archivos JSON que alimentan partes dinámicas del sitio. La idea es cambiar estos archivos cuando se quiere modificar información estructurada sin tocar templates HTML.

### `data/radio.json`

Datos generales de la radio y del streaming en vivo.

Se usa en:

- el reproductor embebido de la home;
- el reproductor popup `/radio-player.html`.

```json
{
  "name": "Radio San Javier",
  "frequency": "89.3 FM",
  "tagline": "La radio del pueblo",
  "streamUrl": "https://.../stream",
  "streamType": "audio/mpeg"
}
```

Para cambiar la URL del streaming, modificar `streamUrl`.

---

### `data/grilla.json`

Define la programación semanal de la radio.

Se usa en:

- la grilla completa de programación;
- la tira de programación del día en la home.

Cada programa tiene esta forma:

```json
{
  "nombre": "Es lo que hay",
  "hora_inicio": 10,
  "duracion": 2,
  "dias": [0, 1, 2, 3, 4],
  "tipo": "radio_sanjavier",
  "link": "/programas/es_lo_que_hay/"
}
```

#### Índice de días

| Número | Día |
|---:|---|
| 0 | Lunes |
| 1 | Martes |
| 2 | Miércoles |
| 3 | Jueves |
| 4 | Viernes |
| 5 | Sábado |
| 6 | Domingo |

#### Tipos de programa

- `radio_sanjavier`: programas hechos en Radio San Javier.
- `retransmitido`: programas retransmitidos.
- `musical`: franjas musicales.

El campo `link` es opcional. Si se agrega, el programa queda clickeable en la grilla.

---

### `data/publicidades.json`

Define anunciantes/publicidades.

```json
{
  "nombre": "Almacén Don Pepe",
  "imagen": "/publicidades/almacen-don-pepe.svg",
  "link": "#",
  "activo": true,
  "ubicaciones": ["home", "es_lo_que_hay"]
}
```

Campos:

- `nombre`: nombre del anunciante.
- `imagen`: ruta pública de la imagen. Normalmente apunta a archivos dentro de `static/publicidades/`.
- `link`: URL de destino al hacer click.
- `activo`: `true` para mostrar, `false` para ocultar sin borrar.
- `ubicaciones`: lugares donde se muestra la publicidad.

#### Imágenes de publicidades

Las imágenes deberían guardarse en:

```txt
static/publicidades/
```

Y en `data/publicidades.json` se referencian sin `static`, así:

```json
{
  "imagen": "/publicidades/nombre-del-archivo.svg"
}
```

También pueden usarse `.png`, `.jpg` o `.webp`, por ejemplo:

```json
{
  "imagen": "/publicidades/almacen-don-pepe.png"
}
```

Ubicaciones usadas actualmente:

- `home`: publicidades en la home.
- `es_lo_que_hay`: publicidades asociadas al programa Es lo que hay.

---

### `data/clima.json`

Contiene datos de clima mostrados en la home.

Este archivo se actualiza automáticamente con GitHub Actions usando Open-Meteo.

Archivos relacionados:

- `.github/workflows/clima.yml`
- `scripts/actualizar_clima.py`

No conviene editarlo a mano salvo para pruebas puntuales.

---

## Programas, episodios y audios

Cada programa vive dentro de:

```txt
content/programas/<slug_del_programa>/
```

Ejemplo:

```txt
content/programas/acha_y_machete/
  _index.md
  acha-y-machete-104/
    index.md
```

La página `_index.md` describe el programa. Cada episodio o publicación del programa es una carpeta con su propio `index.md`.

### Metadata de podcast del programa

Para que un programa tenga RSS de podcast completo, agregar en su `_index.md` un bloque `podcast`:

```yaml
---
title: "Acha y Machete"
description: "Programas de Acha y Machete en Radio San Javier."
podcast:
  author: "Acha y Machete"
  ownerName: "Radio San Javier"
  ownerEmail: "comunicacionradiosj@gmail.com"
  description: "Programas de Acha y Machete en Radio San Javier."
  category: "Society & Culture"
  explicit: "no"
  image: "https://archive.org/download/.../imagen.jpg"
---
```

El RSS del programa queda disponible en:

```txt
/programas/<slug_del_programa>/index.xml
```

Ejemplo:

```txt
/programas/acha_y_machete/index.xml
```

Ese RSS incluye tags para clientes genéricos y plataformas tipo Apple Podcasts, Spotify y YouTube Podcasts.

### Subir un episodio con audio

En el episodio, usar esta estructura:

```yaml
---
title: "Acha y Machete #104"
date: 2026-07-17T18:00:00-03:00
description: "Música de Bolivia. Programa emitido el 17/7/26."
rss_description: "Música de Bolivia. Programa emitido el 17/7/26."
draft: false
duration: "1:58:34"
image: "https://archive.org/download/acha-y-machete-104-17-7-26.mp-3_202607/BOLIVIA%20MUSICA.jpg"
archive:
  id: "acha-y-machete-104-17-7-26.mp-3_202607"
  url: "https://archive.org/details/acha-y-machete-104-17-7-26.mp-3_202607"
  image: "https://archive.org/download/acha-y-machete-104-17-7-26.mp-3_202607/BOLIVIA%20MUSICA.jpg"
audio:
  - "https://archive.org/download/acha-y-machete-104-17-7-26.mp-3_202607/ACHA%20Y%20MACHETE%20104%20-%2017-7-26.mp3.mp3"
enclosures:
  - url: "https://archive.org/download/acha-y-machete-104-17-7-26.mp-3_202607/ACHA%20Y%20MACHETE%20104%20-%2017-7-26.mp3.mp3"
    type: "audio/mpeg"
    length: 284549818
---

{{< archive-player id="acha-y-machete-104-17-7-26.mp-3_202607" >}}
```

Campos importantes:

- `description`: descripción visible del episodio.
- `rss_description`: descripción específica para RSS/podcast.
- `duration`: duración del audio. Formato recomendado: `HH:MM:SS` o `MM:SS`.
- `image`: imagen del episodio para OpenGraph y podcast.
- `archive.id`: identificador del item en Archive.org.
- `audio`: lista simple de URLs de audio. Debe ser una lista de strings para no romper metadata/OpenGraph del tema.
- `enclosures`: lista con metadata completa del audio para RSS.
  - `url`: URL directa al archivo de audio.
  - `type`: MIME type. Para mp3 usar `audio/mpeg`.
  - `length`: tamaño del archivo en bytes.
- `tags`: etiquetas del episodio. Pueden copiarse desde `subject` en Archive.org.

### Importante sobre `audio` y `enclosures`

No usar este formato en `audio`:

```yaml
audio:
  - url: "https://...mp3"
    type: "audio/mpeg"
    length: 123
```

El tema Blowfish espera que `audio` sea una lista de strings y puede fallar al generar OpenGraph.

Usar en cambio:

```yaml
audio:
  - "https://...mp3"
enclosures:
  - url: "https://...mp3"
    type: "audio/mpeg"
    length: 123
```

### Cómo obtener datos desde Archive.org

Para un item de Archive.org como:

```txt
https://archive.org/details/acha-y-machete-104-17-7-26.mp-3_202607
```

El ID es:

```txt
acha-y-machete-104-17-7-26.mp-3_202607
```

La metadata está en:

```txt
https://archive.org/metadata/acha-y-machete-104-17-7-26.mp-3_202607
```

Ahí se pueden ver:

- nombre exacto del `.mp3`;
- tamaño en bytes (`size`), para `enclosures.length`;
- duración (`length`), para calcular `duration`;
- imágenes disponibles;
- etiquetas/temas (`subject`), para completar `tags`.

También hay un script auxiliar que trae esos datos y los imprime como YAML listo para copiar al front matter:

```bash
python3 scripts/archive_metadata.py ID_DE_ARCHIVE
```

Ejemplo:

```bash
python3 scripts/archive_metadata.py el-horcon-de-mis-mayores-junio-28-2026-para-enviar
```

También se le puede pasar el archivo del episodio si ya tiene `archive.id`:

```bash
python3 scripts/archive_metadata.py content/programas/el_horcon_de_mis_mayores/2026-16-el-horcon-de-mis-mayores/index.md
```

### Reproductor de Archive.org

Para incrustar el reproductor de Archive.org dentro del episodio:

```md
{{< archive-player id="ID_DE_ARCHIVE" >}}
```

Ejemplo:

```md
{{< archive-player id="acha-y-machete-104-17-7-26.mp-3_202607" >}}
```
