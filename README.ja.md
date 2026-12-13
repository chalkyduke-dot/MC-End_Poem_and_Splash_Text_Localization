[简体中文](README.md) | [English](README.en.md) | [日本語](README.ja.md)

---

# エンドポエム＆スプラッシュテキスト日本語化

**Minecraft Java版のエンドポエムとスプラッシュテキストを日本語化するプロジェクトです。** 2つのテキストファイルを置き換えるだけで適用できる純粋なテキストリソースであり、MODは必要ありません。

[![Minecraft Java Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-3C8527?logo=minecraft&logoColor=white)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![Language](https://img.shields.io/badge/Language-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-red)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/LICENSE)
[![Download](https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-Releases-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)

---

## 目次

- [プロジェクト概要][toc-intro]
- [公式サイト][toc-site]
- [ドキュメント一覧][toc-docs]
- [クイックスタート][toc-quickstart]
- [互換性][toc-compat]
- [リポジトリ構成][toc-structure]
- [コントリビューション][toc-contribute]
- [メンテナーと謝辞][toc-maintainers]
- [ライセンス][toc-license]
- [免責事項][toc-disclaimer]

> **ヒント**：GitHubモバイルアプリではページ内アンカーが正しく機能しない場合があります（[アプリの既知の問題](https://github.com/orgs/community/discussions/101163)）。このページの目次には完全なリンクを設定しているため、通常はクリックできます。機能しない場合はブラウザーで開いてください。

## プロジェクト概要

エンダードラゴンを倒した後に表示される長い詩が**エンドポエム**、メインメニューの横にランダムで表示される黄色い短文が**スプラッシュテキスト**です。公式日本語言語ファイルではこれらが翻訳されていないため、本プロジェクトでは完全な日本語版を提供します。

| ファイル | 内容 |
| --- | --- |
| [`texts/end.txt`](texts/end.txt) | エンドポエムの翻訳。全151行（本文76行）で、話者ごとの色分けとグリッチ効果を維持 |
| [`texts/splashes.txt`](texts/splashes.txt) | スプラッシュテキスト566件。1行につき1件で、ローカライズされたネタやイースターエッグを含む |

抜粋：

> 君が指し示したプレイヤーが見える。……それは君自身だ。目を覚まして。

```text
見たままが手に入る！    限定版！    §kすごい 233
```

- Forge / Fabricに依存せず、シェーダー、最適化MOD、その他のリソースパックにも影響しません。
- テキスト内の `PLAYERNAME` は、ゲームによって自動的にプレイヤー名へ置き換えられます。
- **初めて利用する方へ**：[クイックスタート][toc-quickstart]に従ってください。詳しくは[使用ガイド](docs/使用指南.md)を、問題が発生した場合は[よくある質問](docs/常见问题.md)を確認してください。

## 公式サイト

**メインサイト**：<https://chalkyduke-dot.github.io/MC-End_Poem_and_Splash_Text_Localization/> ｜ **中国向けミラー**：<https://epsl.pages.dev/>

エンドの虚無をテーマにしたプロジェクト公式サイト（GitHub Pages + 中国本土向けのCloudflare Pagesミラー、内容は同一）。終末の詩の全文、566件のスプラッシュテキストの一覧と検索、ゲームバージョン別のリソースパックダウンロードを掲載しています。右上の切り替えで両サイトを行き来できます。

> **メンテナー向け**：サイトのソースは `site/` にあり、**内容を更新する際は必ずサイトも同期してプッシュしてください**。バージョン番号・リソースパック一覧・テキストの統計値が同期されていないと、ダウンロードリンクが404になったり、古い情報が表示されたりします。詳細なチェックリストは[引き継ぎドキュメント · 更新時に必ず行う同期](docs/HANDOFF.md#每次更新必做的同步)を参照してください。

## ドキュメント一覧

| ドキュメント | 内容 |
| --- | --- |
| [使用ガイド](docs/使用指南.md) | 既成リソースパック / 自分でパックを作成 / jarの置き換え / サーバーからの配布 / 元に戻す方法 |
| [よくある質問](docs/常见问题.md) | 反映されない、文字化け、競合、バージョン互換性、ダウンロードと更新 |
| [翻訳ガイドライン](docs/翻译规范.md) | ファイル形式、`§` コード、用語集、セルフチェックリスト |
| [コントリビューションガイド](docs/贡献指南.md) | フィードバック窓口、Issue / PRの手順、著作権とガイドライン |
| [更新履歴](docs/CHANGELOG.md) | 各バージョンの変更履歴 |
| [引き継ぎドキュメント](docs/HANDOFF.md) | プロジェクト構成、メンテナンスとリリース手順、既知の問題 |

## クイックスタート

### ステップ1：ダウンロード

- **推奨**：[Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)から、ゲームバージョンに対応した既成リソースパックのzipをダウンロードしてください（23種類、Java 1.13～26.3に対応。例：1.21.4の場合は `end-splash-cn-1.21.4.zip`）。
- **自分でパックを作成する場合**：`end.txt` と `splashes.txt` をダウンロードしてください（[Releasesの添付ファイル](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)または[raw直リンク](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/texts/end.txt)）。

### ステップ2：インストール

**方法1：リソースパック（推奨、Java 1.13以降、いつでも有効/無効を切り替え可能）**

既成のzipファイルを `.minecraft/resourcepacks/` にコピーし、ゲーム内の **オプション → リソースパック** で「選択中」に移動してください。自分でパックを作成する場合は、次の構成でファイルを配置してzipに圧縮し、同様に `resourcepacks/` に入れて有効化してください。

```text
エンドポエム日本語化パック/
├── pack.mcmeta
└── assets/minecraft/texts/
    ├── end.txt
    └── splashes.txt
```

```json
{ "pack": { "pack_format": 61, "description": "§aエンドポエム＆スプラッシュテキスト日本語化" } }
```

`pack_format` はゲームバージョンに合わせて変更してください（上記の61は1.21.4に対応。完全な対応表は[使用ガイド](docs/使用指南.md)を参照）。zipに圧縮する際、ルートディレクトリに `pack.mcmeta` と `assets/` が直接配置されている必要があります。フォルダーをもう1階層追加しないでください。

**方法2：バージョンjarの置き換え（ゲームファイルを変更するため、事前にバックアップしてください）**

圧縮・解凍ソフトで `.minecraft/versions/<バージョン番号>/<バージョン番号>.jar` を開き、2つのファイルを `assets/minecraft/texts/` に上書きしてから、ゲームを再起動してください。

### ステップ3：確認

メインメニューに日本語のスプラッシュテキストが表示されれば適用完了です（552行目にはイースターエッグ「552番目のスプラッシュテキスト!」、最終行には「最後のスプラッシュテキストを見つけました!」があります）。エンドポエムは、ジ・エンドでエンダードラゴンを倒した後に確認できます。詳しい手順とサーバーからの配布方法については[使用ガイド](docs/使用指南.md)を参照してください。

## 互換性

| プラットフォーム / バージョン | 対応状況 |
| --- | --- |
| Java 1.13～26.3 | ✅ 対応する既成リソースパックzipあり |
| それ以降のJava版 | ✅ リソースパック方式に対応。[Wikiの対応表](https://minecraft.wiki/w/Pack_format)に従って `pack_format` を変更してください |
| Java 1.7～1.12 | ⚠️ jar内のテキストを置き換える方法を試せますが、各バージョンでの検証は未実施 |
| マルチプレイ | ✅ クライアント側で有効。各プレイヤーが個別に導入するか、サーバー管理者がサーバーリソースパックとして配布できます |
| MOD / シェーダー / その他のリソースパック | ✅ 純粋なテキストリソースのため、競合しません |
| Bedrock版 / NetEase中国版 | ❌ 形式が異なるため、現在は非対応（[使用ガイド](docs/使用指南.md)を参照） |

## リポジトリ構成

```text
.
├── README.md                    プロジェクト紹介（このファイル）
├── LICENSE                        AGPL-3.0
├── texts/
│   └── end.txt / splashes.txt 2つの翻訳済みテキスト（ゲーム内の assets/minecraft/texts/）
├── site/                          プロジェクト公式サイト（GitHub Pagesの静的サイト。詩と全スプラッシュテキストを収録）
├── .github/                       IssueフォームとPRテンプレート
├── scripts/build_packs.py         リソースパック構築スクリプト（リリース用）
├── scripts/build_pages.py         公式サイトのサブページ生成スクリプト
└── docs/                          使用ガイド / よくある質問 / 翻訳ガイドライン / コントリビューションガイド / 更新履歴 / 引き継ぎドキュメント
```

## コントリビューション

特に**翻訳の校正**と**新しいスプラッシュテキスト**を歓迎します。

- [Issue](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues/new/choose)を作成する（ゲームバージョンとスクリーンショットを添付してください）。
- PRを直接送信する（事前に[翻訳ガイドライン](docs/翻译规范.md)と[コントリビューションガイド](docs/贡献指南.md)をお読みください）。
- QQグループ **1067323965** / QQ **366417957** / **chalkyduke@outlook.com**。

## メンテナーと謝辞

| メンバー | 役割 |
| --- | --- |
| ChalkyDuke | 原作者 & コア開発：エンドポエムとスプラッシュテキストの翻訳 |
| zzy89216-gif | コア開発：リポジトリ構築、ドキュメント体系、リソースパックの構築とリリース手順 |

翻訳の校正やフィードバックに協力してくださったすべてのプレイヤー、そしてMinecraft中国語コミュニティで蓄積された公式訳語資料に感謝します。

## ライセンス

[AGPL-3.0](LICENSE)。著作権表示とライセンスを保持する限り、自由に使用、変更、再配布できます。以前のドキュメントには誤ってGPL-3.0と記載されていましたが、`LICENSE` の内容が正しいライセンスです。

## 免責事項

本プロジェクトは非公式のコミュニティ翻訳プロジェクトであり、Mojang StudiosおよびMicrosoftとは関係ありません。MinecraftはMojang Studiosの商標です。

---

[![powered by dsh](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)

本ドキュメントの作成にはDeepSeek Harnessの支援を受けています。

[toc-intro]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#プロジェクト概要
[toc-site]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.ja.md#公式サイト
[toc-docs]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#ドキュメント一覧
[toc-quickstart]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#クイックスタート
[toc-compat]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#互換性
[toc-structure]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#リポジトリ構成
[toc-contribute]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#コントリビューション
[toc-maintainers]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#メンテナーと謝辞
[toc-license]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#ライセンス
[toc-disclaimer]: https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#免責事項
