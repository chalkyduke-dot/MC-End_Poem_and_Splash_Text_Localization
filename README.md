[简体中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

---

公告12.9:
本日MC JAVA版发布了26.4的正式版，但由于此版本未加入任何闪烁标语，因此，本项目暂不更新，可以直接用26.3的资源包，对整体游玩并无任何影响，若启用资源包时提示版本不兼容，直接启用，忽略提示即可！

---

# 终末之诗及闪烁标语汉化

**Minecraft Java 版终末之诗与闪烁标语的简体中文汉化。** 替换两个文本文件即可生效，纯文本资源，不需要模组。

[![Minecraft Java Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-3C8527?logo=minecraft&logoColor=white)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![Language](https://img.shields.io/badge/Language-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-red)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/LICENSE)
[![Download](https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-Releases-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)

---

## 目录

- [项目简介][toc-intro]
- [官网][toc-site]
- [文档索引][toc-docs]
- [快速开始][toc-quickstart]
- [兼容性][toc-compat]
- [仓库结构][toc-structure]
- [参与贡献][toc-contribute]
- [维护者与致谢][toc-maintainers]
- [许可证][toc-license]
- [免责声明][toc-disclaimer]

> **提示**：GitHub 手机 App 内页内锚点可能跳不动（[App 已知问题](https://github.com/orgs/community/discussions/101163)），本页目录已用完整链接，一般可点；不行就用浏览器打开。

## 项目简介

击败末影龙后滚动的长诗叫**终末之诗**，主菜单旁随机闪现的黄色短句叫**闪烁标语**——官方中文语言包不翻译它们，本项目提供完整简体中文版本：

| 文件 | 内容 |
| --- | --- |
| [`texts/end.txt`](texts/end.txt) | 终末之诗译本，151 行（76 行正文），保留说话人配色与故障特效 |
| [`texts/splashes.txt`](texts/splashes.txt) | 闪烁标语 566 条，一行一条，含本地化玩梗与彩蛋 |

节选：

> 我看到你所指的那个玩家了。……你就是那个玩家。醒来吧。

```text
所见即所得！    限量版！    §k厉害了 233
```

- 不依赖 Forge / Fabric，不影响光影、优化模组或其他资源包；
- 文本里的 `PLAYERNAME` 由游戏自动替换为你的玩家名；
- **第一次使用？** 照[快速开始][toc-quickstart]操作即可，细节看[使用指南](docs/使用指南.md)，遇到问题查[常见问题](docs/常见问题.md)。

## 官网

**主站**：<https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/> ｜ **国内镜像**：<https://epsl.pages.dev/>

末地虚空主题的项目官网（GitHub Pages 主站 + Cloudflare Pages 国内镜像，内容同源），包含终末之诗全文、566 条闪烁标语完整列表与搜索、按版本筛选的资源包下载。国内访问慢时用镜像站，页面右上角可一键切换。

> **维护者注意**：官网源码在 `site/`，**任何一次内容更新都必须同步改官网并推送**——版本号、资源包清单、文本统计数字不同步会导致官网下载 404 或展示过期数据。完整清单见[交接文档 · 每次更新必做的同步](docs/HANDOFF.md#每次更新必做的同步)。

## 文档索引

| 文档 | 内容 |
| --- | --- |
| [使用指南](docs/使用指南.md) | 现成资源包 / 自己组包 / 替换 jar / 服务器下发 / 还原 |
| [常见问题](docs/常见问题.md) | 不生效、乱码、冲突、版本兼容、下载与更新 |
| [翻译规范](docs/翻译规范.md) | 文件格式、`§` 代码、术语表、自检清单 |
| [贡献指南](docs/贡献指南.md) | 反馈渠道、Issue / PR 流程、版权与准则 |
| [更新日志](docs/CHANGELOG.md) | 每个版本的变更记录 |
| [交接文档](docs/HANDOFF.md) | 项目结构、维护与发布流程、已知问题 |

## 快速开始

### 第一步：下载

- **推荐**：去 [Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest) 按游戏版本下载现成资源包 zip（23 个，覆盖 Java 1.13 – 26.3，如 1.21.4 对应 `end-splash-cn-1.21.4.zip`）；
- **自己组包**：下载 `end.txt` 与 `splashes.txt`（[Releases 附件](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)或 [raw 直链](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/texts/end.txt)）。

### 第二步：安装

**方式一：资源包（推荐，Java 1.13+，可随时开关）**

现成 zip 直接复制到 `.minecraft/resourcepacks/`，再在游戏 **选项 → 资源包** 里移到「已选中」即可。自己组包时按此结构放文件，压缩成 zip 后同样放入 `resourcepacks/` 并启用：

```text
终末之诗汉化包/
├── pack.mcmeta
└── assets/minecraft/texts/
    ├── end.txt
    └── splashes.txt
```

```json
{ "pack": { "pack_format": 61, "description": "§a终末之诗及闪烁标语汉化" } }
```

`pack_format` 要按游戏版本改（上例 61 对应 1.21.4，完整对照表见[使用指南](docs/使用指南.md)），压缩成 zip 时根目录必须直接是 `pack.mcmeta` 和 `assets/`，不能多套一层文件夹。

**方式二：替换版本 jar（会改游戏文件，先备份）**

用压缩软件打开 `.minecraft/versions/<版本号>/<版本号>.jar`，把两个文件覆盖进 `assets/minecraft/texts/`，重启游戏。

### 第三步：验证

主菜单看到中文闪烁标语即生效（第 552 行是彩蛋「第552个闪烁标语!」，最后一行是「恭喜你，看到了最后一条闪烁标语!」）；终末之诗需进末地击败末影龙后查看。完整步骤与服务器下发见[使用指南](docs/使用指南.md)。

## 兼容性

| 平台 / 版本 | 支持情况 |
| --- | --- |
| Java 1.13 – 26.3 | ✅ 有对应现成资源包 zip |
| 更新的 Java 版 | ✅ 资源包方式，按 [Wiki 对照表](https://minecraft.wiki/w/Pack_format) 改 `pack_format` 即可 |
| Java 1.7 – 1.12 | ⚠️ 可尝试替换 jar 内文本，未逐一验证 |
| 多人游戏 | ✅ 客户端生效，各装各的；服主可用服务器资源包下发 |
| 模组 / 光影 / 其他资源包 | ✅ 纯文本，无冲突 |
| 基岩版 / 网易中国版 | ❌ 格式不同，暂不支持（见[使用指南](docs/使用指南.md)） |

## 仓库结构

```text
.
├── README.md                    项目介绍（本文件）
├── LICENSE                        AGPL-3.0
├── texts/
│   └── end.txt / splashes.txt 两个汉化文本（游戏内 assets/minecraft/texts/）
├── site/                          项目官网（GitHub Pages 静态站，含诗句与全部标语）
├── .github/                       Issue 表单与 PR 模板
├── scripts/build_packs.py         资源包构建脚本（发布用）
├── scripts/build_pages.py         官网子页面生成脚本
└── docs/                          使用指南 / 常见问题 / 翻译规范 / 贡献指南 / 更新日志 / 交接文档
```

## 参与贡献

尤其欢迎**译文校对**与**新标语**：

- 提交 [Issue](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues/new/choose)（附游戏版本与截图）；
- 直接提 PR（先读[翻译规范](docs/翻译规范.md)与[贡献指南](docs/贡献指南.md)）；
- QQ 群 **1067323965** / QQ **366417957** / **chalkyduke@outlook.com**。

> 改动了 `texts/` 里的文本？记得同步官网 `site/`（详见[官网](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#官网)）：官网内嵌了诗句与全部标语，不同步会出现旧内容。

## 维护者与致谢

| 成员 | 职责 |
| --- | --- |
| ChalkyDuke | 原作者 & 核心开发：终末之诗与闪烁标语的翻译 |
| zzy89216-gif | 核心开发：仓库建设、文档体系、资源包构建与发布流程 |

感谢所有参与校对与反馈的玩家，以及 Minecraft 中文社区积累的官方译名资料。

## 许可证

[AGPL-3.0](LICENSE)。可自由使用、修改与再分发（保留署名与许可证）；早期文档曾误写 GPL-3.0，以 `LICENSE` 为准。

## 免责声明

非官方社区汉化项目，与 Mojang Studios、Microsoft 无关。Minecraft 是 Mojang Studios 的商标。

---

[![powered by dsh](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)

文档由 DeepSeek Harness 协助整理。

[toc-intro]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目简介
[toc-site]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#官网
[toc-docs]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#文档索引
[toc-quickstart]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#快速开始
[toc-compat]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#兼容性
[toc-structure]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#仓库结构
[toc-contribute]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#参与贡献
[toc-maintainers]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#维护者与致谢
[toc-license]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#许可证
[toc-disclaimer]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#免责声明


## Contributors

<a href="https://github.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization" alt="Contributors" />
</a>

## Star History

<a href="https://www.star-history.com/?repos=chalkyduke-dot%2FMC-End_Poem_and_Splash_Text_Localization&type=timeline&logscale=&releases=&legend=bottom-right">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization&type=timeline&theme=dark&logscale&legend=bottom-right" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization&type=timeline&logscale&legend=bottom-right" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization&type=timeline&logscale&legend=bottom-right" />
 </picture>
</a>
