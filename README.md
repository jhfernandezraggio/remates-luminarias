# Luminarias · remates de iluminación en Uruguay

Seguimiento semanal de tres casas de remates uruguayas buscando **iluminación antigua**
(lámparas, arañas, faroles, apliques, candelabros, veladores, quinqués, plafones, fanales)
y muy especialmente **tulipas y opalinas**.

## 🔗 Para mirar desde el celular

- **Galería de fotos** → https://jhfernandezraggio.github.io/remates-luminarias/galeria-iluminacion.html
- **Tablero por remate** → https://jhfernandezraggio.github.io/remates-luminarias/

La galería tiene buscador, filtro por sitio y un botón para ver **solo tulipas/opalinas**.
El tablero ordena los remates por fecha, destaca arriba lo que dice tulipa u opalina y
permite marcar "ya lo revisé". Las dos páginas están enlazadas entre sí.

Último escaneo: **27 de agosto de 2026** — 39 remates, 290 lotes de iluminación,
37 con tulipa u opalina.

---

## De dónde salen los datos

| Sitio | Cómo se lee |
|---|---|
| [Remotes](https://www.remotes.com.uy/) | array `items` embebido en cada página de remate |
| [Castells](https://subastascastells.com/frontend.home.aspx) | texto renderizado de cada subasta (los lotes llegan por AJAX) |
| [Bavastro](https://www.bavastronline.com.uy/home) | API pública `api-parseo.bavastronline.com` |

## Archivos

| Archivo | Qué es |
|---|---|
| `galeria-iluminacion.html` | Galería de fotos. Generado. También se puede bajar y abrir con doble clic. |
| `index.html` | Tablero de seguimiento. Generado. Es la portada del sitio. |
| `data.json` | Los datos. Única fuente de verdad. |
| `build.py` | Genera los dos HTML a partir de `data.json` y las plantillas. |
| `template.html` | Plantilla del tablero. |
| `galeria.template.html` | Plantilla de la galería. |

```bash
python3 build.py
```

No necesita dependencias, solo Python 3.

## Formato de `data.json`

Una lista de remates. Cada remate:

```jsonc
{
  "site":  "Castells",            // ausente = Remotes
  "id":    "2848",                // id del remate en su sitio
  "auct":  "Castells · ANTIGÜEDADES",
  "dept":  "Montevideo",
  "dISO":  "2026-08-31",          // para ordenar
  "when":  "31 ago 2026, 20:00",
  "where": "Galicia 1069, Montevideo (online)",
  "lots":  [
    ["34", "Aplique de bronce con TULIPA", 1, "C:public/3447c8e1-....jpg"]
  ]
}
```

Cada lote es `[numero, titulo, tt, foto]`:

- `tt` = `1` si el lote menciona **tulipa** u **opalina**, si no `0`.
- `foto` lleva el dominio comprimido en un prefijo, que `build.py` expande:
  - `R:` → `https://static3.remotes.com.uy/img/thumb/400/`
  - `C:` → `https://cdn.imagenescastells.com/`
  - `B:` → `https://api-parseo.bavastronline.com/`

Las fotos se sirven desde los sitios de las casas de remate, no se copian acá.

## Criterio de filtrado

Se incluye un lote si el título o la descripción matchean iluminación
(`lámpara|araña|farol|aplique|candelabro|candil|quinqué|velador|luminaria|plafón|globo esmerilado|fanal|colgante de techo`)
o tulipa/opalina.

Las piezas de **opalina cuentan aunque sean floreros, botellones o jarras**. En cambio se
excluyen floreros, vasos, copas y jarrones de vidrio común.

Después hay una pasada de criterio editorial que descarta falsos positivos:
faroles de auto y moto, lámparas LED y solares modernas, lámparas de sal,
ventiladores de techo con "tulipas sanas", vidrios de obra, y libros o láminas
que mencionan "arañas" o "Quinquela".

## Cómo se actualiza

Corre una tarea programada los lunes a las 10:00 que vuelve a escanear los tres
sitios, reescribe `data.json` y regenera los dos HTML. Los remates ya vencidos
se caen solos porque solo se toman los que tienen fecha de hoy en adelante.

Es **solo lectura**: nunca oferta ni hace nada irreversible en los sitios.
