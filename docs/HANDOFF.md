# 交接文档

> 面向接手本项目的维护者：读完本文可独立完成文本维护、校对、发布与排查。
> 最后更新：2026-12-13 ｜ 对应版本：1.1.1（tag `v1.1.1`）

## 目录

- [速览](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#速览)
- [项目边界](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#项目边界)
- [文本规格（硬性底线）](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#文本规格硬性底线)
- [维护流程](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#维护流程)
- [发布流程](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#发布流程)
- [官网（GitHub Pages）](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#官网github-pages)
- [已知问题与待办](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#已知问题与待办)
- [账号与安全](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#账号与安全)
- [排障速查](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#排障速查)
- [文档维护约定与交接清单](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#文档维护约定与交接清单)

---

## 速览

| 项目 | 内容 |
| --- | --- |
| 项目 | 终末之诗及闪烁标语汉化（Minecraft **Java 版**，`end.txt` + `splashes.txt` 的简体中文版） |
| 仓库 | <https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization>，分支 `main`，许可证 **AGPL-3.0**（以 `LICENSE` 为准） |
| 当前发布 | tag `v1.1.1` / Release「汉化 v1.1.1」：23 个全版本资源包 zip（1.13 – 26.3）+ `end.txt`、`splashes.txt` |
| 官网 | 主站 <https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/> ｜ 国内镜像 <https://epsl.pages.dev/>（源码在 `site/`，详见[官网](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#官网github-pages)） |
| 维护者 | ChalkyDuke（原作者 & 核心开发：翻译）、zzy89216-gif（核心开发：文档、构建与发布） |
| 反馈渠道 | Issues、QQ 群 1067323965、QQ 366417957、chalkyduke@outlook.com |
| 工具 | `git`、支持 UTF-8 无 BOM / LF 的编辑器、`python3`（构建脚本与校验只用标准库）、Java 客户端（实测） |

仓库结构：根目录只有 `README.md`（主页）、`README.en.md` / `README.ja.md`（英文 / 日语版）、`LICENSE`、`.gitignore`；`texts/` 两个汉化文本；`docs/` 六份文档（使用指南、常见问题、翻译规范、贡献指南、更新日志、本文件）；`site/` 官网静态站；`.github/` Issue 与 PR 模板；`scripts/build_packs.py` 资源包构建脚本、`scripts/build_pages.py` 官网子页面生成脚本、`tools/check_texts.py` 文本校验脚本（CI 共用，勿引入编译/依赖等构建系统）。

## 项目边界

- 是：两份纯文本汉化文件及其文档与发布流程；Java 版单人 / 多人客户端可用，无需模组加载器。
- 不是：模组（不注入代码，不依赖 Forge / Fabric）；基岩版（其用 `splashes.json`，格式完全不同）；任何游戏本体资源或破解内容；Mojang / Microsoft 官方项目（文档与发布须保留免责声明）。

## 文本规格（硬性底线）

修改后必须逐项核对（玩家向说明见 [翻译规范](翻译规范.md)）：

| 文件 | 规格 |
| --- | --- |
| 两者共同 | 游戏内路径 `assets/minecraft/texts/`；UTF-8 **无 BOM**；LF 换行；末尾**无**换行（与基线一致，勿追加空行）；不加入不可见字符；不手动折行（游戏自动折行） |
| `end.txt` | 151 行 = 76 行正文（行首 `§2` / `§3` 区分说话人）+ 72 行单空格分隔行 + 3 行空行（14 / 30 / 38）；`PLAYERNAME` 3 处（第 3 / 67 / 79 行），禁止翻译、增删或改写；最长行 148 字符（第 103 行），改后勿超过 |
| `splashes.txt` | 566 行，一行一条，**不能有空行**；新增 ≤ 32 字符（建议 20 内）；彩蛋「第552个闪烁标语!」在第 552 行、「恭喜你，看到了最后一条闪烁标语!」在第 566 行（末行），勿移动 |

统计数字（76 行、566 条等）变化时，同步更新 `README.md`、`CHANGELOG.md`、`tools/check_texts.py` 基线常量与本文件。

## 维护流程

`git pull` 取基线 → 只改两个文本（及需同步的文档）→ 按[翻译规范 · 自检清单](翻译规范.md#自检清单与校验)自检 → 一次提交一类改动（`fix(文本): …` / `feat(标语): …` / `docs: …`）→ Java 客户端实测 → 发布。

> 若同步原版新标语，先确认原版对应版本的 `splashes.txt` 内容（基线版本待确认，见待办）。校对终末之诗建议对照英文原版逐段比对，并找第二位母语者/资深玩家复核。

## 发布流程

**编译全部用云端编译**：校验、构建、发布一律交给 GitHub Actions 云端流水线跑（见第 7 步），本地无需搭建任何构建环境；下述第 4 – 5 步仅作云端不可用时的手动兜底。

**现状**：首个发布为 tag `汉化`（「汉化文件下载」，2026-11-28，附件 `end.txt` / `splashes.txt`）——该 tag 不符合语义化版本，**保留勿动**，且指向 `4e134b3`（不含文本文件，附件手动上传），其源码包不含文本，下载请用 Release 附件或 `main`。当前最新为 `v1.1.1`（tag 指向含全部内容的提交）。

**步骤**：

1. 内容过自检 + 实测；
2. 更新 `CHANGELOG.md`（「未发布」整理为新版本段，写日期与新增 / 变更 / 修复 / 已知问题）；
3. 提交并推送 `main`；打 tag 并推送（`git tag -a vX.Y.Z -m "..." && git push origin vX.Y.Z`），**tag 必须指向包含内容文件的提交**；
4. 构建：`python3 scripts/build_packs.py vX.Y.Z` → `dist/` 生成 23 个 zip（包内 description 带版本号）。游戏出新版本时，先按 [Wiki · Pack format](https://minecraft.wiki/w/Pack_format) 在脚本 `PACK_FORMATS` 与使用指南对照表各补一行再构建；
5. 创建 Release：选 tag → 标题 `汉化 vX.Y.Z` → 说明从 CHANGELOG 复制 → 上传 `dist/` 全部 zip + 两个文本（共 25 个）→ 发布；
6. 发布后核对：`releases/latest` 可下载、tag 与 CHANGELOG 版本一致、抽查 1 个 zip（根目录结构、`pack_format`、两个文本与源文件哈希一致）；
7. GitHub Actions 已在 push / PR 时运行 `tools/check_texts.py` 校验 + 构建；打 `v*` tag 时自动构建并发布 Release（标题「汉化 vX.Y.Z」，附件为全部 zip + 两个文本）。另有 `code-review.yml`（代码审核：ruff + compileall + 代码卫生 + 基线自检）与 `docs-review.yml`（文档审核：markdownlint + 链接巡检，每周一全量跑一次）两条流水线。

**发布物约定**：每个 `pack_format` 区间一个 `end-splash-cn-<版本区间>.zip`（含 `pack.mcmeta` 与两个文本，当前 23 个）+ `end.txt` + `splashes.txt`，文本必须与 `main` 一致。

> **每次发布必须同步官网**：Release 的版本号、资源包数量、文本统计数字（诗行数 / 标语条数）一变，`site/` 里对应的地方必须一起改并推送，否则官网展示的仍是旧数据（下载链接会 404）。清单见[官网 · 每次更新必做的同步](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#每次更新必做的同步)。

## 官网（GitHub Pages）

| 项目 | 内容 |
| --- | --- |
| 主站 | <https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/>（GitHub Pages，主入口） |
| 国内镜像 | <https://epsl.pages.dev/>（Cloudflare Pages，国内访问更快，内容与主站同源） |
| 源码 | `site/`（纯静态：`index.html`、`poem.html`、`splashes.html`、`download.html` + `css/` + `js/` + `assets/`） |
| 部署 | `.github/workflows/website.yml`，push 到 `main` 且改动命中 `site/**`、`scripts/build_pages.py` 或该 workflow 时，**两条站点同时自动发布**（Pages 主站 + Cloudflare 镜像） |
| 镜像凭据 | 仓库 Secrets：`CLOUDFLARE_API_TOKEN`、`CLOUDFLARE_ACCOUNT_ID`；项目名可用仓库变量 `CF_PAGES_PROJECT` 覆盖，默认 `epsl`。未配置时镜像任务自动跳过，主站照常发布 |
| 镜像工作流 | Cloudflare 会把 `/poem.html` 重定向到干净路径 `/poem`；站内链接按当前域名自动改写（主站↔镜像互跳，保持同一页面） |
| 页面结构 | 首页（Hero + 分页引导 + 标语预览 + 诗节选 + 特性）/ 终末之诗全文 / 闪烁标语全列表（含搜索）/ 下载安装（含兼容性、参与渠道） |
| 生成脚本 | `scripts/build_pages.py`：把三个子页面（诗 / 标语 / 下载）从母版生成，页头页脚共用一套模板。**改子页面结构要改脚本再跑，不要手改生成出的 HTML** |

**本地预览**：`cd site && python3 -m http.server 8000`，浏览器打开 <http://127.0.0.1:8000/>。站点无构建步骤，改完刷新即可。

**技术约定**（改动官网时遵守）：

- 数据来源：`site/js/data.js` 由 `texts/end.txt` 与 `texts/splashes.txt` 生成（诗句与全部 566 条标语内嵌），**文本改动后需重新生成**，否则官网内容与资源包不一致。
- 版本号在所有下载入口写死：`site/js/main.js` 的下载清单 `base` 常量（`releases/download/v1.1.1/`）与 `site/download.html` 的「最新 release」文案，发新版必须同步。
- 页面靠 `body[data-page]` 区分，导航高亮、标语行数、诗节选长度都据此判断。
- 入场动画有兜底（默认可见 + 几何位置补判），**不要再用 `opacity:0` 隐藏正文**，避免手机上出现空白。
- 改完务必在 390px（手机）与 1280px（桌面）两个宽度下各看一眼：无横向滚动、无空白区块、`.poem-line` 与 `.reveal` 全部可见。

### 每次更新必做的同步

文本或发布有任何更新时，逐项打勾后再推送：

- [ ] `site/js/data.js` 重新生成（诗句 / 标语有改动时必做）
- [ ] 统计数字：首页 Hero 的「151 行 / 566 条」、标语页标题的「566 条」、`splashes.html` 的「共 566 条」
- [ ] 版本号：`site/js/main.js` 下载 `base` 里的 `vX.Y.Z`、`download.html` 的「最新 release vX.Y.Z」
- [ ] 下载清单：`scripts/build_packs.py` 的 `PACK_FORMATS` 新增区间后，同步 `main.js` 的 `packs` 数组与 `download.html` 的数量文案
- [ ] 公告：`#notice` 的内容（游戏新版本、暂不更新说明等）随公告变化
- [ ] 兼容性表：`download.html` 的版本区间随支持范围更新
- [ ] 推送 `main` 后确认 Website 工作流的 `build` / `deploy` / `mirror` 三个任务都成功
- [ ] 两个站点都核对到更新：主站（GitHub Pages）与镜像（<https://epsl.pages.dev/>），内容必须一致

## 已知问题与待办

处理时同步更新 `CHANGELOG.md` 与相关文档。

| 优先级 | 事项 | 说明 |
| --- | --- | --- |
| P1 | 确认 `splashes.txt` 基线版本 | 566 条对应哪个原版版本未记录，确认后在 README / 本文件标注 |
| P2 | 终末之诗全文校对 | 对照英文原版逐段复核，双人交叉校对 |
| P2 | 游戏新版本时同步资源包 | 查 Wiki → 脚本与使用指南各补一行 → 重新构建补发 Release |
| P3 | 网易版适配调研 | 目录结构未知，未验证；有需求时再开 |

> v1.1.0 已完成：文档体系重构、Issue / PR 模板、**修正 5 处 `pack_format` 数值错误**、**23 个全版本资源包与 `scripts/build_packs.py`**。
> v1.1.1 已完成：清理 2 条重复标语（568→566）与 20 行行尾 Tab；新增 `tools/check_texts.py` 并接入 CI（push / PR 自动校验）；CI zip 数改由 `PACK_FORMATS` 推导；仓库简介与 topics 更新；Issue 模板死链修正。

## 账号与安全

- 仓库所有者 `chalkyduke-dot`；接手时在 Collaborators 确认权限并收回不需要的。推送用的协作者账号只有 push 没有 admin，仓库简介 / topics 需所有者操作。
- 建议所有维护者开 2FA，不共用账号；Release / tag 权限只授可信维护者。
- **Token 安全**：仓库与文档不保存任何 Token；Token 曾在聊天 / 日志 / 截图出现过的立即撤销重发；`git remote -v` 确认远端地址不含 Token。
- **Cloudflare 凭据**（镜像站用）：只保存在仓库 Secrets 的 `CLOUDFLARE_API_TOKEN` 与 `CLOUDFLARE_ACCOUNT_ID`，不进代码与文档。Token 权限只需 `Cloudflare Pages: Edit`；曾外泄立即到 Cloudflare Dashboard 撤销重发并更新 Secret。Cloudflare 账号属 `Chalkyduke2@gmail.com`（Account ID `6bcc3a79…`），接手时由所有者转移。
- 文本不得加入个人信息、政治敏感内容或他人版权文本。仓库本身即备份，Release 附件与 tag 不要随意删除。

## 排障速查

| 症状 | 处理 |
| --- | --- |
| 替换后没变化 | 资源包是否启用；zip 根目录是否直接是 `pack.mcmeta` 与 `assets/` |
| 标语仍英文 | 两个文件是否都在 `assets/minecraft/texts/` 下 |
| 乱码 | 另存为 UTF-8 无 BOM、LF |
| 资源包「不兼容」 | 优先换 Releases 对应版本现成 zip；自己组包的按 [Wiki](https://minecraft.wiki/w/Pack_format) 改 `pack_format` |
| 升级后失效 | 资源包重新下载/启用；jar 方式重新替换 |
| 多人服务器只有自己看到 | 每人各自安装，或服主下发服务器资源包 |
| `§` 代码直接显示 | 核对路径与编码，确认没把 `§` 转义成 `&` |
| 终末之诗不显示中文 | 存档是否击败过末影龙；是否替换成功 |
| 官网镜像站打不开或内容旧 | 看 Website 工作流的 `mirror` 任务是否成功；未配置 Cloudflare Secrets 时该任务会跳过，只更新主站 |
| 镜像站子页面被重定向到 `/poem` | Cloudflare Pages 默认行为，页面内容不变，属正常现象 |

玩家向完整 FAQ 见[常见问题](常见问题.md)，安装步骤见[使用指南](使用指南.md)。

## 文档维护约定与交接清单

**同步规则**：改文本 → `CHANGELOG.md`（数字变化时加 `README.md` 与本文件）**+ 官网 `site/`**（见[每次更新必做的同步](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/docs/HANDOFF.md#每次更新必做的同步)）；改安装方式 → 使用指南 + README 快速开始 + 常见问题 + 官网下载页；发新版 → CHANGELOG + README 下载入口 + 本文件速览 **+ 官网版本号与下载清单**；改标题 / 章节 → 同步该文档目录与交叉链接。

> **硬规矩**：任何一次内容更新（文本、统计数字、版本号、资源包、公告），**必须同步更新官网并推送**。官网是玩家第一眼看到的入口，和资源包不同步会直接导致下载 404 或展示过期数据。

**写作规范**：中文全角标点、代码块标注语言、不写占位符与本地路径；跨文档用相对路径；**文档内目录跳转必须用完整 GitHub URL**（手机 App 不认页内锚点），改标题时同步目录链接。

**交接清单**：

- [ ] 已读全部文档并确认拥有仓库写权限、了解 tag + Release 流程
- [ ] 已核对两份文本的编码 / 行数 / `§` / `PLAYERNAME`
- [ ] 已在至少一个 Java 版客户端用资源包方式实测生效
- [ ] 已确认官网站点可访问，且 `site/` 的版本号、下载清单、统计数字与当前 Release 一致
- [ ] 已确认 `splashes.txt` 基线版本并记录到本文件
- [ ] 已决定是否保留 2 条重复标语并同步统计数字
- [ ] 已确认 Token 未出现在仓库历史与文档中（如泄露已撤销）
- [ ] 已认领「已知问题与待办」中的下一步

**变更记录**：2026-11-28 创建；v1.1.0 补构建脚本、资源包与发布抽查步骤、修正 pack_format；2026-11-28 全文精简；v1.1.1 更新当前发布与仓库结构（README 三语、`tools/`），清理重复标语与行尾 Tab 待办，接入 CI 校验；2026-12-13 新增官网（`site/` + GitHub Pages），补充「每次更新必须同步官网」的硬规矩与同步清单。
