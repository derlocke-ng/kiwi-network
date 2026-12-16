# kiwi-server

O kiwi-server monta uma Kiwi Network e cuida dela. Instala as máquinas, dá a cada uma as suas
aplicações e trata das atualizações, das cópias de segurança e da cifra dos discos.

**É a primeira vez? Começa por [Your first network](https://kiwi-network.eu/docs/server/kiwi-server/first-network/).** O guia (em inglês) vai do que comprar até à primeira cópia de segurança, com uma
pen USB e um telemóvel ou um navegador. Não precisas de um computador com Linux nem de um terminal.

- Repositório: [derlocke-ng/kiwi-server](https://github.com/derlocke-ng/kiwi-server), GPL-3.0-or-later
- Última versão: <span data-release="kiwi-server">[GitHub](https://github.com/derlocke-ng/kiwi-server/releases/latest)</span>

## Quatro formas de o usar { #ways }

| | |
|---|---|
| **Control page** | no navegador. Corre na tua própria máquina, em casa, e abre-se pela tua VPN |
| **Kiwi** | a [aplicação para Android](https://github.com/derlocke-ng/kiwi-app): a VPN, as tuas aplicações e o cuidado da rede |
| **Kiwi Server** | a aplicação de secretária para Linux |
| `kiwi-server` | o mesmo num terminal |

Todas trabalham na mesma rede. Quando tens um control node, é ele que guarda as definições e as chaves da rede, e cada alteração passa
por ele.

## Do que precisas { #need }

Um pequeno servidor alugado com um endereço IPv4 público, um PC em casa que possa ficar ligado, uma pen USB e um lugar para uma cópia das
tuas cópias de segurança. Não precisas de um domínio. O guia indica os tamanhos.

## O que faz { #does }

- **Instala** Fedora CoreOS, uCore, Debian e Armbian sem perguntas: a partir de uma pen USB, pela rede ou no fornecedor netcup.
- **Configura** as aplicações que escolhes: Nextcloud, Immich, Paperless, Vaultwarden, Forgejo, um servidor XMPP e outras, 37 módulos ao todo.
- **Atualiza** as máquinas e só as reinicia nas horas que permites.
- **Faz cópias de segurança** todas as noites, cifradas e com uma cópia noutro lugar, e verifica uma vez por semana se uma cópia pode ser restaurada.
- **Recupera** uma máquina perdida com os seus dados, incluindo a que faz funcionar a tua rede.
- **Liga** a tua rede a outra Kiwi Network, um serviço de cada vez.

## O que deves ter presente { #mind }

- **Os suportes de instalação apagam um disco.** Uma máquina que arranca a partir deles é instalada de novo sem perguntar. Põe uma etiqueta nas tuas pens.
- **Guarda a recovery key em papel.** Sem ela, nenhuma cópia de segurança da rede se abre, e ninguém te pode dar outra.
- É um projeto jovem, de um só programador, sem auditoria independente. Funciona só com IPv4 e está em inglês.

## Continua a ler { #more }

A referência vem da última versão e está em inglês:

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
