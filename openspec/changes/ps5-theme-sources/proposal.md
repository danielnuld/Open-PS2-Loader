## Why

En el tema PS5 no se ve de qué fuente vienen los juegos ni qué otras hay: se cambia de fuente a ciegas con arriba/abajo. Además, por defecto OPL solo activa la fuente desde la que arrancó, así que HDD, red o Apps ni siquiera existen hasta que el usuario las busca en Ajustes. El tema es solo para el fork: se conservan el cristal (`FrostedPanel`) y el carrusel a pantalla completa (`CardShelf`).

## What Changes

- Nuevo elemento de tema `SourceTabs`: una fila de pestañas con TODAS las fuentes presentes en el menú (cada dispositivo BDM, es decir USB, iLink, MX4SIO, HDD por BDM o UDPBD, más HDD, red SMB y Apps). Cada pestaña lleva icono y nombre, y la activa va resaltada.
- Las fuentes que están en modo manual y todavía no se han arrancado aparecen atenuadas; al entrar se arrancan como siempre.
- Valor por defecto de `hdd_mode`, `eth_mode` y `app_mode`: pasa de desactivado a **manual**, para que sus pestañas aparezcan sin tocar Ajustes y sin el coste de arrancarlas. Un `conf_opl.cfg` existente sigue mandando.
- `themes/PS5/conf_theme.cfg`: se añade `SourceTabs` arriba y se quita `ItemTitle`: el nombre salía dos veces, en texto y en el logo. El cristal y el carrusel no cambian.
- Pantalla de detalle del juego (□ la abre, ○ vuelve): arte `_BG` nítido, logo, género, año y desarrollador, valoración, jugadores, portada, capturas `_SCR`/`_SCR2`, descripción sobre un panel de cristal, y formato, soporte y modo de vídeo. Solo es configuración del tema: OPL ya cambia a esa pantalla cuando el tema define elementos `infoN`.
- Iconos de dispositivo monocromos generados con `make_icons.py`, como los de botones.

## Capabilities

### New Capabilities
- `source-tabs`: pestañas de fuentes de juegos en la pantalla principal.
- `game-info`: pantalla de detalle del juego del tema PS5.

### Modified Capabilities
<!-- ninguna: openspec/specs/ está vacío -->

## Impact

- `src/themes.c` (+ el tipo en su enum): un elemento nuevo, de unas 50 líneas.
- `src/opl.c`: 3 valores por defecto.
- `themes/PS5/`: config, iconos y `make_icons.py`.
- Los temas que no usan `SourceTabs` no cambian.
