## 1. Prototipo

- [x] 1.1 Actualizar el prototipo visual: cristal + carrusel a pantalla completa + `SourceTabs`; validar con el usuario

## 2. Código

- [x] 2.1 `themes.c`: tipo `SourceTabs` (enum, `elementsType`, init con las claves de posición de siempre, draw que recorre la lista de menús)
- [x] 2.2 Atenuar las fuentes con `!support->enabled`; solo icono en las no activas si no cabe
- [x] 2.3 `opl.c`: `hdd_mode`, `eth_mode` y `app_mode` a `START_MODE_MANUAL` por defecto

## 3. Tema

- [x] 3.1 `make_icons.py`: iconos monocromos `usb_bd`, `ilk_bd`, `m4s_bd`, `hdd_bd`, `hdd`, `eth`, `app`
- [x] 3.2 `conf_theme.cfg`: añadir `SourceTabs`, quitar `ItemTitle` (el logo ya dice el nombre) y recolocar el logo

## 4. Detalle del juego

- [x] 4.1 `make_icons.py`: `veil_left.png`, `play.png` y etiquetas monocromas con la ruta de tema propio (`ISO_#Format`, `DVD_#Media`, `vmode/ntsc_Vmode`, `aspect/s_Aspect`, `rating/N_Rating`, `device/N_Device`)
- [x] 4.2 `conf_theme.cfg`: elementos `info0..info18` según la tabla de design.md; quitar el comentario que explica por qué no había pantalla de info

## 5. Verificación

- [x] 5.1 PCSX2: sin `conf_opl.cfg` aparecen HDD, red y Apps atenuadas; al cambiar con arriba/abajo se mueve el resalte
- [x] 5.2 Tema por defecto sin cambios; Ajustes abre sin cuelgues
- [x] 5.3 □ abre el detalle y ○ vuelve; probar un juego con `.cfg` completo y otro sin `.cfg` ni arte
- [x] 5.4 Capturas nuevas (principal y detalle)

## 6. Prueba: fondo con el color de la portada

- [x] 6.1 `rmDrawRectGradient4` (un color por esquina) y `CoverWallpaper _gradient=1` con el color dominante de la portada
- [x] 6.2 Decidido: degradado por defecto (sin cristal a pantalla completa, menos velo); la versión Arte queda documentada en `conf_theme.cfg` y capturada
