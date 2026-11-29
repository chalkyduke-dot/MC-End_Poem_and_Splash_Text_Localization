#!/usr/bin/env python3
"""文本自检脚本：提交前与 CI 共用，确保两份汉化文本符合硬性规格。

用法：
    python3 tools/check_texts.py

检查项（与 docs/翻译规范.md「基线与硬性要求」一致）：
- 通用：UTF-8 可解码、无 BOM、无 CR（LF 换行）、无行尾空白、无 Tab、
  无可疑不可见字符、无空行（splashes）
- end.txt：151 行（76 正文 + 72 单空格分隔 + 3 空行，空行在 14/30/38），
  PLAYERNAME 恰好 3 处，§f§k§a§b 故障四连在第 25/43 行，最长行 ≤ 148 字符
- splashes.txt：566 行、无重复行、最长 ≤ 32 字符，
  彩蛋在第 552 行（「第552个闪烁标语!」）与最后一行 566（「恭喜你，看到了最后一条闪烁标语!」）

全部通过退出码 0；任一失败退出码 1 并打印失败原因。
基线数字变化时，同步更新本脚本与相关文档（见 docs/HANDOFF.md）。
"""

import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
END = ROOT / "texts" / "end.txt"
SPLASH = ROOT / "texts" / "splashes.txt"

EXPECTED_END_LINES = 151
EXPECTED_END_BODY = 76          # 行首 §2 / §3
EXPECTED_END_SPACE = 72         # 单空格分隔行
EXPECTED_END_EMPTY = [14, 30, 38]  # 完全空行（1 起始行号）
EXPECTED_PLAYERNAME = 3
EXPECTED_GLYCH_LINES = [25, 43]  # §f§k§a§b 故障四连所在行（各 4 组，整组勿拆）
EXPECTED_END_MAXLEN = 148       # 最长行上限（当前第 103 行 148）

EXPECTED_SPLASH_LINES = 566
EXPECTED_SPLASH_MAXLEN = 32
EGG_LINE = 552                  # 彩蛋行（1 起始）
EGG_TEXT = "第552个闪烁标语!"
LAST_TEXT = "恭喜你，看到了最后一条闪烁标语!"

# 不应出现的不可见/控制字符（Tab 单独检查）
SUSPICIOUS = {
    "\u200b": "零宽空格",
    "\u200c": "零宽非连接符",
    "\u200d": "零宽连接符",
    "\u2060": "词连接符",
    "\ufeff": "BOM/零宽不换行空格",
    "\u00a0": "不间断空格",
    "\u2028": "行分隔符",
    "\u2029": "段分隔符",
}


def fail(msg: str) -> None:
    print(f"  FAIL: {msg}")
    raise SystemExit(1)


def common_checks(path: pathlib.Path, raw: bytes) -> str:
    print(f"== {path.name} ==")
    if raw.startswith(b"\xef\xbb\xbf"):
        fail("UTF-8 BOM 开头（会吞掉行首 § 代码）")
    if b"\r" in raw:
        fail("含 CR（CRLF 换行），应统一为 LF")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        fail(f"不是合法 UTF-8：{e}")

    lines = text.split("\n")
    # end.txt 的 72 行单空格分隔行是基线格式（整行恰为 " "），不视为行尾空白
    bad_ws = [i + 1 for i, l in enumerate(lines)
              if l != l.rstrip(" \t") and l.strip() != ""]
    if bad_ws:
        fail(f"行尾空白（空格/Tab）：行 {bad_ws}")
    if any("\t" in l for l in lines):
        bad = [i + 1 for i, l in enumerate(lines) if "\t" in l]
        fail(f"行内含 Tab：行 {bad}")
    for ch, name in SUSPICIOUS.items():
        if ch in text:
            bad = [i + 1 for i, l in enumerate(lines) if ch in l]
            fail(f"含不可见字符 {name}（U+{ord(ch):04X}）：行 {bad}")
    return text


def check_end() -> None:
    raw = END.read_bytes()
    text = common_checks(END, raw)
    lines = text.split("\n")
    if len(lines) != EXPECTED_END_LINES:
        fail(f"行数 {len(lines)}，基线 {EXPECTED_END_LINES}")
    body = [i + 1 for i, l in enumerate(lines)
            if l.startswith("§2") or l.startswith("§3")]
    if len(body) != EXPECTED_END_BODY:
        fail(f"正文行（行首 §2/§3）{len(body)}，基线 {EXPECTED_END_BODY}")
    space = [i + 1 for i, l in enumerate(lines) if l == " "]
    if len(space) != EXPECTED_END_SPACE:
        fail(f"单空格分隔行 {len(space)}，基线 {EXPECTED_END_SPACE}")
    empty = [i + 1 for i, l in enumerate(lines) if l == ""]
    if empty != EXPECTED_END_EMPTY:
        fail(f"完全空行在 {empty}，基线 {EXPECTED_END_EMPTY}")
    pn = text.count("PLAYERNAME")
    if pn != EXPECTED_PLAYERNAME:
        fail(f"PLAYERNAME 出现 {pn} 处，基线 {EXPECTED_PLAYERNAME}")
    glych_lines = [i + 1 for i, l in enumerate(lines) if "§f§k§a§b" in l]
    if glych_lines != EXPECTED_GLYCH_LINES:
        fail(f"§f§k§a§b 故障四连所在行 {glych_lines}，基线 {EXPECTED_GLYCH_LINES}（整组复制，勿拆开调序）")
    maxlen = max(len(l) for l in lines)
    if maxlen > EXPECTED_END_MAXLEN:
        fail(f"最长行 {maxlen} 字符，超过基线 {EXPECTED_END_MAXLEN}")
    print(f"  OK: {len(lines)} 行（{len(body)} 正文 / {len(space)} 分隔 / "
          f"{len(empty)} 空行），PLAYERNAME {pn}，§f§k§a§b 在第 {glych_lines} 行，"
          f"最长 {maxlen}")


def check_splash() -> None:
    raw = SPLASH.read_bytes()
    text = common_checks(SPLASH, raw)
    lines = text.split("\n")
    if len(lines) != EXPECTED_SPLASH_LINES:
        fail(f"行数 {len(lines)}，基线 {EXPECTED_SPLASH_LINES}")
    blank = [i + 1 for i, l in enumerate(lines) if l.strip() == ""]
    if blank:
        fail(f"空行：行 {blank}（splashes 一行一条，不能有空行）")
    seen, dups = set(), []
    for l in lines:
        if l in seen:
            dups.append(l)
        seen.add(l)
    if dups:
        fail(f"重复行：{dups!r}")
    maxlen = max(len(l) for l in lines)
    if maxlen > EXPECTED_SPLASH_MAXLEN:
        fail(f"最长行 {maxlen} 字符，超过上限 {EXPECTED_SPLASH_MAXLEN}")
    if lines[EGG_LINE - 1] != EGG_TEXT:
        fail(f"第 {EGG_LINE} 行应为「{EGG_TEXT}」，实际「{lines[EGG_LINE - 1]}」"
             f"（新增标语应插在末行之前，勿移动彩蛋）")
    if lines[-1] != LAST_TEXT:
        fail(f"最后一行（{len(lines)}）应为「{LAST_TEXT}」，"
             f"实际「{lines[-1]}」")
    print(f"  OK: {len(lines)} 行，无重复，最长 {maxlen}，彩蛋在第 {EGG_LINE} 行、末行 {len(lines)}")


def main() -> None:
    for p in (END, SPLASH):
        if not p.is_file():
            fail(f"缺少文件：{p}")
    check_end()
    check_splash()
    print("全部检查通过。")


if __name__ == "__main__":
    main()
