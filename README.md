<p align="center">
  <a href="README.md">🇺🇸 English</a> |
  <a href="README.pt-BR.md">🇧🇷 Português</a> |
</p>

# Archer Ren'Py R36S

**Native Ren'Py runtime for the R36S running ArcherOS (formerly Arch R).**

![Version](https://img.shields.io/badge/version-1.0--rc1-orange)
![Platform](https://img.shields.io/badge/platform-R36S-blue)
![Architecture](https://img.shields.io/badge/architecture-ARM64-blue)
![RenPy](https://img.shields.io/badge/Ren%27Py-7.8.7%20%7C%208.6.2-ff7f7f)
![Status](https://img.shields.io/badge/status-experimental-orange)

## About

Archer Ren'Py R36S is an independent community project designed to bring Ren'Py visual novels to the R36S handheld through native ARM64 execution.

Unlike traditional hardware emulation, this project runs the Ren'Py engine directly on Linux, taking advantage of the R36S hardware and its Mali GPU.

The goal is to provide a lightweight, accessible and convenient way to enjoy compatible visual novels on the R36S without requiring individual game ports.

This project is developed for the community and is distributed free of charge.

## Features

- Native ARM64 / AArch64 execution.
- Ren'Py 7.8.7 and 8.6.2 support.
- Hardware-accelerated graphics using the proprietary Mali driver.
- Wayland, EGL and OpenGL ES support.
- Physical gamepad support.
- Virtual mouse and keyboard.
- Built-in file manager.
- Universal tools menu.
- English and Portuguese interface.
- Automatic Ren'Py runtime selection.
- Centralized game saves.
- Shared configuration options.
- CPU and memory optimizations for the R36S.
- ArcherOS launcher integration.
- Midnight Station theme integration.
- Offline installation and uninstallation.
- No Wine, Box64 or x86 emulation required.
- No system graphics driver replacement.

## Supported Platform

| Component | Specification |
|---|---|
| Device | R36S |
| Operating system | ArcherOS / Arch R |
| Architecture | ARM64 / AArch64 |
| Processor | Rockchip RK3326 |
| GPU | Mali-G31 |
| Graphics driver | Proprietary libMali |
| Display server | Wayland |
| Screen resolution | 640 × 480 |
| Ren'Py 7 runtime | 7.8.7 |
| Ren'Py 8 runtime | 8.6.2 |

Other devices and operating systems have not been validated.

## Installation

### Requirements

- R36S running a compatible version of ArcherOS.
- SSH access with root privileges.
- A writable Linux filesystem.
- Sufficient storage space.

### Instructions

1. Download the installation package from the Releases section when a public release becomes available.

2. Extract the archive to a writable Linux filesystem.

   Do not run the installer directly from an exFAT partition.

3. Connect to your R36S via SSH as root.

4. Navigate to the extracted package directory.

5. Run:

```sh
sh install.sh
```

6. Restart your device.

The Ren'Py category should appear in the ArcherOS launcher after a successful installation.

The installation process works offline and does not replace the system graphics drivers or remount system partitions.

## Adding Games

Place your legally obtained Ren'Py games inside:

```text
/storage/roms/renpy/Games/
```

Each game directory must use the `.renpy` extension and contain the original `game` directory.

Example:

```text
/storage/roms/renpy/
├── Games/
│   ├── MyVisualNovel.renpy/
│   │   └── game/
│   └── AnotherGame.renpy/
│       └── game/
└── Saves/
```

Once added, compatible games can be launched directly from the Ren'Py category in ArcherOS.

Commercial games and personal save files are not included in this project.

## Save Files

Game saves are centralized in:

```text
/storage/roms/renpy/Saves/
```

This makes it easier to manage and back up save files independently of the installed runtimes.

## Tools Menu

Press **Y** to open the universal Tools menu.

Available features include:

- Virtual keyboard.
- Virtual mouse.
- File manager.
- Shared runtime configuration.

The interface supports English and Portuguese.

## Runtime Selection

The launcher automatically selects between the included Ren'Py runtimes.

| Runtime | Version | Target |
|---|---|---|
| Ren'Py 7 | 7.8.7 | Legacy Python 2-based games |
| Ren'Py 8 | 8.6.2 | Modern Python 3-based games |

Automatic detection uses indicators associated with Python 2 compatibility.

For troubleshooting, runtime selection can be manually overridden using the following environment variable:

```sh
R36S_RUNTIME=7
```

Or:

```sh
R36S_RUNTIME=8
```

Automatic detection does not guarantee compatibility with every game.

## Uninstallation

From the extracted installation package, run:

```sh
sh uninstall.sh --confirm
```

Alternatively, use the installed uninstaller:

```sh
python3 /storage/renpy/installer-state/installer.py uninstall --confirm
```

The uninstaller restores previously backed-up system files, including launcher catalog entries and theme assets.

**Important:** Changes made to these files after installation may be lost during restoration.

Games, save files and personal configuration files are preserved.

## System Integrity

This project aims to preserve the original ArcherOS environment.

The installer requires a compatible system catalog located at one of the following paths:

```text
/storage/.config/archr/systems.cfg
/usr/share/archr/systems.cfg
```

It also requires a writable `/usr/bin` directory.

If the required conditions are not met, the installer stops or attempts to roll back its changes.

The project does not:

- Replace system graphics drivers.
- Modify the Linux kernel.
- Require x86 hardware emulation.
- Remount system partitions.
- Intentionally remove existing games or save files.

## Known Limitations

This is an experimental release candidate.

- Universal Ren'Py game compatibility is not guaranteed.
- Some games may require newer or older engine versions.
- Games using platform-specific native extensions may not work.
- Performance depends on game complexity and memory requirements.
- Installation on a clean ArcherOS system has not yet been fully validated.
- Compatibility with future ArcherOS updates is not guaranteed.

Back up your important files before installing.

## Roadmap

- [ ] Validate installation on a clean ArcherOS system.
- [ ] Expand the game compatibility database.
- [ ] Improve automatic runtime detection.
- [ ] Continue CPU and memory optimizations.
- [ ] Complete third-party license compliance review.
- [ ] Prepare the first stable public release.

## Licenses and Credits

This project includes Ren'Py and third-party software components distributed under their respective licenses.

Original Ren'Py license notices are included in:

```text
runtime/*/LICENSE.txt
```

Please refer to these files for the applicable license terms and upstream source repositories.

- [Ren'Py](https://www.renpy.org/) — Original visual novel engine.
- [Ren'Py source code](https://github.com/renpy/renpy) — Upstream development.
- ArcherOS — Linux-based handheld operating system.
- Midnight Station — Theme integration reference.

The custom artwork included in this project was generated using AI tools specifically for the Ren'Py category and its visual integration.

Third-party license compliance, including corresponding source availability for applicable LGPL components, must be verified before public binary distribution.

## Disclaimer

Archer Ren'Py R36S is an independent, unofficial community project. It is not affiliated with or endorsed by the Ren'Py, ArcherOS or Midnight Station developers.

This release candidate is intended for private validation and testing before definitive public distribution.

Use this software at your own risk.

## Contributing

Community feedback, compatibility reports, bug reports and performance improvements are welcome.

When reporting a game compatibility issue, please include:

- Game name and version.
- Ren'Py runtime version.
- ArcherOS version.
- Description of the issue.
- Relevant logs, when available.

---

**Made for the R36S community. Free of charge. Native by design.**