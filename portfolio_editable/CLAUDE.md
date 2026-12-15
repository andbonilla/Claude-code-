# Portfolio 2026 — Andrea Bonilla

Contexto para Claude. Léelo completo antes de tocar nada.

## Quién es y cómo trabajar con ella
- Andrea Bonilla es diseñadora gráfica y motion designer de San Salvador, El Salvador.
- Escribe en español. **Respóndele en español**, breve y visual. Ella es diseñadora, no programadora: muéstrale resultados con imágenes, no con código.
- Después de cada cambio:
  1. Regenera.
  2. Mira tú mismo las páginas afectadas en `build/shots/`.
  3. Enséñaselas antes de darlo por terminado.
- **Privacidad:** su correo, su teléfono (+503 7911-9681) y su Instagram (@andbonilla__) aparecen en las páginas 1, 2 y 59, en el CV y en la carta de presentación, y su foto en la página 2 y en el CV. No envíes sus datos ni su foto a servicios externos sin su permiso.
- **Git:** no hagas commit ni push sin que ella lo apruebe explícitamente.

## Qué es este proyecto
- Es un portfolio PDF de **59 páginas** en 16:9 (1920×1080).
- Se escribe como HTML generado con Python y se exporta con Playwright (Chromium).
- Hay 4 versiones del portfolio, un CV y una carta de presentación en dos idiomas.

| Archivo | Qué es |
|---|---|
| `scripts/build.py` | **La fuente de verdad.** Todo el contenido y la maquetación. Uso: `build.py <out> [en\|es] [ecom\|adv]`, o con las variables `PF_LANG` y `PF_ORDER`. |
| `scripts/style.css` | El sistema visual. |
| `scripts/render.js` | `node scripts/render.js build shots\|pdf\|both` genera PNG por página y/o el PDF. |
| `scripts/make_all.py` | Genera las 4 versiones en `build/pdf/`. |
| `scripts/i18n/es.json` | Diccionario EN→ES. Se aplica a cada nodo de texto del HTML ya generado. |
| `cv/cv.py`, `cv/render_cv.js` | CV en tamaño carta, una página, EN y ES. Usa solo datos que ya están en el portfolio. |
| `cv/cover.py`, `cv/render_cover.js` | Carta de presentación, una página, EN y ES, basada en la referencia que ella envió. `cover.py <out> "Empresa"` pone el nombre de la empresa en el saludo. Solo datos del CV y el portfolio: no inventes logros. |

### Cómo está escrito build.py
- `page(bg, body, section, dark, header)` añade una página.
- `mark('nombre')` abre un grupo de páginas.
- Al final, `ORDER` reordena los grupos según la variante:
  - `SEC_ORDER` decide qué sección va primero.
  - `secnum()` numera los divisores.
  - El índice y la línea de la portada siguen el mismo orden.
- **Versión en español:**
  - Primero se aplican los reemplazos de frase completa (`RAW`), para casos donde el orden de las palabras cambia.
  - Después cada texto pasa por `es.json`.
  - Si agregas texto nuevo en inglés, agrega también su traducción en `es.json`. Si no, queda en inglés.
  - Revisa que el español no choque con el diseño: suele ser más largo.

## Motion: el PDF es solo estático (decisión de ella)
- Los PDF no reproducen video, así que el portfolio muestra cuadros fijos.
- Cada pieza animada lleva la etiqueta `mtag('M03')`, que muestra "Motion file M03".
- La página 58 ("Motion files") lista las 22 piezas, M01–M22.
- Los MP4 se envían aparte en `Andrea_Bonilla_Motion_2026.zip`. Cada archivo empieza con su código.
- El script `extras/procesado_imagenes/make_motion_folder.sh` arma esa carpeta. Necesita los originales de ella, que no vienen aquí.
- **No vuelvas a poner botones de play ni links a la página de motion.** Esa página es un artifact privado.

## Estructura (orden E-commerce primero)
| Págs. | Sección |
|---|---|
| 1–7 | Portada, Hola, Qué hago, Números, Experiencia, Herramientas, Índice |
| 8–20 | E-commerce & Retail: Siman (Semana del Internet, showcase, Black Friday, Mix & Match, Bombazos, Regreso a Clases + display, mails, Kiss Day, HONOR, impacto) |
| 21–38 | Advertising: L'Occitane, Krispy Kreme, Sesderma, Cuba Libre |
| 39–46 | 3D & Motion: L'Occitane motion + Suiza, Sesderma motion, Mario Badescu (render + proceso), Labial |
| 47–57 | Branding: Kixon, Super Teicita, Nailsy Room, LeBetique |
| 58–59 | Motion files, Gracias / contacto (correo, teléfono, LinkedIn, Instagram, Behance, ubicación y su empresa RAKS Office con raksoffice.com, siguiendo la referencia que ella envió) |

En la versión "Publicidad primero", Advertising va antes que E-commerce. Todo lo demás es igual.

## Reglas de diseño que ella ya decidió
1. **Base visual:** vidrio índigo y morado, Poppins, elipses de acento y header fijo.
2. **Nada de "plantilla típica de Claude":** sin tarjetas genéricas ni grids de iconos.
3. **Casos de estudio estilo Sodapik:** títulos grandes, captions numerados con el color de acento y arte grande.
4. **Sus artes originales NO se modifican.** Solo cambia la presentación (recortes, mockups). Si falta un formato, se genera a partir de su arte.
5. **Orden por peso de marca:** primero Siman, luego las marcas globales, después los estudios personales y al final las identidades locales.

## Pendientes
- **Proyectos por agregar:** Calzado Cyber Monday y Tarjetas Credisiman. Ella aún no envía los archivos.
- **CV, proyectos sin cargo asignado:** L'Occitane, Sesderma, Krispy Kreme, Cuba Libre, branding y 3D están en "Selected projects" porque no se sabe a qué trabajo corresponde cada uno. Pregúntale si los pasa bajo un cargo.
- **Web:** es el siguiente paso, todavía sin plataforma ni dominio. Cuando exista, agrégala al cierre (p59), al CV y a la línea "Portfolio:" de la carta (hoy apunta a Behance).
- **Errores en sus artes** (avisados, sin corregir porque son sus artes):
  - "Perzonaliza" en el mail de adidas.
  - "año.La" en Kixon.
  - "Q 1299.00" sin coma.
  - El reel "lavadora" muestra una secadora.
  - Las piezas de Teicita tienen marca de agua de IA.
