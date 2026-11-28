# 交接文档

> 面向接手本项目的维护者：读完本文，你应当能够独立完成文本维护、校对、发布与问题排查。
> 最后更新：2026-11-28 ｜ 对应版本：1.1.0（tag `v1.1.0`）

## 目录

- [交接速览](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#交接速览)
- [项目边界](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#项目边界)
- [仓库结构](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#仓库结构)
- [文本文件技术规格](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#文本文件技术规格)
- [内容维护流程](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#内容维护流程)
- [发布流程](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#发布流程)
- [已知问题与待办](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#已知问题与待办)
- [账号、权限与安全](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#账号权限与安全)
- [排障速查](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#排障速查)
- [文档维护约定](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#文档维护约定)
- [交接清单](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#交接清单)
- [变更记录](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/HANDOFF.md#变更记录)

---

## 交接速览

| 项目 | 内容 |
|---|---|
| 项目名 | 终末之诗及闪烁标语汉化 |
| 定位 | Minecraft **Java 版**终末之诗（`end.txt`）与闪烁标语（`splashes.txt`）的简体中文汉化 |
| 仓库 | <https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization> |
| 默认分支 | `main` |
| 许可证 | **AGPL-3.0**（以根目录 `LICENSE` 为准，历史 README 曾误写为 GPL-3.0） |
| 当前发布 | tag `v1.1.0` / Release「汉化 v1.1.0」（2026-11-28），附件：23 个全版本资源包 zip（1.13 – 26.3）+ `end.txt`、`splashes.txt`；首个发布保留为 tag `汉化` /「汉化文件下载」 |
| 维护者 | ChalkyDuke（原作者 & 核心开发）、zzy89216-gif（代码扩容 & 开源适配） |
| 反馈渠道 | GitHub Issues、QQ 群 1067323965、QQ 366417957、chalkyduke@outlook.com |
| 构建系统 | 无编译器。发布时用 `python3 scripts/build_packs.py <版本号>` 生成全部版本资源包 zip（依赖仅 Python 标准库），产物放 `dist/`（git 忽略），上传到 Release 后本地可删 |
| 常用工具 | `git`、任意文本编辑器（需支持 UTF-8 无 BOM / LF）、`python3`（校验脚本用）、Minecraft Java 版客户端（实测） |

---

## 项目边界

**是什么**

- 两份纯文本汉化文件，以及围绕它们的文档与发布流程。
- 面向 Minecraft Java 版玩家；单人、多人客户端均可用，无需模组加载器。

**不是什么**

- 不是模组（mod），不注入游戏代码，不依赖 Forge / Fabric / NeoForge。
- 不支持基岩版（手机、Win10、主机）：基岩版使用 `splashes.json`，格式完全不同。
- 不含游戏本体资源；不提供盗版或破解内容。
- 不是 Mojang / Microsoft 官方项目，文档与发布中需保留免责声明。

---

## 仓库结构

```text
.
├── README.md                 项目门面：简介、预览、安装入口、文档索引
├── CHANGELOG.md              更新日志，按版本记录变更
├── HANDOFF.md                本文件：维护者交接文档
├── LICENSE                   AGPL-3.0 完整许可证文本
├── end.txt                   终末之诗简体中文译本（游戏内 assets/minecraft/texts/end.txt）
├── splashes.txt              闪烁标语简体中文版（游戏内 assets/minecraft/texts/splashes.txt）
├── .gitignore                垃圾文件忽略规则
├── .github/
│   ├── ISSUE_TEMPLATE/       Issue 模板：问题反馈、翻译建议
│   └── PULL_REQUEST_TEMPLATE.md
├── scripts/
│   └── build_packs.py        资源包构建脚本：按内置 pack_format 表生成全部版本 zip（发布用）
└── docs/
    ├── 使用指南.md           两种安装方式、服务器下发、还原方法
    ├── 常见问题.md           不生效、乱码、冲突、版本等 FAQ
    ├── 翻译规范.md           文件格式、§ 代码、术语表、自检清单
    └── 贡献指南.md           反馈渠道、Issue / PR 流程、版权与准则
```

> 仓库里唯一的脚本是 `scripts/build_packs.py`（发布时生成资源包 zip，仅用 Python 标准库）；不要为了「看起来专业」而引入编译、依赖安装等不必要的构建系统。

---

## 文本文件技术规格

两份文件的规格是维护的硬性底线，修改后必须逐项核对。

### `end.txt`（终末之诗）

| 项目 | 当前值 / 要求 |
|---|---|
| 游戏内路径 | `assets/minecraft/texts/end.txt` |
| 编码 | UTF-8，**无 BOM** |
| 换行 | LF（`\n`），不要 CRLF |
| 行数 | 151 行 = 76 行正文 + 72 行「只含一个空格」的段落分隔行 + 3 行空行 |
| 颜色代码 | `§2`、`§3` 表示两位说话人；`§f`、`§k`、`§a`、`§b` 用于故障/混淆文字 |
| 占位符 | `PLAYERNAME` 共 3 处，由游戏替换为玩家名，**禁止翻译、增删或改写** |
| 单行长度 | 当前最长 148 字符（第 103 行）；改动后的行建议不超过现有最长行，过长会影响阅读节奏 |
| 文件末尾 | 当前**没有**末尾换行；修改时保持与基线一致，不要额外追加空行（若统一改为以换行结尾，需同步更新翻译规范与校验脚本） |

### `splashes.txt`（闪烁标语）

| 项目 | 当前值 / 要求 |
|---|---|
| 游戏内路径 | `assets/minecraft/texts/splashes.txt` |
| 编码 | UTF-8，**无 BOM** |
| 换行 | LF（`\n`），不要 CRLF |
| 行数 | 568 行，一行一条标语，**不能有空行** |
| 长度 | 当前最长 32 字符（第 284 行）；新增上限 32 字符，建议控制在 20 字符以内，避免溢出标题区域 |
| 颜色代码 | 可用 `§1`–`§9`、`§a`–`§f`、`§k` 等；文件内已有彩虹示例 `§1C§2o§3l§4o§5r§6m§7a§8t§9i§ac` |
| 重复 | 当前有 2 条重复（`Minecraft!`、`似曾相识！`），待确认是否保留 |
| 行尾空白 | 当前 20 行行尾带制表符（Tab），行号为 335、465–467、477、493–506、568；建议清理 |
| 文件末尾 | 当前**没有**末尾换行；修改时保持与基线一致，不要额外追加空行 |

### 新增/修改文本的规则

1. 只改文本内容，不要动 `§` 代码的位置与含义；改颜色需对照[翻译规范](docs/翻译规范.md)中的代码说明。
2. 不要加入不可见字符（零宽空格、BOM、软连字符）。
3. 不要手动折行：游戏会按窗口宽度自动换行，手动插入的换行会变成新的行。
4. 修改后按[翻译规范 · 自检清单](docs/翻译规范.md#自检清单)逐项检查，并进游戏实测。
5. 统计数字（76 行、568 条等）发生变化时，同步更新 `README.md`、`CHANGELOG.md` 与本文件。

---

## 内容维护流程

```text
取基线 → 本地修改 → 自检 → 提交 → 实测 → 发布
```

1. **取基线**：`git pull` 拉取最新 `main`；若同步原版新标语，先确认原版对应版本的 `splashes.txt` 内容（基线版本待确认，见待办）。
2. **本地修改**：只改 `end.txt` / `splashes.txt`（以及需要同步的文档）。
3. **自检**：按[翻译规范 · 自检清单](docs/翻译规范.md#自检清单)检查编码、行数、`§` 代码、占位符、重复行、行尾空白。
4. **提交**：一次提交只做一类改动，commit message 用中文或英文均可，建议格式：
   - `fix(文本): 修正终末之诗第 103 行错译`
   - `feat(标语): 新增 5 条社区标语`
   - `docs: 更新使用指南`
5. **实测**：在至少一个 Java 版客户端用资源包方式验证（终末之诗需要末地击杀末影龙或使用现成存档）。
6. **发布**：见下一节。发布前后都要更新 `CHANGELOG.md`。

> **提示**：校对终末之诗时，建议对照英文原版逐段比对，并至少找一位母语者或资深玩家复核；单人校对容易漏掉语气与节奏问题。

---

## 发布流程

### 现状

- 首个发布：tag `汉化`，Release 名称「汉化文件下载」，发布于 2026-11-28，附件为 `end.txt`、`splashes.txt`。
- 当前最新：tag `v1.1.0`，Release 名称「汉化 v1.1.0」，发布于 2026-11-28，附件为 23 个全版本资源包 zip（Java 版 1.13 – 26.3）+ `end.txt`、`splashes.txt`，tag 指向包含全部内容的提交。
- 中文 tag `汉化` 不符合语义化版本；**保留它，不要移动或删除**，后续发布继续打 `vX.Y.Z` 新 tag。
- **已知瑕疵**：tag `汉化` 指向 `4e134b3`，该提交只改了 README，`end.txt` / `splashes.txt` 直到同日 `d4e2b5a` 才入库，Release 附件是手动上传的。因此旧 Release 的「Download ZIP」源码包不含文本文件，下载应使用 Release 附件或 `main` 分支。后续发布请让 tag 指向包含内容文件的提交。

### 建议流程

1. **确认内容通过自检**：文件规格（上节）+ 游戏实测。
2. **更新 CHANGELOG**：把「未发布」段落整理为新版本段落，写清日期、变更分类（新增 / 变更 / 修复 / 已知问题）。
3. **提交并推送 `main`**：
   ```bash
   git add -A
   git commit -m "docs(release): 准备 vX.Y.Z"
   git push origin main
   ```
4. **打语义化 tag**（建议从 `v1.1.0` 开始，遵循语义化版本）：
   ```bash
   git tag -a v1.1.0 -m "1.1.0: 校对终末之诗并清理重复标语"
   git push origin v1.1.0
   ```
5. **构建资源包**：`python3 scripts/build_packs.py vX.Y.Z`，在 `dist/` 生成 23 个现成 zip（包内 `description` 会带版本号）。若游戏出现新版本，先按 Wiki 在脚本 `PACK_FORMATS` 表与使用指南对照表中补一行，再重新生成。
6. **创建 Release**：GitHub → Releases → Draft a new release → 选择新 tag → 标题写 `汉化 vX.Y.Z` → 说明从 CHANGELOG 复制对应段落 → 上传附件：`dist/` 全部 zip + `end.txt` + `splashes.txt`（25 个文件可一次全选上传）→ 发布。
7. **发布后核对**：
   - `releases/latest` 能打开且附件可下载；
   - README 的下载徽章/链接、`docs/使用指南.md` 中的下载说明正常；
   - 新 tag 与 CHANGELOG 中的版本号一致；
   - 抽查 1 个 zip：根目录结构、`pack_format` 数值、两个文本与仓库源文件哈希一致。
8. **可选改进**：用 GitHub Actions 在打 tag 时自动校验文本规格、构建资源包并创建 Release，减少手工步骤（见待办）。

### 发布物约定

| 附件 | 必需 | 说明 |
|---|---|---|
| `end-splash-cn-<版本区间>.zip` | ✅ | 每个 `pack_format` 区间一个，当前 23 个（Java 版 1.13 – 26.3）；包内含 `pack.mcmeta` 与 `assets/minecraft/texts/` 两个文本，玩家可直接导入 |
| `end.txt` | ✅ | 与 `main` 分支内容一致 |
| `splashes.txt` | ✅ | 与 `main` 分支内容一致 |

---

## 已知问题与待办

按优先级排列；处理时同步更新 `CHANGELOG.md` 与相关文档。

| 优先级 | 事项 | 说明与建议 |
|---|---|---|
| P1 | 确认 `splashes.txt` 2 条重复标语是否保留 | `Minecraft!` 与 `似曾相识！` 各出现 2 次。若无特殊用意，删除重复项并把所有文档中的「568 条」改为「566 条」 |
| P1 | 确认 `splashes.txt` 基线版本 | 当前 568 条对应哪个原版版本未记录。建议在 README / 本文件中标注「基于 Java 版 X.Y.Z 的标语列表」，方便后续跟随原版更新 |
| P2 | 清理行尾制表符，统一末尾换行策略 | 20 行行尾带制表符（行号 335、465–467、477、493–506、568）；两个文件末尾目前均无换行。若改为「以单个换行结尾」，需同步更新翻译规范、自检清单与校验脚本 |
| P2 | 终末之诗全文校对 | 对照英文原版逐段复核错译、漏译、语气与专有名词，建议双人交叉校对 |
| P2 | 增加自动化校验与 CI | 提供 `tools/check_texts.py`（编码、BOM、CRLF、`§` 代码、`PLAYERNAME`、重复行、行尾空白）并在 push / PR 时运行；也可用 `scripts/build_packs.py` 的包内哈希抽查代替部分检查 |
| P2 | 游戏出新版本时同步资源包 | Minecraft 发布新版本 → 查 [Wiki · Pack format](https://minecraft.wiki/w/Pack_format) → 在 `scripts/build_packs.py` 的 `PACK_FORMATS` 与 `docs/使用指南.md` 对照表各补一行 → 重新构建并补发 Release（或新增 Release） |
| P3 | 网易中国版适配调研 | 确认其目录结构、是否支持资源包覆盖 `texts`，再决定是否支持及如何写文档 |
| P3 | 英文 README / 英文摘要 | 便于海外玩家与贡献者了解项目（可选） |
| P3 | 发布自动化 | GitHub Actions：打 tag 时校验文本并自动创建 Release、上传附件 |
| P3 | 更新 GitHub 仓库简介与 topics | 仓库管理员权限才能修改。简介建议：`Minecraft Java 版终末之诗与闪烁标语简体中文汉化｜替换游戏文本文件即可使用，无需安装模组｜暂不支持基岩版`；topics 建议：`minecraft`、`java-edition`、`localization`、`chinese-simplified`、`resource-pack`、`end-poem`、`splash-texts`、`minecraft-translation` |
| P3 | 补充 Release 说明模板 | 统一每版发布说明的结构，减少遗漏 |

> 已在本轮文档重构与 v1.1.0 发布中完成：修正 README 错误链接与许可证名称、补充兼容性与多人说明、新增完整文档体系、新增 Issue / PR 模板、**修正 5 处 `pack_format` 数值错误**、**提供 23 个全版本现成资源包 zip（1.13 – 26.3）与构建脚本 `scripts/build_packs.py`**。

---

## 账号、权限与安全

- **仓库所有者**：GitHub 账号 `chalkyduke-dot`。接手时请在 Settings → Collaborators 中确认协作者权限，并收回不再需要的权限。
- **本轮推送身份**：使用协作者账号 `zzy89216-gif` 的 Token 推送。该账号拥有 `push` 权限，但没有 `admin` 权限，因此无法修改仓库简介与 topics（已列入待办）；如需修改，请由所有者账号操作。
- **Release / tag 权限**：发放新版需要仓库写权限；建议只授予可信维护者。
- **账号安全**：建议所有维护者开启两步验证（2FA）；不要多人共用同一个账号。
- **Token 安全**：本仓库不需要也不应该保存任何 GitHub Token。
  - 不要把 Token 写进 README、文档、脚本、Issue 或提交历史；
  - 若 Token 曾在聊天、日志、截图或公开渠道中出现过，请立即到 GitHub → Settings → Developer settings → Personal access tokens 撤销（Revoke）并重新生成；
  - 推送时使用 `git push` 前确认远端地址中不含 Token（`git remote -v` 检查，不要提交 `.git/config`）。
- **敏感信息**：`end.txt` / `splashes.txt` 不得加入个人信息、政治敏感内容或他人版权文本；标语内容需符合社区规范。
- **备份**：仓库本身即备份；发布物（Release 附件）与 tag 不要随意删除。

---

## 排障速查

| 症状 | 常见原因 | 处理 |
|---|---|---|
| 替换后游戏内没变化 | 资源包未启用、放错目录、zip 多套了一层文件夹 | 检查「选项 → 资源包」是否启用；确认压缩包根目录直接是 `assets/` 与 `pack.mcmeta` |
| 闪烁标语仍是英文 | 只替换了 `end.txt`，或资源包未覆盖 `splashes.txt` | 确认两个文件都在 `assets/minecraft/texts/` 下 |
| 文字乱码 | 保存成了 GBK / UTF-8 with BOM / CRLF | 用编辑器另存为 UTF-8 无 BOM、LF |
| 资源包显示「不兼容」 | `pack_format` 与游戏版本不符 | 优先从 Releases 换对应游戏版本的现成 zip；自己组包的按 [Minecraft Wiki](https://minecraft.wiki/w/Pack_format) 修改 `pack_format` |
| 游戏升级后失效 | 升级覆盖了版本 jar 内的文本 | 资源包方式重新启用；jar 方式重新替换 |
| 多人服务器只有自己看到中文 | 文本是客户端资源 | 每位玩家各自安装，或服主用服务器资源包下发 |
| `§` 代码直接显示出来 | 资源包/替换的文件未被正确读取，或用了错误的文本 | 核对文件路径与编码，确认没有把 `§` 转义成 `&` |
| 终末之诗不显示中文 | 使用的存档没有击败末影龙，或未替换成功 | 用资源包方式验证；进末地击杀末影龙后查看 |

> 玩家向的完整 FAQ 见[常见问题](docs/常见问题.md)；安装步骤见[使用指南](docs/使用指南.md)。

---

## 文档维护约定

| 发生变化 | 必须同步更新 |
|---|---|
| 修改 `end.txt` / `splashes.txt` | `CHANGELOG.md`；若统计数字变化，同步 `README.md`、本文件 |
| 新增/调整安装方式 | `docs/使用指南.md`、`README.md` 快速开始、`docs/常见问题.md` |
| 新版本发布 | `CHANGELOG.md` 新版本段落、`README.md` 下载入口、本文件「现状」 |
| 联系方式变化 | `README.md`、`docs/贡献指南.md`、本文件 |
| 许可证变化（不建议） | `LICENSE`、`README.md`、`docs/贡献指南.md`、`CHANGELOG.md` |
| 新增 / 删除章节 | 更新该文档的「目录」与相关交叉链接；涉及入口变化时同步 `README.md` 的文档索引 |
| 仓库改名 / 转移 | README 徽章与链接、CHANGELOG、docs 内所有绝对 URL、本文件 |

写作规范：中文全角标点、代码块标注语言、不写占位符与本地路径。跨文档链接用相对路径；**文档内的章节跳转（目录）用完整 GitHub URL**（如 `https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目简介`），否则 GitHub 手机 App 内点击不会跳转。新增章节或改动标题时，必须同步更新目录里的链接与锚点。

---

## 交接清单

- [ ] 已阅读 `README.md`、`CHANGELOG.md`、`HANDOFF.md` 与 `docs/` 下全部文档。
- [ ] 已确认自己拥有仓库写权限，并了解 Release / tag 操作流程。
- [ ] 已确认原维护者的联系方式可用，QQ 群与邮箱仍由本人管理。
- [ ] 已核对 `end.txt` / `splashes.txt` 的编码、行数、`§` 代码与 `PLAYERNAME` 占位符。
- [ ] 已用资源包方式在至少一个 Java 版客户端实测生效。
- [ ] 已确认 `splashes.txt` 基线版本，并记录到本文件。
- [ ] 已决定是否保留 2 条重复标语，并同步统计数字。
- [ ] 已确认 GitHub Token 未出现在仓库历史与文档中；如曾泄露已撤销。
- [ ] 已阅读「已知问题与待办」，并认领下一步要处理的事项。
- [ ] 已了解发布流程，能独立完成一次 tag + Release。

---

## 变更记录

| 日期 | 变更 |
|---|---|
| 2026-11-28 | 创建交接文档；整理仓库结构、文本规格、维护与发布流程、已知问题与待办、权限安全、排障速查与交接清单 |
| 2026-11-28 | v1.1.0：新增 `scripts/build_packs.py` 与 23 个全版本资源包（1.13 – 26.3）；修正 5 处 `pack_format` 数值错误；发布流程补充构建与抽查步骤；「提供资源包 zip」待办已完成 |
