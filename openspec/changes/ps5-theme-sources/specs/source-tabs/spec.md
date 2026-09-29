## ADDED Requirements

### Requirement: Pestañas con todas las fuentes
El elemento `SourceTabs` SHALL dibujar una pestaña por cada fuente visible del menú principal, en el mismo orden en que las recorre arriba/abajo (con `CardShelf`, izquierda/derecha mueven el carrusel), con su icono y su nombre.

#### Scenario: Varias fuentes activas
- **WHEN** hay un USB y un MX4SIO conectados y HDD, red y Apps están en modo manual o automático
- **THEN** se ven 5 pestañas: USB, MX4SIO, HDD, red y Apps

#### Scenario: Fuente desactivada
- **WHEN** una fuente tiene su `*_mode` a 0
- **THEN** no aparece pestaña para ella

### Requirement: Pestaña activa resaltada
La pestaña de la fuente seleccionada SHALL dibujarse sobre una pastilla con `sel_text_color`, y las demás con `text_color`.

#### Scenario: Cambio de fuente
- **WHEN** el usuario pulsa abajo
- **THEN** el resalte pasa a la pestaña siguiente y el carrusel muestra los juegos de esa fuente

### Requirement: Fuentes manuales sin arrancar
Una fuente en modo manual que todavía no se ha arrancado SHALL mostrarse atenuada.

#### Scenario: Red en manual
- **WHEN** `eth_mode` es manual y la red no se ha iniciado
- **THEN** la pestaña de red se ve atenuada, y al seleccionarla y pulsar ✕ se inicia como en OPL

### Requirement: Fuentes visibles por defecto
Sin un `conf_opl.cfg` que diga lo contrario, HDD, red y Apps SHALL arrancar en modo manual.

#### Scenario: Primera ejecución
- **WHEN** OPL arranca sin `conf_opl.cfg`
- **THEN** las pestañas de HDD, red y Apps aparecen atenuadas junto a la del dispositivo de arranque

### Requirement: Compatibilidad con otros temas
Los temas que no declaran `SourceTabs` SHALL comportarse igual que antes.

#### Scenario: Tema por defecto
- **WHEN** se usa el tema interno
- **THEN** la pantalla principal no cambia
