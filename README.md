# Linear Issue MECE Labeler (`linear-mece-labeler`)

Linear 上の Issue を **MECE（漏れなく・重複なく）** に自動分類し、ラベルを付与・整理するための自動化ツールです。
Jules、GitHub Actions、またはローカルスクリプトから定期実行可能です。

---

## 🏷️ ラベル分類体系 (MECE Matrix)

各 Issue に対し、直交する2軸から **「Type: 1つ（必須）」+「Domain: 1〜2つ」** のラベルを付与します。

### 1. 作業種別 (Type) - 1 Issue につき必ず 1 つ付与（完全排他）

| ラベル名 | カラー | 説明 | 主な対象・判定基準 |
| :--- | :--- | :--- | :--- |
| **`Feature`** | 🟣 `#BB87FC` | 新機能開発・新規要件の実装 | 新機能、外部連携、プラン自動生成、Wasm解析 |
| **`Bug`** | 🔴 `#EB5757` | 不具合・バグ・障害の修正 | ビルド失敗エラー、データ取り込み異常、動作不具合 |
| **`Improvement`** | 🔵 `#4EA7FC` | 既存機能の改善・最適化・リファクタリング | DBクエリ改善、コード整理、キャッシュ導入、最適化 |
| **`Security`** | 🟠 `#F2994A` | セキュリティ脆弱性対策・認証認可強化 | ハードコード秘密鍵解消、CORS制限、パストラバーサル対応 |
| **`Documentation`** | 🟢 `#27AE60` | 要件定義書・設計書・仕様策定・ドキュメント | システム要件定義書作成、ADR作成、C4モデル設計書 |
| **`DevOps`** | 🟤 `#A0522D` | CI/CD・インフラ・環境構築・パッケージ整備 | GitHub Actions構築、リポジトリセットアップ、CLI基盤構築 |
| **`Research`** | 🟡 `#F2C94C` | 技術調査・PoC・仕様選定・アイデア検討 | ツール選定、調査、アイデア検討、PoC |

### 2. 対象領域 (Domain) - 1〜2 つ付与

| ラベル名 | カラー | 説明 | 主な対象 |
| :--- | :--- | :--- | :--- |
| **`Frontend`** | 🔷 `#26B5CE` | UI / UX / クライアント画面 / WebAssembly | 画面コンポーネント、ルーティング、スタイリング |
| **`Backend`** | 🔶 `#E67E22` | サーバーサイド API / ビジネスロジック / 計算エンジン | FastAPI、PyO3/Rustエンジン、データ処理 |
| **`Database`** | 🟪 `#9B59B6` | DB設計 / マイグレーション / スキーマ / クエリ | PostgreSQL、Prisma/SQLAlchemy、制約設定 |
| **`Infra`** | 🔘 `#7F8C8D` | クラウド / デプロイ / 外部連携 / CI | Render、Google Drive/Dropbox連携、Actions |
| **`Architecture`** | 🟦 `#2980B9` | システム全体構造 / 要件定義 / 共通仕様 | 設計書、C4モデル、リポジトリ構成 |

---

## 🚀 使い方

### 必要な環境変数
- `LINEAR_API_KEY`: Linear の Personal API Key
- `LINEAR_TEAM_ID` (任意): デフォルトは `bd51e94b-3fa7-4f8c-a771-4fb3ea7e049f`

### 実行コマンド

```bash
# 全 Issue をスキャンして MECE ラベルを自動適用
python src/labeler.py

# ラベル未設定の Issue のみを対象にする場合
python src/labeler.py --only-unlabeled

# 変更内容をシミュレーション確認する場合 (Dry-run)
python src/labeler.py --dry-run
```
