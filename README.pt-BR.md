<p align="center">
  <a href="README.md">🇺🇸 English</a> |
  <strong>🇧🇷 Português</strong>
</p>

# Archer Ren'Py R36S

**Runtime nativo do Ren'Py para o R36S com ArcherOS (anteriormente Arch R).**

![Versão](https://img.shields.io/badge/versão-1.0--rc1-orange)
![Plataforma](https://img.shields.io/badge/plataforma-R36S-blue)
![Arquitetura](https://img.shields.io/badge/arquitetura-ARM64-blue)
![RenPy](https://img.shields.io/badge/Ren%27Py-7.8.7%20%7C%208.6.2-ff7f7f)
![Status](https://img.shields.io/badge/status-experimental-orange)

## Sobre o projeto

O Archer Ren'Py R36S é um projeto comunitário independente desenvolvido para trazer visual novels criadas com Ren'Py ao console portátil R36S, através da execução nativa ARM64.

Diferentemente da emulação tradicional de hardware, este projeto executa o motor Ren'Py diretamente no Linux, aproveitando os recursos do R36S e a aceleração gráfica da GPU Mali.

O objetivo é oferecer uma maneira simples, leve e acessível de jogar visual novels compatíveis, sem a necessidade de desenvolver ports individuais para cada jogo.

Este projeto foi desenvolvido para a comunidade e é distribuído gratuitamente, sem fins lucrativos.

## Funcionalidades

- Execução nativa ARM64 / AArch64.
- Suporte ao Ren'Py 7.8.7 e 8.6.2.
- Aceleração gráfica por hardware utilizando o driver proprietário Mali.
- Suporte a Wayland, EGL e OpenGL ES.
- Suporte aos controles físicos do R36S.
- Mouse virtual utilizando o analógico.
- Teclado virtual.
- Gerenciador de arquivos integrado.
- Menu universal de ferramentas.
- Interface em português e inglês.
- Seleção automática da versão do Ren'Py.
- Centralização dos arquivos de salvamento.
- Configurações compartilhadas entre jogos.
- Otimizações de CPU e memória para o R36S.
- Integração com o launcher do ArcherOS.
- Integração visual com o tema Midnight Station.
- Instalação e desinstalação offline.
- Sem necessidade de Wine, Box64 ou emulação x86.
- Sem substituição dos drivers gráficos do sistema.

## Plataforma suportada

| Componente | Especificação |
|---|---|
| Console | R36S |
| Sistema operacional | ArcherOS / Arch R |
| Arquitetura | ARM64 / AArch64 |
| Processador | Rockchip RK3326 |
| GPU | Mali-G31 |
| Driver gráfico | libMali proprietário |
| Servidor gráfico | Wayland |
| Resolução da tela | 640 × 480 |
| Ren'Py 7 | 7.8.7 |
| Ren'Py 8 | 8.6.2 |

Outros dispositivos e sistemas operacionais ainda não foram validados.

## Instalação

### Requisitos

- R36S com uma versão compatível do ArcherOS.
- Acesso SSH com privilégios de root.
- Sistema de arquivos Linux com permissão de escrita.
- Espaço de armazenamento suficiente.

### Instruções

1. Baixe o pacote de instalação na seção Releases, quando uma versão pública estiver disponível.

2. Extraia o arquivo compactado em um sistema de arquivos Linux com permissão de escrita.

   Não execute o instalador diretamente de uma partição exFAT.

3. Conecte-se ao R36S via SSH como root.

4. Acesse o diretório onde o pacote foi extraído.

5. Execute:

```sh
sh install.sh
```

6. Reinicie o console.

Após uma instalação bem-sucedida, a categoria Ren'Py deverá aparecer no launcher do ArcherOS.

O processo de instalação funciona offline, não substitui os drivers gráficos e não remonta as partições do sistema.

## Adicionando jogos

Coloque seus jogos Ren'Py obtidos legalmente no seguinte diretório:

```text
/storage/roms/renpy/Games/
```

Cada pasta de jogo deve possuir a extensão `.renpy` e conter o diretório original `game` do jogo.

Exemplo:

```text
/storage/roms/renpy/
├── Games/
│   ├── MinhaVisualNovel.renpy/
│   │   └── game/
│   └── OutroJogo.renpy/
│       └── game/
└── Saves/
```

Após adicionar os arquivos, os jogos compatíveis poderão ser executados diretamente pela categoria Ren'Py no launcher do ArcherOS.

Nenhum jogo ou arquivo de salvamento pessoal está incluído neste projeto.

## Arquivos de salvamento

Os arquivos de salvamento são centralizados no diretório:

```text
/storage/roms/renpy/Saves/
```

Isso facilita o gerenciamento e a criação de backups dos saves, independentemente das versões instaladas do Ren'Py.

## Menu de ferramentas

Pressione o botão **Y** para abrir o menu universal de ferramentas (Tools).

Entre os recursos disponíveis estão:

- Teclado virtual.
- Mouse virtual.
- Gerenciador de arquivos.
- Configurações compartilhadas do runtime.

A interface está disponível em português e inglês.

## Seleção automática do motor

O launcher seleciona automaticamente uma das duas versões do Ren'Py incluídas no pacote.

| Motor | Versão | Finalidade |
|---|---|---|
| Ren'Py 7 | 7.8.7 | Jogos antigos baseados em Python 2 |
| Ren'Py 8 | 8.6.2 | Jogos modernos baseados em Python 3 |

A detecção automática utiliza indicadores associados à compatibilidade com Python 2.

Para solucionar problemas de compatibilidade, é possível forçar manualmente uma versão utilizando a variável de ambiente:

**Ren'Py 7:**

```sh
R36S_RUNTIME=7
```

**Ren'Py 8:**

```sh
R36S_RUNTIME=8
```

A variável deve ser disponibilizada ao processo de inicialização do jogo.

A seleção automática não garante compatibilidade com todos os títulos.

## Desinstalação

Na pasta extraída do pacote de instalação, execute:

```sh
sh uninstall.sh --confirm
```

Alternativamente, utilize o desinstalador disponível no próprio sistema:

```sh
python3 /storage/renpy/installer-state/installer.py uninstall --confirm
```

O desinstalador restaura os arquivos do sistema que foram previamente armazenados em backup, incluindo o catálogo do launcher e os recursos visuais do tema.

**Atenção:** alterações realizadas nesses arquivos após a instalação poderão ser perdidas durante a restauração.

Jogos, arquivos de salvamento e configurações pessoais são preservados.

## Integridade do sistema

O projeto foi desenvolvido com o objetivo de preservar a estabilidade e a integridade do ambiente original do ArcherOS.

O instalador requer um catálogo de sistemas compatível em um dos seguintes caminhos:

```text
/storage/.config/archr/systems.cfg
/usr/share/archr/systems.cfg
```

Também é necessário que o diretório `/usr/bin` possua permissão de escrita.

Caso os requisitos não sejam atendidos, o instalador interrompe a instalação ou tenta reverter as alterações realizadas.

O projeto não:

- Substitui os drivers gráficos do sistema.
- Modifica o kernel Linux.
- Utiliza emulação de hardware x86.
- Remonta as partições do sistema.
- Remove intencionalmente jogos ou arquivos de salvamento existentes.

## Limitações conhecidas

Esta é uma versão candidata experimental (Release Candidate).

- A compatibilidade universal com jogos Ren'Py não é garantida.
- Alguns jogos podem exigir versões diferentes do motor.
- Jogos que utilizam extensões nativas específicas de outras plataformas podem não funcionar.
- O desempenho depende da complexidade do jogo e do consumo de memória.
- A instalação em um sistema ArcherOS limpo ainda não foi completamente validada.
- A compatibilidade com futuras atualizações do ArcherOS não é garantida.

Recomenda-se realizar um backup dos arquivos importantes antes da instalação.

## Roadmap

- [x] Execução nativa ARM64.
- [x] Suporte ao Ren'Py 7 e 8.
- [x] Aceleração gráfica pela GPU Mali.
- [x] Suporte aos controles físicos.
- [x] Mouse e teclado virtuais.
- [x] Menu universal em português e inglês.
- [x] Integração com o launcher.
- [x] Integração com o tema Midnight Station.
- [x] Instalador e desinstalador offline.
- [ ] Validar a instalação em um ArcherOS limpo.
- [ ] Criar uma lista pública de compatibilidade.
- [ ] Aprimorar a detecção automática do motor.
- [ ] Continuar as otimizações de CPU e memória.
- [ ] Concluir a revisão das licenças de terceiros.
- [ ] Disponibilizar a primeira versão pública estável.

## Contribuições

Contribuições da comunidade são bem-vindas!

Você pode ajudar o projeto através de:

- Testes de compatibilidade com diferentes jogos.
- Relatos de bugs.
- Sugestões de melhorias.
- Otimizações de desempenho.
- Melhorias na documentação.
- Contribuições de código.

Ao relatar um problema de compatibilidade, informe, sempre que possível:

- Nome e versão do jogo.
- Versão do Ren'Py utilizada.
- Versão do ArcherOS.
- Descrição do problema.
- Logs relevantes, quando disponíveis.

## Licenças e créditos

Este projeto inclui o Ren'Py e componentes de software de terceiros, distribuídos sob suas respectivas licenças.

Os avisos de licença originais do Ren'Py estão disponíveis em:

```text
runtime/*/LICENSE.txt
```

Consulte esses arquivos para obter informações sobre as licenças aplicáveis e os respectivos repositórios de código-fonte.

Agradecimentos aos desenvolvedores e às comunidades dos seguintes projetos:

- [Ren'Py](https://www.renpy.org/) — Motor original de visual novels.
- [Código-fonte do Ren'Py](https://github.com/renpy/renpy) — Desenvolvimento original do motor.
- ArcherOS — Sistema operacional para consoles portáteis.
- Midnight Station — Referência para a integração visual.
- Comunidade do R36S — Testes, contribuições e compartilhamento de conhecimento.

Os recursos visuais personalizados deste projeto foram gerados utilizando ferramentas de inteligência artificial, especificamente para a categoria Ren'Py e sua integração visual com o tema Midnight Station.

A conformidade com as licenças de terceiros, incluindo a disponibilização do código-fonte correspondente aos componentes LGPL aplicáveis, deverá ser verificada antes da distribuição pública dos binários.

## Aviso

O Archer Ren'Py R36S é um projeto comunitário independente e não oficial. Não possui afiliação oficial ou endosso dos desenvolvedores do Ren'Py, ArcherOS ou Midnight Station.

Esta versão candidata destina-se à validação privada e a testes antes da distribuição pública definitiva.

Utilize este software por sua conta e risco.

---

**Feito para a comunidade R36S.**

**Gratuito. Comunitário. Nativo por natureza.**