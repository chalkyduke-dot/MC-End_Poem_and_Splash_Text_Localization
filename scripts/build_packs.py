#!/usr/bin/env python3
"""构建「终末之诗及闪烁标语汉化」全版本资源包 zip。

用法：
    python3 scripts/build_packs.py

从 texts/ 目录读取 end.txt / splashes.txt，按 Minecraft Wiki 的
pack_format 对照表（见 PACK_FORMATS，修改后以
https://minecraft.wiki/w/Pack_format 为准）为每个版本区间生成一个
可直接拖进 resourcepacks 的 zip。产物输出到 dist/（不提交进仓库）。

zip 结构（根目录直接是 pack.mcmeta 与 assets/）：
    pack.mcmeta
    assets/minecraft/texts/end.txt
    assets/minecraft/texts/splashes.txt
"""

import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")

DESCRIPTION = "§a终末之诗及闪烁标语汉化 §7v{version}"

# (文件名版本区间标签, pack_format, 覆盖的游戏版本说明)
# 数据来源：https://minecraft.wiki/w/Pack_format （2026-11-28 核对）
PACK_FORMATS = [
    ("1.13-1.14.4", 4, "Java 版 1.13 – 1.14.4"),
    ("1.15-1.16.1", 5, "Java 版 1.15 – 1.16.1"),
    ("1.16.2-1.16.5", 6, "Java 版 1.16.2 – 1.16.5"),
    ("1.17-1.17.1", 7, "Java 版 1.17 – 1.17.1"),
    ("1.18-1.18.1", 8, "Java 版 1.18 – 1.18.1"),
    ("1.18.2", 9, "Java 版 1.18.2"),
    ("1.19-1.19.3", 10, "Java 版 1.19 – 1.19.3"),
    ("1.19.4", 12, "Java 版 1.19.4"),
    ("1.20-1.20.1", 15, "Java 版 1.20 – 1.20.1"),
    ("1.20.2", 18, "Java 版 1.20.2"),
    ("1.20.3-1.20.4", 26, "Java 版 1.20.3 – 1.20.4"),
    ("1.20.5-1.20.6", 41, "Java 版 1.20.5 – 1.20.6"),
    ("1.21-1.21.1", 48, "Java 版 1.21 – 1.21.1"),
    ("1.21.2-1.21.3", 57, "Java 版 1.21.2 – 1.21.3"),
    ("1.21.4", 61, "Java 版 1.21.4"),
    ("1.21.5", 71, "Java 版 1.21.5"),
    ("1.21.6", 80, "Java 版 1.21.6"),
    ("1.21.7-1.21.8", 81, "Java 版 1.21.7 – 1.21.8"),
    ("1.21.9-1.21.10", 88, "Java 版 1.21.9 – 1.21.10"),
    ("1.21.11", 94, "Java 版 1.21.11"),
    ("26.1-26.1.2", 101, "Java 版 26.1 – 26.1.2"),
    ("26.2", 107, "Java 版 26.2"),
    ("26.3", 121, "Java 版 26.3"),
]


def main() -> None:
    version = sys.argv[1] if len(sys.argv) > 1 else "1.1.0"
    end_src = os.path.join(ROOT, "texts", "end.txt")
    splash_src = os.path.join(ROOT, "texts", "splashes.txt")
    for p in (end_src, splash_src):
        if not os.path.isfile(p):
            sys.exit(f"缺少源文件：{p}")

    os.makedirs(DIST, exist_ok=True)
    built = []
    for label, fmt, note in PACK_FORMATS:
        stage = os.path.join(DIST, "_stage")
        os.makedirs(os.path.join(stage, "assets", "minecraft", "texts"), exist_ok=True)
        mcmeta = {
            "pack": {
                "pack_format": fmt,
                "description": DESCRIPTION.format(version=version) + f"（{note}）",
            }
        }
        with open(os.path.join(stage, "pack.mcmeta"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(mcmeta, f, ensure_ascii=False, indent=2)
            f.write("\n")
        for name in ("end.txt", "splashes.txt"):
            with open(os.path.join(ROOT, "texts", name), "rb") as src, \
                 open(os.path.join(stage, "assets", "minecraft", "texts", name), "wb") as dst:
                dst.write(src.read())

        out = os.path.join(DIST, f"end-splash-cn-{label}.zip")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(stage, "pack.mcmeta"), "pack.mcmeta")
            z.write(os.path.join(stage, "assets", "minecraft", "texts", "end.txt"),
                    "assets/minecraft/texts/end.txt")
            z.write(os.path.join(stage, "assets", "minecraft", "texts", "splashes.txt"),
                    "assets/minecraft/texts/splashes.txt")
        built.append((out, label, fmt))

    # 清理暂存目录
    import shutil
    shutil.rmtree(os.path.join(DIST, "_stage"), ignore_errors=True)

    print(f"已生成 {len(built)} 个资源包：")
    for out, label, fmt in built:
        print(f"  {os.path.basename(out)}  (pack_format={fmt})")


if __name__ == "__main__":
    main()
