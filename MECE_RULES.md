# Linear Issue MECE 分類ルールブック (for Jules / AI Agents)

本ドキュメントは、AI エージェント（Jules 等）が Linear の Issue を分析し、**MECE（Mutually Exclusive, Collectively Exhaustive：漏れなく・重複なく）** にラベルを付与するための公式判断基準です。

---

## 🏷️ ラベル分類体系 (2軸 MECE Matrix)

すべての Issue に対し、以下の **「作業種別 (Type) から 1 つ」+「対象領域 (Domain) から 1〜2 つ」** を選択して付与します。

```mermaid
graph TD
    Issue[Linear Issue] --> Type[軸1: 作業種別 Type<br/>※必須・1つのみ]
    Issue --> Domain[軸2: 対象領域 Domain<br/>※1〜2つ]
    
    Type --> T1[Feature: 新機能]
    Type --> T2[Bug: 不具合修正]
    Type --> T3[Improvement: 改善・最適化]
    Type --> T4[Security: セキュリティ脆弱性]
    Type --> T5[Documentation: 設計書・要件定義]
    Type --> T6[DevOps: CI/CD・インフラ環境]
    Type --> T7[Research: 調査・PoC・アイデア]

    Domain --> D1[Frontend: UI / 画面 / クライアント]
    Domain --> D2[Backend: API / サーバー / エンジン]
    Domain --> D3[Database: DB / スキーマ / SQL]
    Domain --> D4[Infra: クラウド / デプロイ / 外部連携]
    Domain --> D5[Architecture: 全体設計 / 共通仕様]
```

---

## 1. 作業種別 (Type) の判定基準（1つのみ選択）

| ラベル名 | カラー | 判定基準・キーワード | 具体例 |
| :--- | :--- | :--- | :--- |
| **`Feature`** | 🟣 `#BB87FC` | 新規機能の追加、新しい要件の実装、新規連携 | Googleカレンダー同期機能、プラン自動生成、Wasm解析 |
| **`Bug`** | 🔴 `#EB5757` | 不具合、エラー、障害、バグ、予期せぬ挙動の修正 | ビルド失敗エラー解消、ペース異常、ツモアガリ不可修正 |
| **`Improvement`** | 🔵 `#4EA7FC` | 既存機能の改善、リファクタリング、高速化、UI微修正 | DBクエリパフォーマンス改善、コード整理、キャッシュ導入 |
| **`Security`** | 🟠 `#F2994A` | 脆弱性対応、秘密情報の安全管理、認証認可、権限不備 | ハードコード秘密鍵解消、CORS制限、パストラバーサル対応 |
| **`Documentation`** | 🟢 `#27AE60` | 要件定義書、設計書、ADR、仕様書、ドキュメント作成 | システム要件定義書作成、ADR作成、C4モデル設計書 |
| **`DevOps`** | 🟤 `#A0522D` | CI/CD、ビルド設定、パッケージ整備、開発ツール | GitHub Actions構築、リポジトリセットアップ、CLI基盤構築 |
| **`Research`** | 🟡 `#F2C94C` | 技術選定、調査、PoC、アイデア検討、備品購入検討 | 既存ブラウザ調査、エンジン選定、デスク購入 |

> [!IMPORTANT]
> - `high`, `midium`, `low` などの優先度表記は Linear 本体の Priority 属性（Urgent/High/Normal/Low）で管理するため、ラベルとしては付与しません。
> - `[Security]` や `[DOC-*]` などのプレフィックスがある場合は、優先的に対応する Type を適用します。

---

## 2. 対象領域 (Domain) の判定基準（1〜2つ選択）

| ラベル名 | カラー | 判定基準・キーワード | 主な対象 |
| :--- | :--- | :--- | :--- |
| **`Frontend`** | 🔷 `#26B5CE` | UI、画面、フロントエンド、CSS、WebAssembly、ルーティング、NextAuth | 画面実装、UI刷新、Wasmクライアント解析 |
| **`Backend`** | 🔶 `#E67E22` | API、FastAPI、サーバー、Rust/PyO3エンジン、データ分析、計算ロジック | 分析API実装、FIT解析エンジン、並列計算 |
| **`Database`** | 🟪 `#9B59B6` | DB、スキーマ、テーブル、マイグレーション、SQL、分散DB | DBスキーマ制約不足、DBパフォーマンス改善 |
| **`Infra`** | 🔘 `#7F8C8D` | クラウド、デプロイ、Render、Docker、GitHub Actions、Google Drive/Dropbox/Slack連携 | Renderデプロイエラー、外部連携設定 |
| **`Architecture`** | 🟦 `#2980B9` | システム全体アーキテクチャ、C4モデル、設計方針、共通仕様 | C4モデル設計、ADR策定、リポジトリ構成 |

---

## 3. 分類フローチャート（判定手順）

1. **タイトルのプレフィックス確認**:
   - `[Security]` → Type: **`Security`**
   - `[DOC-*]` → Type: **`Documentation`**
2. **タイトル・本文の意味解析**:
   - エラー・バグ・修正 → **`Bug`**
   - 新機能・追加・作成 → **`Feature`**
   - 改善・リファクタリング・最適化 → **`Improvement`**
   - 調査・選定・アイデア → **`Research`**
   - CI・Actions・セットアップ → **`DevOps`**
3. **対象領域 (Domain) の抽出**:
   - 関与するレイヤー（Frontend / Backend / Database / Infra / Architecture）を 1〜2 個抽出
