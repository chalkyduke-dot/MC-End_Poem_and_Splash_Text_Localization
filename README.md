# 终末之诗及闪烁标语汉化

**给 Minecraft Java 版玩家的终末之诗与闪烁标语简体中文汉化。** 替换游戏自带的两个文本文件即可生效，不需要安装模组。

[![Minecraft Java Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-3C8527?logo=minecraft&logoColor=white)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#兼容性)
[![Language](https://img.shields.io/badge/Language-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-red)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目简介)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](LICENSE)
[![Download](https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-Releases-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)

---

## 目录

- [项目简介][toc-intro]
- [文档索引][toc-docs]
- [效果预览][toc-preview]
- [项目特点][toc-features]
- [文件一览][toc-files]
- [快速开始][toc-quickstart]
- [兼容性][toc-compat]
- [仓库结构][toc-structure]
- [参与贡献][toc-contribute]
- [维护者与致谢][toc-maintainers]
- [许可证][toc-license]
- [免责声明][toc-disclaimer]

> **提示**：在 GitHub 手机 App 内，目录锚点可能无法跳转（[App 已知问题](https://github.com/orgs/community/discussions/101163)），用浏览器打开本页即可正常使用；手机端也可以直接点下方「文档索引」进入各文档。

## 项目简介

在 Minecraft Java 版里，击败末影龙后缓缓滚动的那首长诗叫**终末之诗**（End Poem），主菜单标题旁随机闪现的黄色短句叫**闪烁标语**（Splash Text）。这两段文字一直只以英文原文呈现，官方中文语言包并不翻译它们。

本项目提供这两份文本的完整简体中文版本：

- `end.txt` —— 终末之诗简体中文译本，保留原版的两位说话人配色与故障特效；
- `splashes.txt` —— 568 条闪烁标语的简体中文版，包含本地化玩梗与彩蛋。

你只需要用本项目提供的文件替换游戏内的同名文本，就能在单人存档与多人游戏中看到中文。

> **提示**：本项目是纯文本资源，不是模组，不需要 Forge / Fabric，也不会影响光影、优化模组或其他资源包。

> **第一次使用？** 先看[文件一览][toc-files]确认要下载的文件，再照[快速开始][toc-quickstart]操作；想了解细节或多人服务器，见[使用指南](docs/使用指南.md)；遇到问题查[常见问题](docs/常见问题.md)。

---

> **提示**：在 GitHub 手机 App 内，目录锚点可能无法跳转（[App 已知问题](https://github.com/orgs/community/discussions/101163)），用浏览器打开本页即可正常使用；手机端也可以直接点下方「文档索引」进入各文档。
## 文档索引

| 文档 | 适合谁 | 内容 |
|---|---|---|
| [使用指南](docs/使用指南.md) | 玩家、服主 | 资源包与替换 jar 的完整步骤、服务器资源包、还原方法 |
| [常见问题](docs/常见问题.md) | 玩家 | 安装后不生效、乱码、冲突、多人游戏、下载与更新 |
| [翻译规范](docs/翻译规范.md) | 译者、校对者 | 文本格式要求、`§` 颜色代码、术语表、自检清单 |
| [贡献指南](docs/贡献指南.md) | 所有贡献者 | 可以贡献什么、反馈渠道、Issue / PR 流程、版权与准则 |
| [更新日志](CHANGELOG.md) | 所有人 | 每个版本的变更记录 |
| [交接文档](HANDOFF.md) | 维护者 | 项目结构、维护与发布流程、已知问题与待办 |

---

## 效果预览

终末之诗节选（游戏内会保留绿色/青色说话人配色与故障文字效果）：

> 我看到你所指的那个玩家了。
>
> 无伤大雅，他认为我们是游戏的一部分。
>
> ……而宇宙说，我爱你，因为你就是爱。
>
> 你就是那个玩家。
>
> 醒来吧。

闪烁标语节选：

```text
所见即所得！
绝佳！
100%纯正！
限量版！
第553个闪烁标语!
恭喜你，看到了最后一条闪烁标语!
```

---

## 项目特点

| 特点 | 说明 |
|---|---|
| 完整终末之诗 | 76 行正文，对照英文原版逐段翻译，保留 `§2` / `§3` 说话人配色与 `§f§k§a§b` 故障特效 |
| 全量闪烁标语 | 568 条，基于原版标语汉化，并加入中文梗与彩蛋 |
| 玩家名自动替换 | 文本中的 `PLAYERNAME` 占位符由游戏自动替换为你的玩家名 |
| 两种安装方式 | 资源包覆盖（推荐）或直接替换版本 jar 内的文本文件 |
| 全版本资源包 | Releases 提供 23 组按 `pack_format` 分好版本的现成资源包 zip（Java 版 1.13 – 26.3），下载对应版本组直接导入，无需自己组包 |
| 编码规范 | UTF-8 无 BOM、LF 换行，避免游戏内乱码 |
| 开源可修改 | AGPL-3.0 许可，欢迎校对、润色与再分发（请保留署名） |

---

## 文件一览

| 文件 | 内容 | 规模 | 游戏内路径 |
|---|---|---|---|
| [`end.txt`](end.txt) | 终末之诗简体中文译本 | 151 行（76 行正文） | `assets/minecraft/texts/end.txt` |
| [`splashes.txt`](splashes.txt) | 闪烁标语简体中文版 | 568 条，一行一条 | `assets/minecraft/texts/splashes.txt` |

> 这两个文件就是全部汉化内容。[Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest) 还提供按版本分组的 23 个现成资源包 zip（已包含上面两个文件与 `pack.mcmeta`），以及可直接下载的两个原始文本文件。

---

## 快速开始

### 第一步：下载文件

最省事：前往 [Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)，按你的游戏版本下载对应的**现成资源包 zip**（如玩 1.21.4 就下 `end-splash-cn-1.21.4.zip`），直接拖进 `.minecraft/resourcepacks/` 即可，见方式一第 3 步。

没有对应版本的现成包、或想自己组包时，下载 `end.txt` 与 `splashes.txt` 两个原始文件：

- 从 [Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest) 附件下载；
- 或者直接下载仓库中的最新版本：[`end.txt`](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/end.txt)、[`splashes.txt`](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/splashes.txt)。

### 第二步：任选一种安装方式

**方式一：资源包覆盖（推荐，Java 版 1.13 及以上）**

**懒人路线（推荐）**：Releases 里的资源包 zip 已经组好（`pack.mcmeta` + 两个文本文件，`pack_format` 已按版本分好），下载后直接复制到 `.minecraft/resourcepacks/`，进游戏启用即可，跳过后面的组包步骤。

**自己组包**：没有对应版本的现成包、或要改文本内容时，把两个文本按原路径放进资源包：

```text
终末之诗汉化包/
├── pack.mcmeta
├── pack.png                可选，资源包图标
└── assets/
    └── minecraft/
        └── texts/
            ├── end.txt
            └── splashes.txt
```

```json
{
  "pack": {
    "pack_format": 61,
    "description": "§a终末之诗及闪烁标语汉化"
  }
}
```

> 上例中的 `61` 对应 1.21.4，`pack_format` 必须按你的游戏版本修改，完整对照表（1.13 – 26.3）见[使用指南](docs/使用指南.md)，更高版本以 [Minecraft Wiki](https://minecraft.wiki/w/Pack_format) 为准。压缩成 zip 时，根目录必须直接是 `pack.mcmeta` 和 `assets/`，不能再多套一层文件夹。

**方式二：直接替换版本 jar 内的文本**

找到 `.minecraft/versions/<版本号>/<版本号>.jar`，用压缩软件打开（不要整体解压），把文件覆盖到 `assets/minecraft/texts/` 下，然后重启游戏。

> **注意**：此方式会修改游戏本体文件，操作前请备份原始 jar；游戏版本升级后需要重新替换。

完整步骤、多人服务器下发与还原方法见 **[使用指南](docs/使用指南.md)**。

### 第三步：验证效果

- 终末之诗：进入末地击败末影龙（或使用对应存档/命令），观看终末之诗是否显示中文；
- 闪烁标语：回到主菜单，观察标题旁闪烁的黄色文字。

---

## 兼容性

| 平台 / 版本 | 支持情况 |
|---|---|
| Java 版 1.13 – 26.3 | ✅ 有现成资源包 zip（23 个版本组，Releases 下载），直接导入 |
| Java 版 1.13 及以上（含更新版本） | ✅ 资源包方式最省事、可随时开关；更高版本查 [pack_format 对照表](docs/使用指南.md) |
| Java 版 1.7 – 1.12 | ⚠️ 可尝试直接替换版本 jar 内文本，未逐一验证 |
| 多人游戏 | ✅ 客户端生效；每位玩家需各自安装，服主也可用服务器资源包下发 |
| 模组 / 光影 / 其他资源包 | ✅ 纯文本资源，无代码冲突；同名文本按资源包加载顺序覆盖 |
| 基岩版（手机 / Win10 / 主机） | ❌ 不支持，基岩版使用 `splashes.json`，文件格式不同 |
| 网易中国版 | ❌ 暂未支持与验证，目录结构与官方版不同 |

> 更详细的兼容性说明与排错方法见 **[常见问题](docs/常见问题.md)**。

---

## 仓库结构

```text
.
├── README.md                      项目介绍（本文件）
├── CHANGELOG.md                   更新日志
├── HANDOFF.md                     维护者交接文档
├── LICENSE                        AGPL-3.0 许可证
├── end.txt                        终末之诗简体中文译本
├── splashes.txt                   闪烁标语简体中文版
├── .gitignore
├── .github/
│   ├── ISSUE_TEMPLATE/            Issue 表单（问题反馈 / 翻译建议）
│   └── PULL_REQUEST_TEMPLATE.md   PR 模板
├── scripts/
│   └── build_packs.py             资源包构建脚本：按 pack_format 表生成全部版本 zip（发布用）
└── docs/
    ├── 使用指南.md                两种安装方式与还原、服务器下发
    ├── 常见问题.md                不生效、乱码、兼容性等 FAQ
    ├── 翻译规范.md                文件格式、颜色代码、术语表与自检清单
    └── 贡献指南.md                反馈渠道、Issue / PR 流程与审核标准
```

---

## 参与贡献

欢迎任何形式的反馈与贡献，尤其是**译文校对**——如果你发现错译、漏译、用词不符合官方译名，或者有更好的标语创意，都欢迎告诉我们：

- 提交 [Issue](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues/new/choose)（推荐，附上游戏版本与截图）；
- 直接提交 Pull Request（请先阅读 [翻译规范](docs/翻译规范.md) 与 [贡献指南](docs/贡献指南.md)）；
- 加入官方 QQ 群：**1067323965**；
- 联系 QQ：**366417957**；
- 发送邮件至：**chalkyduke@outlook.com**。

你的每一条反馈，都是推进本项目标准化和完善的重要动力。

---

## 维护者与致谢

| 职责 | 成员 |
|---|---|
| 原作者 & 核心开发 | ChalkyDuke |
| 代码扩容 & 开源适配 | zzy89216-gif |

感谢所有参与翻译、校对与反馈的玩家，以及 Minecraft 中文社区长期积累的官方译名资料。

---

## 许可证

本项目采用 **[GNU Affero General Public License v3.0（AGPL-3.0）](LICENSE)** 许可证。仓库早期文档曾误写为 GPL-3.0，**请以 `LICENSE` 文件为准**。

你可以在遵守 AGPL-3.0 的前提下自由使用、修改与再分发本项目；再分发时请保留原作者与贡献者的版权声明，并附上完整许可证文本。若你将修改后的版本作为网络服务的一部分提供，同样需要公开对应源码。

---

## 免责声明

本项目是非官方社区汉化项目，与 Mojang Studios、Microsoft 无关。Minecraft 是 Mojang Studios 的商标。汉化文本的著作权归译者与贡献者所有，游戏原始文本的著作权归其原作者所有。

---

[![](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)

文档由 DeepSeek Harness 协助整理。

[toc-intro]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目简介
[toc-docs]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#文档索引
[toc-preview]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#效果预览
[toc-features]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目特点
[toc-files]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#文件一览
[toc-quickstart]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#快速开始
[toc-compat]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#兼容性
[toc-structure]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#仓库结构
[toc-contribute]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#参与贡献
[toc-maintainers]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#维护者与致谢
[toc-license]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#许可证
[toc-disclaimer]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#免责声明
