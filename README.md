# Linear Issue MECE Labeler (`linear-mece-labeler`)

Linear 上の Issue を **MECE（漏れなく・重複なく）** に自動分類し、ラベルを付与・整理するための自動化ツール・ナレッジベースです。
Jules（Linear MCP ツール対応）、GitHub Actions、またはローカルスクリプトから実行可能です。

---

## 🏷️ ラベル分類体系 (MECE Matrix)

詳細な判定基準と具体例は **[`MECE_RULES.md`](./MECE_RULES.md)** を参照してください。

各 Issue に対し、直交する2軸から **「Type: 1つ（必須）」+「Domain: 1〜2つ」** のラベルを付与します。

### 1. 作業種別 (Type) - 1 Issue につき必ず 1 つ付与（完全排他）
- **`Feature`** (🟣 `#BB87FC`): 新機能開発・新規要件の実装
- **`Bug`** (🔴 `#EB5757`): 不具合・バグ・障害の修正
- **`Improvement`** (🔵 `#4EA7FC`): 既存機能の改善・最適化・リファクタリング
- **`Security`** (🟠 `#F2994A`): セキュリティ脆弱性対策・認証認可強化・機密情報保護
- **`Documentation`** (🟢 `#27AE60`): 要件定義書・設計書・仕様策定・ドキュメント作成
- **`DevOps`** (🟤 `#A0522D`): CI/CD・インフラ・環境構築・パッケージ整備・ツール作成
- **`Research`** (🟡 `#F2C94C`): 技術調査・PoC・仕様選定・アイデア検討

### 2. 対象領域 (Domain) - 1〜2 つ付与
- **`Frontend`** (🔷 `#26B5CE`): UI / UX / クライアント画面 / WebAssembly / ルーティング
- **`Backend`** (🔶 `#E67E22`): サーバーサイド API / ビジネスロジック / 計算エンジン / データ処理
- **`Database`** (🟪 `#9B59B6`): DB設計 / マイグレーション / スキーマ / クエリ最適化
- **`Infra`** (🔘 `#7F8C8D`): クラウド / デプロイ / 外部連携 / CI/CD環境
- **`Architecture`** (🟦 `#2980B9`): システム全体構造 / アーキテクチャ / C4モデル / 共通仕様

---

## 🤖 Jules での実行

Jules は Linear MCP ツールを直接呼び出してラベル付けを行うことができます。
プロンプトの詳細は **[`PROMPT.md`](./PROMPT.md)** を参照してください。
