## ADDED Requirements

### Requirement: Pantalla de detalle del juego
El tema PS5 SHALL definir elementos `infoN`, de modo que □ abra el detalle del juego enfocado y ○ vuelva al carrusel.

#### Scenario: Abrir el detalle
- **WHEN** hay un juego enfocado y el usuario pulsa □
- **THEN** se muestra el detalle de ese juego, y la botonera principal incluye "□ Info"

#### Scenario: Volver
- **WHEN** el usuario pulsa ○ en el detalle
- **THEN** vuelve al carrusel con el mismo juego enfocado

### Requirement: Contenido del detalle
El detalle SHALL mostrar: arte `_BG` nítido, logo `_LGO`, género, año y desarrollador, valoración, jugadores, portada `_COV`, capturas `_SCR` y `_SCR2`, descripción ajustada a varias líneas sobre un panel de cristal, y formato, soporte, modo de vídeo y aspecto.

#### Scenario: Juego con .cfg completo
- **WHEN** el juego tiene `.cfg` con Genre, Release, Developer, Players, Rating y Description
- **THEN** se ven todos esos campos

#### Scenario: Juego sin .cfg ni arte
- **WHEN** el juego no tiene `.cfg` ni imágenes
- **THEN** los campos vacíos no dejan etiquetas huérfanas, se ven formato y soporte, y la pantalla se dibuja sin cuelgues
