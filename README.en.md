# Minecraft End Poem & Splash Text Localization

[简体中文](README.md) | **English**

A Simplified Chinese localization for the **End Poem** and **splash texts** in Minecraft Java Edition. Replace two text files to use it — no mods or loaders required.

> **Note:** Minecraft Bedrock Edition is not supported.

## Overview

The long poem shown after defeating the Ender Dragon is known as the *End Poem*. The short, randomly displayed yellow messages on the title screen are called *splash texts*. These two pieces of text are not translated by the official Chinese language pack.

This project provides a complete Simplified Chinese localization for both:

| File | Contents |
| --- | --- |
| [`texts/end.txt`](texts/end.txt) | End Poem localization: 151 lines (76 lines of poem text), preserving speaker colors and visual effects |
| [`texts/splashes.txt`](texts/splashes.txt) | 568 splash texts, one per line, including localized jokes and easter eggs |

A short excerpt:

> 我看到你所指的那个玩家了。……你就是那个玩家。醒来吧。

The localization is provided as plain text:

- No Forge or Fabric required.
- Compatible with shaders, performance mods, and other resource packs in normal use.
- The `PLAYERNAME` placeholder is automatically replaced with the player's in-game name.
- You can install it as a resource pack or replace the text files inside the game JAR.

## Documentation

The following detailed guides are currently available in Chinese:

| Document | Description |
| --- | --- |
| [Installation Guide](docs/使用指南.md) | Resource pack installation, manual packaging, JAR replacement, server distribution, and restoring the original files |
| [FAQ](docs/常见问题.md) | Troubleshooting installation, encoding, compatibility, downloads, and updates |
| [Translation Guidelines](docs/翻译规范.md) | File format, formatting codes, terminology, and review checklist |
| [Contributing Guide](docs/贡献指南.md) | How to report issues and submit pull requests |
| [Changelog](docs/CHANGELOG.md) | Version history |
| [Maintainer Handoff](docs/HANDOFF.md) | Repository structure, maintenance, release process, and known issues |

## Quick Start

### 1. Download

Visit [Releases](https://github.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization/releases) and download the resource pack ZIP matching your Minecraft Java Edition version.

Prebuilt resource packs are available for Java Edition **1.13–26.3**. For manual installation or custom packaging, download `end.txt` and `splashes.txt` from the repository or from the release assets.

### 2. Install

**Option A: Install as a resource pack (recommended)**

This method is recommended for Java Edition 1.13 and later. It does not modify game files and can be enabled or disabled at any time.

1. Copy the downloaded ZIP file into `.minecraft/resourcepacks/`. Do not extract it.
2. Launch Minecraft and open **Options → Resource Packs**.
3. Move the localization pack from **Available** to **Selected**. Place it above other packs if necessary.
4. Click **Done**.

If you are creating the resource pack manually, use this directory structure:

```text
End-Poem-Localization/
├── pack.mcmeta
└── assets/
    └── minecraft/
        └── texts/
            ├── end.txt
            └── splashes.txt
```

Example `pack.mcmeta`:

```json
{
  "pack": {
    "pack_format": 61,
    "description": "Minecraft End Poem and Splash Text Localization"
  }
}
```

Set `pack_format` to the value required by your Minecraft version. The example above (`61`) is for Java Edition 1.21.4. See the [Minecraft Wiki pack format reference](https://minecraft.wiki/w/Pack_format) for the relevant value for other versions.

When creating the ZIP, make sure its root contains `pack.mcmeta` and the `assets/` directory directly. Do not include an extra parent folder.

**Option B: Replace the text files inside the game JAR**

This method modifies game files. Back up the original files first.

1. Exit Minecraft and open `.minecraft/versions/<version>/<version>.jar` with an archive utility such as 7-Zip or WinRAR.
2. Navigate to `assets/minecraft/texts/`.
3. Replace the existing `end.txt` and `splashes.txt` with the files from this project.
4. Close the archive utility and launch the game.

A launcher repair or game update may overwrite these changes. If that happens, repeat the replacement process.

### 3. Verify

You should see Chinese splash texts on the title screen. The End Poem localization appears after you defeat the Ender Dragon and enter the End Poem sequence.

The splash text file includes two intentional markers:

- Line 553: `第553个闪烁标语!`
- Final line: `恭喜你，看到了最后一条闪烁标语!`

These can help verify that the correct file is being loaded.

## Compatibility

| Platform / Version | Status |
| --- | --- |
| Minecraft Java Edition 1.13–26.3 | Supported; prebuilt resource packs are available |
| Later Java Edition versions | Resource pack installation should work; update `pack_format` as needed |
| Java Edition 1.7–1.12 | Manual JAR replacement may work, but these versions have not all been tested |
| Multiplayer | Supported on the client; each player can install it individually. Server owners can distribute it with a server resource pack |
| Mods, shaders, and other resource packs | Generally compatible; this project only replaces two text files |
| Minecraft Bedrock Edition | Not supported; its file formats and paths are different |
| NetEase China Edition | Not verified |

## Repository Structure

```text
.
├── README.md                 Chinese project overview
├── README.en.md              English project overview
├── LICENSE                   AGPL-3.0 license
├── texts/
│   ├── end.txt               Localized End Poem
│   └── splashes.txt          Localized splash texts
├── .github/                  Issue forms and pull request templates
├── scripts/
│   └── build_packs.py        Resource pack build script
└── docs/                     Guides, FAQ, translation guidelines,
                              contribution guide, changelog, and handoff notes
```

The files in `texts/` are intended for the game's `assets/minecraft/texts/` directory.

## Contributing

Contributions are welcome, especially proofreading, translation suggestions, and new splash text ideas.

- Open an [Issue](https://github.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization/issues) to report a problem. Include your Minecraft version and screenshots when relevant.
- Submit a pull request after reviewing the [Translation Guidelines](docs/翻译规范.md) and [Contributing Guide](docs/贡献指南.md).

For questions or feedback, you can also contact the maintainers:

- QQ Group: `1067323965`
- QQ: `366417957`
- Email: `chalkyduke@outlook.com`

## Maintainers & Acknowledgements

| Contributor | Role |
| --- | --- |
| ChalkyDuke | Original author and core developer; translated the End Poem and splash texts |
| zzy89216-gif | Core development; repository structure, documentation, resource pack build and release workflow |

Thanks to everyone who has helped with proofreading and feedback, and to the Minecraft Chinese community for its accumulated official terminology references.

## License

This project is licensed under the [GNU Affero General Public License v3.0 (AGPL-3.0)](LICENSE).

You may use, modify, and redistribute this project under the terms of the license. Preserve the applicable copyright notices and license.

## Disclaimer

This is an unofficial community localization project and is not affiliated with, endorsed by, or associated with Mojang Studios or Microsoft.

Minecraft is a trademark of Mojang Studios.
