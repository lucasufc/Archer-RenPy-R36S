# Ren'Py R36S v1.0-rc1
Pacote experimental offline para ArchR ARM64 com libmali, Ren'Py 7.8.7 e 8.6.2.
Extraia em um sistema de arquivos Linux gravavel (nao execute diretamente de exFAT).
Via SSH como root, entre na pasta extraida e execute `sh install.sh`. Reinicie.
Jogos: /storage/roms/renpy/Games/Nome.renpy/game/ (pasta game do jogo).
Saves: /storage/roms/renpy/Saves. Nao inclui jogos nem saves.
Y abre Tools. Selecao automatica usa indicios de Python 2; override R36S_RUNTIME=7 ou 8.
Desinstalacao: `sh uninstall.sh --confirm` na pasta extraida, ou `python3 /storage/renpy/installer-state/installer.py uninstall --confirm`.
Desinstalacao restaura os arquivos anteriores, inclusive catalogo e artes; edicoes posteriores nesses arquivos serao perdidas. Jogos, saves e configuracoes pessoais nao sao removidos.
O instalador requer catalogo em /storage/.config/archr/systems.cfg ou /usr/share/archr/systems.cfg e /usr/bin gravavel. Se nao houver, interrompe ou tenta rollback. Nao remonta o sistema nem modifica drivers.
Nao testado em ArchR limpo. Compatibilidade universal nao garantida. Licencas originais em runtime/*/LICENSE.txt; consulte os repositorios de codigo fonte indicados nesses arquivos. Antes de publicacao, confirme codigo fonte correspondente das bibliotecas LGPL e permissao de redistribuicao dos efeitos graficos derivados do Midnight Station. Pacote para validacao privada, nao release publica definitiva.
