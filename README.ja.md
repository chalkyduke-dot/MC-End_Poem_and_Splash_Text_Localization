[简体中文](README.md) \| [English](README.en.md) \| **日本語**

------------------------------------------------------------------------

# エンドポエム＆スプラッシュテキスト日本語化プロジェクト

**Minecraft Java Edition
のエンドポエムとスプラッシュテキストを日本語化するプロジェクトです。**
2つのテキストファイルを置き換えるだけで使用できます。MODは不要です。

[![Minecraft Java
Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-3C8527?logo=minecraft&logoColor=white)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![Language](https://img.shields.io/badge/Language-日本語-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization)
[![License](https://img.shields.io/badge/License-AGPL--3.0-blue)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/LICENSE)
[![Download](https://img.shields.io/badge/Download-Releases-orange)](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)

------------------------------------------------------------------------

## 目次

-   [プロジェクト概要](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#项目简介)
-   [ドキュメント一覧](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#文档索引)
-   [クイックスタート](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#快速开始)
-   [互換性](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#兼容性)
-   [リポジトリ構成](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#仓库结构)
-   [コントリビューション](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#参与贡献)
-   [メンテナーと謝辞](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#维护者与致谢)
-   [ライセンス](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#许可证)
-   [免責事項](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#免责声明)

> **ヒント：**
> GitHubモバイルアプリでは、ページ内リンクが正しく動作しない場合があります（[アプリの既知の問題](https://github.com/orgs/community/discussions/101163)）。このページの目次には完全なリンクを設定していますが、動作しない場合はブラウザーで開いてください。

## プロジェクト概要

エンダードラゴンを倒した後に表示される長い詩が**エンドポエム**、タイトル画面にランダムで表示される黄色い短文が**スプラッシュテキスト**です。公式の日本語ローカライズでは翻訳されていないこれらのテキストを、本プロジェクトで日本語化します。

  ----------------------------------------------------------------------------------------------------------------------------------------------
  ファイル                                     内容
  -------------------------------------------- -------------------------------------------------------------------------------------------------
  [`texts/end.txt`](texts/end.txt)             エンドポエムの翻訳。151行（本文76行）。話者ごとの色分けとグリッチ演出を維持しています。

  [`texts/splashes.txt`](texts/splashes.txt)   スプラッシュテキスト568件。1行につき1件。日本語ならではの言葉遊びやイースターエッグも含みます。
  ----------------------------------------------------------------------------------------------------------------------------------------------

抜粋：

> あなたが指し示したプレイヤーが見える。......あなたこそ、そのプレイヤーだ。目を覚まして。

``` text
見たままがすべて！    限定版！    §kすごいぞ 233
```

-   Forge / Fabric
    に依存せず、シェーダー、最適化MOD、その他のリソースパックにも影響しません。
-   テキスト内の `PLAYERNAME`
    は、ゲームによってプレイヤー名に自動置換されます。
-   **初めて利用する方へ：**
    [クイックスタート](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/blob/main/README.md#快速开始)に沿って導入してください。詳しくは[使用ガイド](docs/使用指南.md)、問題が発生した場合は[FAQ](docs/常见问题.md)をご覧ください。

## ドキュメント一覧

  --------------------------------------------------------------------------------------------------------------------------------
  ドキュメント                                     内容
  ------------------------------------------------ -------------------------------------------------------------------------------
  [使用ガイド](docs/使用指南.md)                   配布済みリソースパック、自作パック、jarの置き換え、サーバー配布、元に戻す方法

  [FAQ](docs/常见问题.md)                          反映されない、文字化け、競合、バージョン互換性、ダウンロードと更新

  [翻訳ガイドライン](docs/翻译规范.md)             ファイル形式、`§` コード、用語集、セルフチェックリスト

  [コントリビューションガイド](docs/贡献指南.md)   フィードバック方法、Issue / PR の手順、著作権とルール

  [変更履歴](docs/CHANGELOG.md)                    各バージョンの変更内容

  [引き継ぎドキュメント](docs/HANDOFF.md)          プロジェクト構成、メンテナンスとリリース手順、既知の問題
  --------------------------------------------------------------------------------------------------------------------------------

## クイックスタート

### ステップ1：ダウンロード

-   **おすすめ：**
    [Releases](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)
    から、ゲームのバージョンに対応したリソースパックのzipをダウンロードしてください（23種類。Java
    1.13～26.3に対応。例：1.21.4の場合は `end-splash-cn-1.21.4.zip`）。
-   **自分でパックを作成する場合：** `end.txt` と `splashes.txt`
    をダウンロードしてください。[Releasesの添付ファイル](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/releases/latest)、または
    [end.txtのRawファイル](https://raw.githubusercontent.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/main/texts/end.txt)
    を利用できます。

### ステップ2：インストール

**方法1：リソースパック（推奨、Java
1.13以降。いつでも有効／無効を切り替え可能）**

配布済みのzipを `.minecraft/resourcepacks/` にコピーし、ゲーム内の
**設定 → リソースパック**
で「選択中」に移動してください。自分でパックを作成する場合は、次の構成でファイルを配置し、zipに圧縮して
`resourcepacks/` に入れ、有効化してください。

``` text
エンドポエム日本語化/
├── pack.mcmeta
└── assets/minecraft/texts/
    ├── end.txt
    └── splashes.txt
```

``` json
{ "pack": { "pack_format": 61, "description": "§aエンドポエム＆スプラッシュテキスト日本語化" } }
```

`pack_format` はゲームのバージョンに合わせて変更してください（上記の
`61`
は1.21.4に対応します。詳しくは[使用ガイド](docs/使用指南.md)をご覧ください）。zipに圧縮する際、アーカイブのルート直下に
`pack.mcmeta` と `assets/`
が配置されている必要があります。フォルダーをもう一段重ねないでください。

**方法2：バージョンjarを置き換える（ゲームファイルを変更するため、必ずバックアップしてください）**

圧縮・解凍ソフトで `.minecraft/versions/<バージョン>/<バージョン>.jar`
を開き、2つのファイルを `assets/minecraft/texts/`
に上書きコピーしてから、ゲームを再起動してください。

### ステップ3：動作確認

タイトル画面に日本語のスプラッシュテキストが表示されれば成功です（553行目はイースターエッグ「第553番目のスプラッシュテキスト!」、最終行は「おめでとう！最後のスプラッシュテキストを見つけました！」です）。エンドポエムは、エンドでエンダードラゴンを倒すと確認できます。詳しい手順とサーバーからの配布方法については[使用ガイド](docs/使用指南.md)をご覧ください。

## 互換性

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------
  プラットフォーム / バージョン       対応状況
  ----------------------------------- ----------------------------------------------------------------------------------------------------------------------------
  Java 1.13～26.3                     ✅ 対応バージョンごとのリソースパックzipを用意しています。

  それ以降のJava版                    ✅ リソースパック方式で利用できます。[Wikiの対応表](https://minecraft.wiki/w/Pack_format)を参照して `pack_format`
                                      を変更してください。

  Java 1.7～1.12                      ⚠️ jar内のテキストを置き換える方法を試せますが、各バージョンでの検証は行っていません。

  マルチプレイ                        ✅
                                      クライアント側で有効になります。各プレイヤーが個別に導入するか、サーバー管理者がサーバーリソースパックとして配布できます。

  MOD / シェーダー /                  ✅ テキストのみのため、競合しません。
  その他のリソースパック              

  Bedrock Edition / 中国版NetEase     ❌ ファイル形式が異なるため、現在は対応していません（詳しくは[使用ガイド](docs/使用指南.md)をご覧ください）。
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------

## リポジトリ構成

``` text
.
├── README.md                    プロジェクト紹介（中国語）
├── LICENSE                      AGPL-3.0
├── texts/
│   └── end.txt / splashes.txt   2つの翻訳テキスト（ゲーム内 assets/minecraft/texts/）
├── .github/                     IssueフォームとPRテンプレート
├── scripts/build_packs.py       リソースパック構築スクリプト（リリース用）
└── docs/                        使用ガイド / FAQ / 翻訳ガイドライン / コントリビューションガイド / 変更履歴 / 引き継ぎドキュメント
```

## コントリビューション

**翻訳の校正**や**新しいスプラッシュテキストの提案**を歓迎します。

-   [Issue](https://github.com/chalkyduke-dot/MC_End_Poem_and_Splash_Text_Localization/issues/new/choose)を作成してください（ゲームのバージョンとスクリーンショットを添付してください）。
-   Pull
    Request（PR）を送ることもできます。事前に[翻訳ガイドライン](docs/翻译规范.md)と[コントリビューションガイド](docs/贡献指南.md)をお読みください。
-   QQグループ **1067323965** / QQ **366417957** /
    **chalkyduke@outlook.com**

## メンテナーと謝辞

  ----------------------------------------------------------------------------------------------------------------------
  メンバー                            役割
  ----------------------------------- ----------------------------------------------------------------------------------
  ChalkyDuke                          原作者・主要開発者：エンドポエムとスプラッシュテキストの翻訳

  zzy89216-gif                        主要開発者：リポジトリ整備、ドキュメント体系、リソースパックの構築とリリース手順
  ----------------------------------------------------------------------------------------------------------------------

翻訳の校正やフィードバックに協力してくださったすべてのプレイヤー、そしてMinecraft中国語コミュニティが蓄積してきた公式訳語資料に感謝します。

## ライセンス

[AGPL-3.0](LICENSE)。著作権表示とライセンスを保持することで、自由に利用、改変、再配布できます。初期のドキュメントにはGPL-3.0と誤って記載されていましたが、正式なライセンスは
`LICENSE` を参照してください。

## 免責事項

本プロジェクトは非公式のコミュニティ翻訳プロジェクトであり、Mojang
StudiosおよびMicrosoftとは関係ありません。MinecraftはMojang
Studiosの商標です。

------------------------------------------------------------------------

[![](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)

ドキュメントの整理にはDeepSeek Harnessの協力を得ています。
