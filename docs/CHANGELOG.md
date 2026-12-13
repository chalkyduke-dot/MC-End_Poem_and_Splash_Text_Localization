# 更新日志

本文件记录「终末之诗及闪烁标语汉化」项目的所有重要变更。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循[语义化版本](https://semver.org/lang/zh-CN/)。

> 版本约定：项目首个发布使用中文 tag `汉化`（Release「汉化文件下载」）。自本次文档重构起，后续发布建议使用 `vX.Y.Z` 形式的语义化 tag，发布规则见[交接文档](HANDOFF.md#发布流程)。

## 版本对照

| 版本 | 日期 | Tag / Release | 发布内容 |
| --- | --- | --- | --- |
| 1.1.1 | 2026-11-29 | `v1.1.1` / 汉化 v1.1.1 | 23 个全版本资源包 zip（1.13 – 26.3）、`end.txt`、`splashes.txt`（清理重复与行尾空白后） |
| 1.0-日本語版 | 2026-11-29 | [`日本語-1.0.0`](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/tag/%E6%97%A5%E6%9C%AC%E8%AA%9E-1.0.0) / splashes_and_end-日本語 | AI 翻译的日语文本文件压缩包（预发布，资源包暂不发布） |
| 1.1.0 | 2026-11-28 | `v1.1.0` / 汉化 v1.1.0 | 23 个全版本资源包 zip（1.13 – 26.3）、`end.txt`、`splashes.txt` |
| 1.0.0 | 2026-11-28 | [`汉化`](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/tag/%E6%B1%89%E5%8C%96) / 汉化文件下载 | `end.txt`、`splashes.txt` |

---

## 未发布

### 新增

- **项目官网**：<https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/>（GitHub Pages 免费托管，源码在 `site/`）。末地虚空主题，分四页：首页引导、终末之诗全文（双色说话人 + 故障乱码效果，可填玩家名）、566 条标语全列表（含搜索）、下载安装（23 个资源包按版本直达 + 兼容性）。
- `.github/workflows/website.yml`：推送 `site/` 自动构建发布到 GitHub Pages。
- `scripts/build_pages.py`：官网子页面生成脚本（页头页脚共用模板）。
- **国内镜像站**：<https://epsl.pages.dev/>（Cloudflare Pages）。与主站同源，国内访问更快；同一工作流在 push 时自动同步部署，导航栏可一键在主站与镜像之间切换并保持当前页面。

### 变更

- 三语 README、使用指南、常见问题、贡献指南均加入官网入口与说明。
- **交接文档新增「每次更新必须同步官网」硬规矩与同步清单**：文本、统计数字、版本号、资源包清单、公告任一项变化，都必须同步更新 `site/` 并推送，否则官网下载链接会 404 或展示过期数据。

---

## 1.1.1 - 2026-11-29

清理与校验强化：文本达到「无重复、无行尾空白」，CI 接入可复用的自检脚本。

### 变更

- **清理 `splashes.txt` 重复标语**：删除第 564 行 `Minecraft!` 与第 265 行 `似曾相识！`（各保留首次出现），总条数 568 → 566；彩蛋行随之前移，「第553个闪烁标语!」改为「第552个闪烁标语!」（第 552 行），末行「恭喜你，看到了最后一条闪烁标语!」现位于第 566 行。
- **清理 `splashes.txt` 行尾空白**：20 行行尾 Tab（原 335、465–467、477、493–506、568 行）全部去除，游戏内表现不变。
- 各文档统计数字与行号引用同步更新（三语 README、使用指南、常见问题、翻译规范、交接文档）。

### 新增

- **`tools/check_texts.py` 自检脚本**：仓库内置，提交前与 CI 共用；检查 BOM / CRLF / 行尾空白 / Tab / 不可见字符 / 行数构成 / `PLAYERNAME` / `§f§k§a§b` 完整 / 重复行 / 最长行 / 彩蛋位置。

### 修复

- CI 校验改用 `tools/check_texts.py`（原先校验逻辑内联在 workflow 里）；zip 数量预期改由脚本 `PACK_FORMATS` 推导，不再硬编码 23；非 tag 构建的版本号改由 `GITHUB_REF` 推导（原先写死 `1.1.0`）。
- `docs/CHANGELOG.md` 日语版条目的 Releases 链接指向不存在的仓库 `chalkyduke-dot/Minecraft-`，修正为本仓库。
- Issue 模板 `config.yml`「更新日志」链接指向 `main/CHANGELOG.md`（文件已移入 `docs/`），修正为 `main/docs/CHANGELOG.md`。
- `.gitignore` 由 Java 模板替换为贴合本仓库的规则（`dist/`、Python、编辑器杂项）。
- 仓库简介精简、补充 topics；日语预发布 Release 标记为 prerelease 以免抢占 `releases/latest`。

---

## 1.0-日语翻译 - 2026-11-29

首个日语翻译版本（预发布）：文档体系重构完成，资源包暂不提供。

### 新增

- **全日语翻译文件**：文本文件的大部分语言已翻译为日本语，已在[Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases)以 tag `日本語-1.0.0` 发布此版本，注：由于使用AI翻译，可能不准确。
- **日语自述翻译文件**：添加了日本语的自述文件，可在自述文件最上方切换。

### 变更

- **全文档扩容**：新增`README`的`en`和`ja`的翻译文件，`README`扩充至三个，此更新只对文本进行翻译，其他格式保持不变。
- **全文档精简**：六份文档整体瘦身（README、使用指南、常见问题、翻译规范、贡献指南、交接文档），合并重复段落与冗余表格，删除已无必要的过程性描述；链接、锚点、事实数字逐项复核不变。
- **仓库结构整理**：两个汉化文本移入 `texts/`（`texts/end.txt`、`texts/splashes.txt`）；根目录的 `CHANGELOG.md`、`HANDOFF.md` 并入 `docs/`。
- 明确维护者分工：ChalkyDuke（原作者 & 核心开发，负责翻译）、zzy89216-gif（核心开发，负责文档、资源包构建与发布流程）。
- **README 徽章修正**：顶部四个徽章的链接由页内锚点（App 内可能跳不动）改为完整 URL——前两个指向仓库首页，License 指向 `LICENSE` 文件，Download 直达 Releases。
- **Releases**：新增 `Splashes_and_end-日本语` 栏目（预发布），用于存放日语翻译文件。

---

## 1.1.0 - 2026-11-28

首个语义化版本发布：文档体系重构完成，并补齐全版本现成资源包。

### 新增

- **全版本现成资源包**：Releases 提供 23 个资源包 zip（`end-splash-cn-<版本区间>.zip`），按 `pack_format` 分好版本，覆盖 Java 版 1.13 – 26.3，下载对应版本直接导入 `.minecraft/resourcepacks/` 即可，无需自己组包。
- 新增 `scripts/build_packs.py`：资源包构建脚本，按内置 `pack_format` 对照表生成全部版本 zip，发布时复用，保证包与文本内容一致。
- 新增 `docs/使用指南.md`：资源包与替换 jar 两种安装方式的完整步骤、多人服务器资源包下发、还原方法。
- 新增 `docs/常见问题.md`：安装不生效、乱码、资源包冲突、版本兼容、下载与更新等常见问题。
- 新增 `docs/翻译规范.md`：文件格式硬性要求、`§` 颜色代码说明、官方术语表、自检清单与提交流程。
- 新增 `docs/贡献指南.md`：反馈渠道、Issue / PR 流程、审核标准、版权与行为准则。
- 新增 `CHANGELOG.md`（本文件）与 `HANDOFF.md`（维护者交接文档）。
- 新增 GitHub Issue 模板与 Pull Request 模板，规范问题反馈与贡献流程。

### 变更

- 重写 `README.md`：补充项目简介、效果预览、项目特点、文件一览、快速开始、兼容性表格、文档索引、免责声明，并加入 powered by dsh 标识。
- 调整 `README.md` 结构：把「文档索引」前移到简介之后，目录改为列表式完整链接（兼容 GitHub 手机 App 的锚点限制），并补充手机端浏览提示。
- 给 `HANDOFF.md` 与 `docs/` 下四份文档的目录统一补全章节跳转链接，并改为完整 GitHub URL（兼容手机 App 内点击跳转）。
- README 增加「第一次使用」引导，串联「文件一览 → 快速开始 → 使用指南 / 常见问题」。
- 明确本项目许可证为 **AGPL-3.0**，并修正 README 中误写的 GPL-3.0 徽章与链接。

### 修复

- 修正 README 中指向错误仓库（`chalkyduke-dot/Minecraft-`）的 Releases 链接，改为本仓库的正确地址。
- 修正 README 中指向失效的许可证链接锚点，改为指向仓库根目录的 `LICENSE` 文件。
- 补充此前缺失的基岩版、网易中国版兼容性说明与多人游戏使用说明。
- **修正 `pack_format` 数值错误**：README 示例与使用指南对照表共 5 处数值有误（1.20.3–1.20.4 应为 26、1.20.5–1.20.6 应为 41、1.21–1.21.1 应为 48、1.21.2–1.21.3 应为 57、1.21.4 应为 61），已按 [Minecraft Wiki · Pack format](https://minecraft.wiki/w/Pack_format) 全部修正，对照表扩展为 1.13 – 26.3 完整覆盖。

---

## 1.0.0 - 2026-11-28

首个公开发布，对应 tag [`汉化`](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/tag/%E6%B1%89%E5%8C%96)（Release「汉化文件下载」）。

### 新增

- `end.txt`：终末之诗完整简体中文译本，共 151 行（76 行正文），保留原版两位说话人的 `§2` / `§3` 配色与 `§f§k§a§b` 故障特效，保留 `PLAYERNAME` 占位符 3 处。
- `splashes.txt`：568 条闪烁标语简体中文版，基于原版主菜单标语汉化，并加入中文梗与彩蛋。
- `LICENSE`：GNU Affero General Public License v3.0（AGPL-3.0）。
- `README.md`：项目简介、维护成员、社区反馈与许可证说明。
- GitHub Release「汉化文件下载」，附件为 `end.txt` 与 `splashes.txt`。

### 已知问题

- `splashes.txt` 中有 2 条重复标语（`Minecraft!`、`似曾相识！`），是否有意保留待确认。
- `splashes.txt` 有 20 行行尾带多余制表符（Tab），行号见交接文档；清理前需确认不影响彩蛋行。
- 两个文本文件末尾均无换行符，不影响游戏内生效，但不利于后续 diff 与自动化校验。
- 尚未提供可直接导入的资源包 zip，也没有自动化校验脚本与 CI。
- 尚未确认 `splashes.txt` 对应的原版基线版本，后续更新原版标语时需先核对。
- 首个 Release 的 tag `汉化` 指向 `4e134b3`，该提交尚未包含 `end.txt` / `splashes.txt`（文件在同日 `d4e2b5a` 才入库），Release 附件为手动上传；下载请使用 Release 附件或 `main` 分支，源码压缩包不含文本文件。

> 以上问题的处理计划与优先级见[交接文档 · 已知问题与待办](HANDOFF.md#已知问题与待办)。

---

## 历史提交（关键节点）

| 提交 | 日期（+08:00） | 说明 |
| --- | --- | --- |
| `839d9ce` | 2026-11-28 10:11 | Initial commit：添加 `LICENSE`、`README.md`、`.gitignore` |
| `4e134b3` | 10:15 | 更新 README，修正项目名（终末之石 → 终末之诗）；同日创建 tag `汉化` 并发布首个 Release「汉化文件下载」（附件由本地文件手动上传，该提交本身尚未包含文本文件） |
| `d4e2b5a` | 10:28 | Add files via upload：`end.txt` 与 `splashes.txt` 首次进入仓库 |
| `1a64a62`…`97a53ac` | 11:12–11:48 | README 文案多轮迭代（11 次提交） |
| `586337d` | 11:50 | 重写 README：徽章、项目简介、维护成员、反馈渠道与许可证说明 |
| `ad34c3d` | 12:13 | 文档体系重构：重写 README，新增 `docs/` 四份文档、`CHANGELOG.md`、`HANDOFF.md` 与 GitHub 模板 |
| `13d8f0d` | 12:13 | 在更新日志中记录本次文档重构提交 |

---

## 链接

- Releases：<https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases>
- Issues：<https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues>
- 仓库：<https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization>
