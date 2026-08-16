# Jules 指示用プロンプト

Jules で本リポジトリ (`applyuser160/linear-mece-labeler`) を用いて日次/定期実行する場合のプロンプト集です。

---

## 1. Jules 単発実行プロンプト

```markdown
# Linear Issue MECE 自動ラベリングの実行依頼

## 目的
Linear のチーム内の全 Issue をスキャンし、ラベルが未付与または古い表記の Issue を検知して、MECE（作業種別 Type + 対象領域 Domain）な分類ラベルを自動付与・更新してください。

## 実行手順
1. 環境変数 `LINEAR_API_KEY` を使用して Linear GraphQL API に接続できることを確認してください。
2. 以下の Python コマンドを実行してラベルの同期・Issue への自動適用を行ってください：
   ```bash
   python src/labeler.py
   ```
3. 実行ログを確認し、新規にラベルが付与・更新された Issue の件数と変更内容のサマリー（Type/Domain ごとの件数）を報告してください。
```

---

## 2. Jules 定期スケジュール（Recurring Task）設定用プロンプト

```markdown
以下の条件で定期タスク（Recurring Task）を設定してください：

- **対象リポジトリ**: `applyuser160/linear-mece-labeler`
- **実行コマンド**: `python src/labeler.py`
- **スケジュール**: 毎日 09:00 (JST)
- **タスク内容**:
  毎朝 Linear 上の Issue を自動スキャンし、MECE ラベル（Type: Feature/Bug/Improvement/Security/Documentation/DevOps/Research, Domain: Frontend/Backend/Database/Infra/Architecture）を適用して最新の状態に維持してください。
```
