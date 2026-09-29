## Context

Cada fuente es un `menu_list_t` en una lista doblemente enlazada (`menusys.c`). OPL añade a esa lista las fuentes con `*_mode` distinto de 0 (`initSupport`, `opl.c`), y `menuItem.visible` dice si hay que saltarla. Los elementos de tema reciben el nodo activo (`selected_item`), así que basta recorrer `prev` hasta la cabeza y luego `next`. `drawMenuText` ya hace algo parecido para decidir si pinta las flechas.

## Goals / Non-Goals

**Goals:** ver todas las fuentes y cuál está activa; que HDD, red y Apps aparezcan sin tener que buscarlas en Ajustes.

**Non-Goals:** compatibilidad con el OPL oficial (decidido: solo fork), elegir la pestaña con otro botón (arriba/abajo ya lo hace), animar el cambio de pestaña.

## Decisions

- **Elemento nuevo en `themes.c` y no una imagen fija**: una PNG no puede saber cuál es la activa ni cuáles hay. `SourceTabs` va en el mismo sitio que `MenuText`, con las mismas claves de posición (`_x`, `_y`, `_width`, `_height`, `_aligned`, `_font`) y ninguna nueva: el hueco entre pestañas es fijo.
- **Icono**: `thmGetTexture(menu->item->icon_id)`, el mismo que usa `MenuIcon`. Así los temas pueden reemplazarlo con su propio `usb_bd.png`, `eth.png`, etc.
- **Resalte**: `rmDrawRect` plano (no hay rectángulo redondeado en `renderman`) con `hover_color`, el color que ya usa el tema para la fila activa en Ajustes. No hace falta una clave nueva.
- **Atenuada = `!support->enabled`**: es exactamente el estado de "manual y sin arrancar".
- **Manual por defecto** en HDD, red y Apps: manual no carga módulos ni inicia la red hasta que se entra, así que no penaliza el arranque. BDM se queda como está: ya se activa solo al arrancar desde USB.
- **Maquetación PS5**: pestañas centradas en y=22 y logo centrado en y=136. Sin `ItemTitle`: el logo `_LGO` ya es el nombre. El cristal, el fondo y el carrusel no se tocan.

- **Detalle = solo `infoN`**: `itemExecSquare` (`opl.c:313`) ya cambia a `GUI_SCREEN_INFO` y `opl.c:235` añade "□ Info" si hay elementos `infoN`. Maquetación (640×480):

  | Elem | Tipo | Qué |
  |---|---|---|
  | info0 | Background `_pattern=BG` | arte nítido, sin cristal |
  | info1 | StaticImage `veil_left.png` | velo oscuro a la izquierda, donde va el texto |
  | info2 | GameImage `_pattern=LGO` | logo, arriba a la izquierda |
  | info3–5 | AttributeText `Genre`, `Release`, `Developer` | línea de metadatos |
  | info6 | StaticImage `play.png` + StaticText | pastilla "✕ Jugar" (decorativa; ✕ ya ejecuta) |
  | info7 | AttributeImage `Rating` | estrellas `Rating_0..5` |
  | info8 | AttributeText `Players` | jugadores |
  | info9 | GameImage `_pattern=COV` | portada, arriba a la derecha |
  | info10 | FrostedPanel y=256..430 | panel de cristal inferior |
  | info11 | AttributeText `Description`, `_wrap=1` | descripción |
  | info12–13 | GameImage `SCR`, `SCR2` | capturas |
  | info14–17 | AttributeImage `#Format`, `#Media`, `Vmode`, `Aspect` | etiquetas |
  | info18 | InfoHintText | ✕ Ejecutar · ○ Volver · △ Opciones |

- **Etiquetas monocromas**: las imágenes internas `ISO/ZSO/HDL/UL/ELF`, `CD/DVD`, `Vmode_*`, `Aspect_*` y `Rating_*` tienen el estilo del tema por defecto; se sustituyen desde la carpeta del tema con PNGs generados por `make_icons.py`.

- **Etiquetas del detalle con la ruta de tema propio**: con un tema que no es el interno, `drawAttributeImage` no busca el nombre interno (`Rating_4`) sino `<tema>/<valor>_<atributo>.png` (`bdmGetImage`): `rating/4_Rating.png`, `ISO_#Format.png`. Descubierto en PCSX2: con los nombres internos no salía ninguna.
- **Fondo = degradado del color de la portada (prueba, a petición)**: `CoverWallpaper` gana `_gradient=1`. Saca el color dominante de la portada (media ponderada por croma sobre el mosaico CT16 de 128×192, una vez por textura) y pinta un quad Gouraud con un color por esquina (`rmDrawRectGradient4`), como el degradado del prototipo. El fundido entre juegos interpola colores. `_pattern=BG` sin `_gradient` vuelve al arte.

## Risks / Trade-offs

- [8 fuentes (5 BDM + 3) no caben a 640 px con nombre] → si el ancho total supera `_width`, se dibuja solo el icono en las no activas.
- [Cambiar los valores por defecto afecta a quien no tiene `conf_opl.cfg`] → solo añade pestañas atenuadas; no arranca nada.
- [Nombre largo en BDM ("Juegos USB")] → el texto sale de `menuItemGetText`, ya traducido; no se inventan cadenas.
- [Juego sin `_LGO`: sin título no se ve su nombre] → la portada lo muestra; si molesta, `ItemTitle` vuelve como respaldo solo cuando falte el logo (cambio en `GameImage`).
- [`FrostedPanel` en `infoN` no probado; hasta ahora solo en `mainN`] → verificar VRAM con `make DEBUG=1`; si no cabe, tinte plano (el propio panel degrada solo).
- [AttributeText sin valor: ¿deja la etiqueta suelta?] → no usar `_title` en esos campos; el valor va sin prefijo.
- [HDD en manual deja en gris "HDD por BDM" en Ajustes (`gui.c:457`, comparten el ATA)] → solo en instalaciones nuevas; quien use disco exFAT pone HDD en desactivado una vez.
- [iLink y MX4SIO siguen desactivados por defecto (`gEnableILK`, `gEnableMX4SIO`)] → no se tocan: MX4SIO ocupa el puerto de la tarjeta de memoria 2. Se activan en Ajustes → Dispositivos y entonces salen como pestaña.
