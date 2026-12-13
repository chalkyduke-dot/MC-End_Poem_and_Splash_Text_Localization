#!/usr/bin/env python3
"""生成 site/ 下的子页面（诗 / 标语 / 下载），共用同一套页头与页脚。

用法：python3 scripts/build_pages.py
产物：site/poem.html、site/splashes.html、site/download.html
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
REPO = "https://github.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization"
RAW = "https://raw.githubusercontent.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization/main/texts"
PAGES_BASE = "https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization"
MIRROR = "https://epsl.pages.dev/"

NAV_ITEMS = [
    ("index.html", "home", "首页"),
    ("poem.html", "poem", "终末之诗"),
    ("splashes.html", "splashes", "闪烁标语"),
    ("download.html", "download", "下载安装"),
]

END_LOGO = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="3" width="16" '
    'height="18" rx="2" fill="#0b0b12" stroke="#7c5cd6" stroke-width="1.4"/>'
    '<rect x="7.5" y="8" width="4" height="1.8" fill="#c084fc"/>'
    '<rect x="12.5" y="8" width="4" height="1.8" fill="#c084fc"/></svg>'
)
GH_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 '
    "0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-"
    "2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 "
    "1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-"
    ".08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 "
    "2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95."
    '29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8'
    'c0-4.42-3.58-8-8-8Z"/></svg>'
)
END_DOWNLOAD_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 1a.75.75 0 0 1 '
    ".75.75v6.69l2.22-2.22a.75.75 0 1 1 1.06 1.06l-3.5 3.5a.75.75 0 0 1-1.06 0l-3.5-3.5a.75.75 "
    "0 1 1 1.06-1.06l2.22 2.22V1.75A.75.75 0 0 1 8 1Zm-5 9.5a.75.75 0 0 1 1.5 0v1.5c0 1.1.9 2 2 "
    "2h5c1.1 0 2-.9 2-2v-1.5a.75.75 0 0 1 1.5 0v1.5A3.5 3.5 0 0 1 11.5 17h-7A3.5 3.5 0 0 1 1 "
    '14v-1.5a.75.75 0 0 1 .75-.75Z"/></svg>'
)


def head(slug: str, title: str, desc: str) -> str:
    canonical = f"{PAGES_BASE}/{'' if slug == 'index' else slug + '.html'}"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"/>
<title>{title}</title>
<meta name="description" content="{desc}"/>
<meta name="keywords" content="终末之诗,闪烁标语,汉化,Minecraft,MC,资源包,End Poem,Splashes,简体中文"/>
<meta property="og:title" content="{title}"/>
<meta property="og:description" content="{desc}"/>
<meta property="og:type" content="website"/>
<meta property="og:image" content="{PAGES_BASE}/assets/og-image.png"/>
<meta name="theme-color" content="#0a0714"/>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"/>
<link rel="canonical" href="{canonical}"/>
<link rel="sitemap" type="application/xml" href="sitemap.xml"/>
<link rel="stylesheet" href="css/style.css"/>
</head>
<body data-page="{slug}">
<div id="scrollbar" aria-hidden="true"></div>
<canvas id="stars" aria-hidden="true"></canvas>
<div id="cursor-glow" aria-hidden="true"></div>
"""


def nav_and_notice() -> str:
    links = "\n".join(
        f'    <a href="{href}" data-nav="{key}">{label}</a>' for href, key, label in NAV_ITEMS
    )
    return f"""<div class="page-nav-wrap">
<div class="notice" id="notice">
  <span class="notice-dot" aria-hidden="true"></span>
  <span class="notice-text">公告 12.9：Java 版 26.4 已发布，但未加入新闪烁标语，可直接使用 26.3 资源包，若提示版本不兼容，直接启用即可。</span>
  <button class="notice-close" id="notice-close" aria-label="关闭公告">×</button>
</div>
<header class="nav" id="nav">
  <a class="nav-logo" href="index.html" aria-label="返回首页">
    {END_LOGO}
    <span>终末之诗<span class="nav-logo-sub">汉化</span></span>
  </a>
  <nav class="nav-links" id="nav-links">
{links}
    <a class="nav-mirror" id="nav-mirror" href="{MIRROR}" title="切换到国内镜像站"></a>
    <a class="nav-gh" href="{REPO}" target="_blank" rel="noopener">
      {GH_ICON}
      GitHub
    </a>
  </nav>
  <button class="nav-burger" id="nav-burger" aria-label="菜单"><span></span><span></span><span></span></button>
</header>
</div>
"""


def footer() -> str:
    return """<footer class="footer">
  <div class="footer-inner">
    <p class="footer-line"><b>终末之诗及闪烁标语汉化</b> · AGPL-3.0 · 非官方社区项目，与 Mojang Studios、Microsoft 无关。Minecraft 是 Mojang Studios 的商标。</p>
    <p class="footer-line footer-dim">终末之诗原文由 Mojang Studios 创作。文档由 DeepSeek Harness 协助整理。</p>
    <p class="footer-line footer-dim"><a href="index.html">首页</a> · <a href="poem.html">终末之诗</a> · <a href="splashes.html">闪烁标语</a> · <a href="download.html">下载安装</a></p>
  </div>
</footer>

<script src="js/data.js"></script>
<script src="js/main.js"></script>
</body>
</html>
"""


def page(slug: str, title: str, desc: str, body: str) -> str:
    return head(slug, title, desc) + nav_and_notice() + body + footer()


# ---------------- 终末之诗 ----------------
POEM_BODY = """<main>
  <section class="page-head">
    <div class="page-head-inner">
      <p class="page-kicker">THE END POEM</p>
      <h1 class="page-title">终末之诗</h1>
      <p class="page-sub">击败末影龙后，屏幕中会缓缓滚动这首长诗。它谈论你、谈论梦境、谈论宇宙。以下为本项目译本，共 76 行正文。</p>
    </div>
  </section>
  <section class="poem-section">
    <div class="poem-inner">
      <div class="poem-controls">
        <label class="poem-name-label" for="player-name">诗中的玩家名
          <input id="player-name" type="text" maxlength="16" placeholder="你的玩家名" autocomplete="off"/>
        </label>
        <span class="poem-meta">两种声音（<b class="c-speaker3">翠绿</b> / <b class="c-speaker2">墨绿</b>）· 乱码段会自己跳动</span>
      </div>
      <div class="poem-frame">
        <div class="poem-screen">
          <div class="poem-lines" id="poem-lines"></div>
        </div>
      </div>
      <p class="poem-foot">原文由 Mojang Studios 创作，译本采用 AGPL-3.0 发布。<code>PLAYERNAME</code> 在游戏中会自动替换为你的玩家名。</p>
      <div class="page-actions">
        <a class="btn btn-purple" href="download.html">下载资源包，游戏里看到它
          END_DOWNLOAD_ICON_PLACEHOLDER
        </a>
        <a class="btn btn-ghost" href="splashes.html">看闪烁标语 →</a>
      </div>
    </div>
  </section>
</main>
""".replace("END_DOWNLOAD_ICON_PLACEHOLDER", END_DOWNLOAD_ICON)


# ---------------- 闪烁标语 ----------------
SPLASH_BODY = """<main>
  <section class="page-head">
    <div class="page-head-inner">
      <p class="page-kicker">SPLASHES</p>
      <h1 class="page-title">闪烁标语</h1>
      <p class="page-sub">主菜单旁随机闪现的黄色短句，共 566 条。官方语言包里没有的，这里都有——含本地化玩梗与彩蛋。</p>
    </div>
  </section>

  <section class="splash-wall">
    <div class="splash-track-wrap" id="splash-track-wrap"></div>
  </section>

  <section class="splash-grid-section">
    <div class="splash-grid-inner">
      <div class="splash-toolbar">
        <h2 class="section-title">全部 566 条 <span class="section-title-en">ALL</span></h2>
        <input id="splash-filter" class="splash-filter" type="search" placeholder="搜索标语…" autocomplete="off" aria-label="搜索标语"/>
      </div>
      <p class="splash-count" id="splash-count">共 566 条</p>
      <ol class="splash-grid" id="splash-grid"></ol>
    </div>
  </section>
</main>
"""


# ---------------- 下载安装 ----------------
R_TEXT = f'<a href="{RAW}/end.txt" target="_blank" rel="noopener">end.txt</a>'
S_TEXT = f'<a href="{RAW}/splashes.txt" target="_blank" rel="noopener">splashes.txt</a>'

DOWNLOAD_BODY = f"""<main>
  <section class="page-head">
    <div class="page-head-inner">
      <p class="page-kicker">DOWNLOAD &amp; INSTALL</p>
      <h1 class="page-title">下载安装</h1>
      <p class="page-sub">现成资源包 zip，覆盖 Java 1.13 – 26.3。按你的游戏版本取一个，三步装好。</p>
    </div>
  </section>

  <section class="download-section">
    <div class="dl-inner">
      <div class="dl-card">
        <div class="dl-card-head">
          <div>
            <div class="dl-version">最新 release <b>v1.1.1</b></div>
            <div class="dl-version-sub">23 个资源包 + 两个原始文本</div>
          </div>
          <a class="btn btn-purple btn-sm" href="{REPO}/releases/latest" target="_blank" rel="noopener">打开 Releases 页面</a>
        </div>
        <div class="dl-groups" id="dl-groups"></div>
        <div class="dl-raw">
          <span>不用 zip？直接拿原始文本：</span>
          {R_TEXT}
          {S_TEXT}
        </div>
      </div>

      <h3 class="dl-steps-title">三步装好</h3>
      <div class="dl-steps">
        <div class="dl-step">
          <div class="dl-step-num">1</div>
          <div><b>下载 zip</b><p>按你的游戏版本选一个资源包。</p></div>
        </div>
        <div class="dl-step">
          <div class="dl-step-num">2</div>
          <div><b>放进资源包目录</b><p>把 zip 复制到 <code>.minecraft/resourcepacks/</code>，不用解压。</p></div>
        </div>
        <div class="dl-step">
          <div class="dl-step-num">3</div>
          <div><b>启用</b><p>游戏里「选项 → 资源包」，移到右侧「已选中」。主菜单出现中文标语即生效。</p></div>
        </div>
      </div>
      <p class="dl-more">不会操作？看仓库里的 <a href="{REPO}/blob/main/docs/使用指南.md" target="_blank" rel="noopener">使用指南</a>（含自己组包 / 替换 jar / 服务器下发 / 还原），遇到问题查 <a href="{REPO}/blob/main/docs/常见问题.md" target="_blank" rel="noopener">常见问题</a>。</p>
    </div>
  </section>

  <section class="compat-section" id="compat">
    <div class="compat-inner">
      <h2 class="section-title">兼容性 <span class="section-title-en">COMPATIBILITY</span></h2>
      <div class="compat-table">
        <div class="compat-row"><span class="compat-k">Java 1.13 – 26.3</span><span class="compat-v"><i class="ok">✅</i> 有对应现成资源包 zip</span></div>
        <div class="compat-row"><span class="compat-k">更新的 Java 版</span><span class="compat-v"><i class="ok">✅</i> 资源包方式，按 <a href="https://minecraft.wiki/w/Pack_format" target="_blank" rel="noopener">Wiki 对照表</a>改 <code>pack_format</code> 即可</span></div>
        <div class="compat-row"><span class="compat-k">Java 1.7 – 1.12</span><span class="compat-v"><i class="warn">⚠️</i> 可尝试替换 jar 内文本，未逐一验证</span></div>
        <div class="compat-row"><span class="compat-k">多人游戏</span><span class="compat-v"><i class="ok">✅</i> 客户端生效，各装各的；服主可用服务器资源包下发</span></div>
        <div class="compat-row"><span class="compat-k">模组 / 光影 / 其他资源包</span><span class="compat-v"><i class="ok">✅</i> 纯文本，无冲突</span></div>
        <div class="compat-row"><span class="compat-k">基岩版 / 网易中国版</span><span class="compat-v"><i class="no">❌</i> 格式不同，暂不支持</span></div>
      </div>
    </div>
  </section>

  <section class="join-section" id="join">
    <div class="join-inner">
      <h2 class="section-title">参与 <span class="section-title-en">CONTRIBUTE</span></h2>
      <p class="join-text">尤其欢迎<b>译文校对</b>与<b>新标语</b>。发现问题提 <a href="{REPO}/issues/new/choose" target="_blank" rel="noopener">Issue</a>（附游戏版本与截图），也可以直接提 PR（先读 <a href="{REPO}/blob/main/docs/贡献指南.md" target="_blank" rel="noopener">贡献指南</a> 与 <a href="{REPO}/blob/main/docs/翻译规范.md" target="_blank" rel="noopener">翻译规范</a>）。</p>
      <div class="join-channels">
        <a class="join-ch" href="{REPO}" target="_blank" rel="noopener">GitHub 仓库</a>
        <span class="join-ch">QQ 群 1067323965</span>
        <span class="join-ch">QQ 366417957</span>
        <a class="join-ch" href="mailto:chalkyduke@outlook.com">chalkyduke@outlook.com</a>
      </div>
    </div>
  </section>
</main>
"""


def main() -> None:
    outputs = {
        "poem.html": page(
            "poem",
            "终末之诗 — 简体中文译文 | 终末之诗及闪烁标语汉化",
            "击败末影龙后滚动的 76 行终末之诗，完整简体中文译本，两种声音双色呈现，可替换为你的玩家名。",
            POEM_BODY,
        ),
        "splashes.html": page(
            "splashes",
            "闪烁标语 — 566 条简体中文 | 终末之诗及闪烁标语汉化",
            "主菜单旁随机闪现的黄色短句，566 条简体中文闪烁标语全收录，含本地化玩梗与彩蛋。",
            SPLASH_BODY,
        ),
        "download.html": page(
            "download",
            "下载安装 — 资源包 | 终末之诗及闪烁标语汉化",
            "终末之诗及闪烁标语汉化资源包下载：23 个版本覆盖 Java 1.13 – 26.3，三步安装，附兼容性对照。",
            DOWNLOAD_BODY,
        ),
    }
    for name, html in outputs.items():
        (SITE / name).write_text(html, encoding="utf-8")
        print(f"写入 site/{name}  ({len(html)} 字节)")


if __name__ == "__main__":
    main()
