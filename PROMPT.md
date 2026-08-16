# Jules 指示用プロンプト

Jules（Linear MCP 連携エージェント）に指示するためのプロンプト集です。
Jules はリポジトリ内の [MECE_RULES.md](file:///MECE_RULES.md) を読み込み、Linear MCP ツールを使用して自動でタグ付けを行います。

---

## 1. Jules 単発実行・初回タスク用プロンプト

```markdown
# Linear Issue MECE 自動ラベリングの実行依頼

## 目的
Linear MCP ツールを使用してチーム内の Issue を取得し、本リポジトリの `MECE_RULES.md` に従って、未分類（または不整合な）Issue に MECE な分類ラベルを付与・更新してください。

## 手順
1. リポジトリ内の `MECE_RULES.md` を読み込み、MECE ラベルの分類基準（作業種別 Type: 1つ + 対象領域 Domain: 1〜2つ）を把握してください。
2. Linear MCP ツール（`linear_search_issues` 等）を使用して、チーム内の直近の Issue または未設定の Issue を取得してください。
3. 各 Issue のタイトル・説明・プロジェクト名を分析し、`MECE_RULES.md` に基づいて最適な `Type`（Feature/Bug/Improvement/Security/Documentation/DevOps/Research）と `Domain`（Frontend/Backend/Database/Infra/Architecture）を決定してください。
4. Linear の Issue を更新し、適切なラベルを設定してください。
5. 処理完了後、更新した Issue の一覧と分類結果（Type/Domain ごとの件数内訳）を報告してください。
```

---

## 2. Jules 定期スケジュール（Recurring Task）設定用プロンプト（日次 / 毎朝9時 JST 実行）

```markdown
以下の条件で定期タスク（Recurring Task）を設定してください：

- **対象リポジトリ**: `applyuser160/linear-mece-labeler`
- **スケジュール**: 毎日 09:00 (JST)
- **タスク指示内容**:
  1. Linear MCP ツールを用いてチーム内の Issue を取得してください。
  2. リポジトリ内の `MECE_RULES.md` のルールに従い、ラベルが未付与または古い表記の Issue を検知して最新の MECE ラベル（Type + Domain）に更新してください。
  3. 更新した Issue のサマリーを報告してください。
```
