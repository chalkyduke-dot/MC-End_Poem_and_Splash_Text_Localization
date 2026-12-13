[简体中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

---

# Minecraft End Poem & Splash Text Localization

**A Simplified Chinese localization of the Minecraft Java Edition End Poem and splash texts.** Just replace two text files to apply it. This is a plain-text resource and does not require any mods.

[![Minecraft Java Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-3C8527?logo=minecraft&logoColor=white)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![Language](https://img.shields.io/badge/Language-Simplified%20Chinese-red)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/LICENSE)
[![Download](https://img.shields.io/badge/Download-Releases-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)

---

## Contents

- [Project Overview][toc-intro]
- [Website][toc-site]
- [Documentation][toc-docs]
- [Quick Start][toc-quickstart]
- [Compatibility][toc-compat]
- [Repository Structure][toc-structure]
- [Contributing][toc-contribute]
- [Maintainers & Acknowledgements][toc-maintainers]
- [License][toc-license]
- [Disclaimer][toc-disclaimer]

> **Note:** In-page anchor links may not work reliably in the GitHub mobile app ([known app issue](https://github.com/orgs/community/discussions/101163)). This table of contents uses full links and should generally work. If it does not, open this page in a browser.

## Project Overview

The long text that scrolls after you defeat the Ender Dragon is the **End Poem**. The short yellow phrases that randomly appear beside the main menu are **splash texts**. The official Chinese language pack does not translate either of them, so this project provides a complete Simplified Chinese localization:

| File | Contents |
| --- | --- |
| [`texts/end.txt`](texts/end.txt) | End Poem translation: 151 lines (76 lines of poem text), preserving speaker colors and visual glitch effects |
| [`texts/splashes.txt`](texts/splashes.txt) | 566 localized splash texts, one per line, including localized jokes and easter eggs |

A short excerpt:

> 我看到你所指的那个玩家了。……你就是那个玩家。醒来吧。

```text
所见即所得！    限量版！    §k厉害了 233
```

- No Forge or Fabric required. It does not interfere with shaders, performance mods, or other resource packs.
- The `PLAYERNAME` placeholder in the text is automatically replaced with your in-game player name.
- **First time using it?** Follow the [Quick Start][toc-quickstart]. For more details, see the [user guide](docs/使用指南.md); for troubleshooting, see the [FAQ](docs/常见问题.md).

## Website

**Main site**: <https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/> | **China mirror**: <https://epsl.pages.dev/>

An End-void themed project site (GitHub Pages, with a Cloudflare Pages mirror for faster access in mainland China; both serve the same content) featuring the full End Poem, all 566 splash texts with search, and resource packs filtered by game version. Use the switch in the top-right corner to move between them.

> **Note for maintainers:** The site source lives in `site/`, and **every content update must also be reflected there and pushed** — a version number, pack list, or text statistic that is not synchronized will cause broken download links or stale data on the site. See [handoff notes · Required sync with the website](docs/HANDOFF.md#每次更新必做的同步) for the full checklist.

## Documentation

| Document | Contents |
| --- | --- |
| [User Guide](docs/使用指南.md) | Ready-made resource packs, building your own pack, replacing files in the JAR, server distribution, and restoration |
| [FAQ](docs/常见问题.md) | Localization not applying, garbled text, conflicts, version compatibility, downloads, and updates |
| [Translation Guidelines](docs/翻译规范.md) | File formats, `§` formatting codes, terminology, and review checklist |
| [Contribution Guide](docs/贡献指南.md) | Feedback channels, Issue / PR workflow, copyright, and contribution standards |
| [Changelog](docs/CHANGELOG.md) | Changes in each release |
| [Handoff Notes](docs/HANDOFF.md) | Project structure, maintenance and release process, and known issues |

## Quick Start

### Step 1: Download

- **Recommended:** Download a ready-to-use resource-pack ZIP for your game version from [Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest). There are 23 packs covering Java Edition 1.13–26.3. For example, version 1.21.4 uses `end-splash-cn-1.21.4.zip`.
- **Build your own pack:** Download `end.txt` and `splashes.txt` from the [release assets](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest) or use the [direct raw link for `end.txt`](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/texts/end.txt).

### Step 2: Install

**Method 1: Resource pack (recommended; Java 1.13+; can be enabled or disabled at any time)**

Copy the ready-made ZIP into `.minecraft/resourcepacks/`, then open **Options → Resource Packs** in the game and move it to the "Selected" column.

If you are building the pack yourself, use the following directory structure, compress the files into a ZIP, and place it in `resourcepacks/` before enabling it:

```text
End-Poem-Chinese-Localization/
├── pack.mcmeta
└── assets/minecraft/texts/
    ├── end.txt
    └── splashes.txt
```

```json
{ "pack": { "pack_format": 61, "description": "§aEnd Poem and Splash Text Localization" } }
```

Set `pack_format` to the value required by your game version. The example value `61` is for version 1.21.4; see the [user guide](docs/使用指南.md) for the full version mapping table.

When creating the ZIP, `pack.mcmeta` and the `assets/` directory must be at the archive root. Do not include an extra enclosing folder.

**Method 2: Replace files in the version JAR (modifies game files; back them up first)**

Open `.minecraft/versions/<version>/<version>.jar` with an archive utility and overwrite the two files in `assets/minecraft/texts/`. Restart the game afterward.

### Step 3: Verify

The localization is active when Chinese splash texts appear on the main menu. Line 552 is the easter egg "The 552nd splash text!", and the final line reads "Congratulations, you have seen the very last splash text!"

To view the localized End Poem, enter the End and defeat the Ender Dragon. For complete instructions and server-side distribution, see the [user guide](docs/使用指南.md).

## Compatibility

| Platform / Version | Support |
| --- | --- |
| Java Edition 1.13–26.3 | ✅ Ready-made resource-pack ZIPs are available |
| Later Java Edition versions | ✅ Use the resource-pack method and update `pack_format` according to the [Minecraft Wiki reference table](https://minecraft.wiki/w/Pack_format) |
| Java Edition 1.7–1.12 | ⚠️ Replacing the text files in the JAR may work, but these versions have not been individually tested |
| Multiplayer | ✅ Applies on each client independently; server owners can also distribute it through a server resource pack |
| Mods / shaders / other resource packs | ✅ Plain-text files; no known conflicts |
| Bedrock Edition / NetEase China Edition | ❌ Not supported for now because their formats are different (see the [user guide](docs/使用指南.md)) |

## Repository Structure

```text
.
├── README.md                    Project overview (Chinese)
├── README.en.md                 Project overview (English)
├── LICENSE                      AGPL-3.0
├── texts/
│   └── end.txt / splashes.txt   The two localized text files
│                                (used in-game under assets/minecraft/texts/)
├── site/                        Project website (static GitHub Pages site
│                                with the poem and all splash texts)
├── .github/                     Issue forms and PR templates
├── scripts/build_packs.py       Resource-pack build script (for releases)
├── scripts/build_pages.py       Sub-page generator for the website
└── docs/                        User guide / FAQ / translation guidelines /
                                 contribution guide / changelog / handoff notes
```

## Contributing

Contributions are especially welcome for **translation proofreading** and **new splash-text suggestions**:

- Open an [Issue](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues/new/choose) (include your game version and screenshots).
- Submit a pull request directly. Please read the [Translation Guidelines](docs/翻译规范.md) and [Contribution Guide](docs/贡献指南.md) first.
- QQ Group: **1067323965** / QQ: **366417957** / Email: **chalkyduke@outlook.com**.

## Maintainers & Acknowledgements

| Member | Role |
| --- | --- |
| ChalkyDuke | Original author & core developer: translation of the End Poem and splash texts |
| zzy89216-gif | Core developer: repository setup, documentation system, resource-pack builds, and release workflow |

Thanks to everyone who contributed proofreading and feedback, and to the Minecraft Chinese community for its accumulated official terminology references.

## License

[AGPL-3.0](LICENSE). You are free to use, modify, and redistribute this project, provided that attribution and the license are retained. Earlier documentation incorrectly referred to GPL-3.0; the `LICENSE` file is authoritative.

## Disclaimer

This is an unofficial community localization project and is not affiliated with Mojang Studios or Microsoft. Minecraft is a trademark of Mojang Studios.

---

[![powered by dsh](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)

Documentation prepared with assistance from DeepSeek Harness.

[toc-intro]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#project-overview
[toc-site]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#website
[toc-docs]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#documentation
[toc-quickstart]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#quick-start
[toc-compat]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#compatibility
[toc-structure]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#repository-structure
[toc-contribute]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#contributing
[toc-maintainers]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#maintainers--acknowledgements
[toc-license]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#license
[toc-disclaimer]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.en.md#disclaimer
