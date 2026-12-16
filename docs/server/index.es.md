# kiwi-server

kiwi-server monta una Kiwi Network y se ocupa de ella. Instala las máquinas, da a cada una sus
aplicaciones y se encarga de las actualizaciones, las copias de seguridad y el cifrado de los discos.

**¿Es tu primera vez? Empieza por [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** La guía (en inglés) va desde qué comprar hasta la primera copia de seguridad, con una
memoria USB y un teléfono o un navegador. No necesitas un ordenador con Linux ni un terminal.

- Repositorio: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Última versión: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Cuatro formas de usarlo { #ways }

| | |
|---|---|
| **Control page** | en el navegador. Funciona en tu propia máquina, en casa, y se abre por tu VPN |
| **Kiwi** | la [aplicación para Android](https://github.com/derlocke-ng/kiwi-app): la VPN, tus aplicaciones y el cuidado de la red |
| **Kiwi Server** | la aplicación de escritorio para Linux |
| `kiwi-server` | lo mismo en un terminal |

Todas trabajan sobre la misma red. En cuanto tienes un control node, este guarda los ajustes y las claves de la red, y cada cambio
pasa por él.

## Qué necesitas { #need }

Un servidor alquilado pequeño con una dirección IPv4 pública, un PC en casa que pueda quedarse encendido, una memoria USB y un lugar
para una copia de tus copias de seguridad. No necesitas un dominio. La guía indica los tamaños.

## Qué hace { #does }

- **Instala** Fedora CoreOS, uCore, Debian y Armbian sin preguntas: desde una memoria USB, por la red o en el proveedor netcup.
- **Prepara** las aplicaciones que eliges: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, un servidor XMPP y otras, 37 módulos en total.
- **Actualiza** las máquinas y solo las reinicia en las horas que permites.
- **Hace copias de seguridad** cada noche, cifradas y con una copia en otro lugar, y comprueba una vez por semana que una copia se puede restaurar.
- **Recupera** una máquina perdida con sus datos, también la que hace funcionar tu red.
- **Conecta** tu red con otra Kiwi Network, servicio por servicio.

## Cosas que conviene tener presentes { #mind }

- **Los medios de instalación borran un disco.** Una máquina que arranca desde ellos se instala de nuevo sin preguntar. Etiqueta tus memorias USB.
- **Guarda la recovery key en papel.** Sin ella no se abre ninguna copia de seguridad de la red, y nadie puede darte otra.
- Es un proyecto joven, de un solo desarrollador, sin auditoría independiente. Funciona solo con IPv4 y está en inglés.

## Sigue leyendo { #more }

La referencia procede de la última versión y está en inglés:

[Getting started](https://kiwi-network.eu/docs/server/kiwi-server/getting-started/) ·
[Machines](https://kiwi-network.eu/docs/server/kiwi-server/machines/) ·
[Roles and modules](https://kiwi-network.eu/docs/server/kiwi-server/roles/) ·
[Network](https://kiwi-network.eu/docs/server/kiwi-server/network/) ·
[Backups](https://kiwi-network.eu/docs/server/kiwi-server/backups/) ·
[Recovery](https://kiwi-network.eu/docs/server/kiwi-server/recovery/) ·
[Security](https://kiwi-network.eu/docs/server/kiwi-server/security/) ·
[Control node](https://kiwi-network.eu/docs/server/kiwi-server/control/) ·
[Kiwi Server](https://kiwi-network.eu/docs/server/kiwi-server/gui/) ·
[The fleet file](https://kiwi-network.eu/docs/server/kiwi-server/fleet/)
