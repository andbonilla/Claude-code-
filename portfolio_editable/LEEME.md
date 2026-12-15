# Portfolio 2026 — editable

Esta carpeta es el portfolio editable. Los archivos listos para enviar están en `../Para_enviar/`.

## Solo verlo
Abre `build/index.html` con Chrome. Ahí se ven las 59 páginas, una debajo de otra. Necesita internet para cargar la tipografía Poppins.

## Seguir trabajando con Claude en otra computadora
1. Abre esta carpeta en **Claude Code**. Puede ser la app de escritorio, en la pestaña "Code", o la terminal: https://claude.com/claude-code
2. Escríbele: **"Lee CLAUDE.md y sigamos con el portfolio"**.

La primera vez necesitas instalar algunas herramientas. Claude puede hacerlo por ti:
- **Python 3**: https://www.python.org/downloads/ (en Windows, marca "Add Python to PATH").
- **Node.js** LTS: https://nodejs.org
- Después ejecuta:
  ```
  npm install
  npx playwright install chromium
  ```

## Regenerar a mano
| Qué | Comando | Dónde queda |
|---|---|---|
| Las 4 versiones del portfolio (EN/ES × E-commerce primero / Publicidad primero) | `python3 scripts/make_all.py` | `build/pdf/` |
| Una sola versión | `python3 scripts/build.py build es adv` y después `npm run pdf` | `build/Andrea_Bonilla_Portfolio_2026.pdf` |
| El CV en inglés y en español | `npm run cv` | `cv/out/` |
| La carta de presentación en inglés y en español | `npm run cover` (o `python3 cv/cover.py cv/out "Empresa"` para ponerle el nombre de una empresa, y después `node cv/render_cover.js cv/out`) | `cv/out/` |

Para una sola versión, el primer valor es el idioma (`en` o `es`) y el segundo el orden (`ecom` o `adv`). En Windows escribe `python` en lugar de `python3`.

## Qué hay en cada carpeta
| Carpeta | Contenido |
|---|---|
| `scripts/` | Código del portfolio: `build.py` (textos y maquetación), `style.css` (estilo), `render.js` (exporta PNG y PDF) y `make_all.py` (genera las 4 versiones). |
| `scripts/i18n/es.json` | Traducción al español: cada texto en inglés con su versión en español. |
| `cv/` | El CV y la carta de presentación: `cv.py` y `cover.py` tienen los textos en los dos idiomas; `render_cv.js` y `render_cover.js` los exportan a PDF. |
| `build/assets/` | Las imágenes que usa cada página. |
| `extras/` | Material de referencia: scripts con los que se prepararon imágenes y videos, y fuentes. |
