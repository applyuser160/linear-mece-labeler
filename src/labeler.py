"""
Linear Issue MECE Labeling & Automation Script
"""

import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error

GRAPHQL_URL = "https://api.linear.app/graphql"
DEFAULT_TEAM_ID = "bd51e94b-3fa7-4f8c-a771-4fb3ea7e049f"

# MECE ラベル体系定義
TYPE_LABELS = {
    "Feature": {
        "color": "#BB87FC",
        "description": "新機能開発・新規要件の実装",
    },
    "Bug": {
        "color": "#EB5757",
        "description": "不具合・バグ・障害の修正",
    },
    "Improvement": {
        "color": "#4EA7FC",
        "description": "既存機能の改善・リファクタリング・最適化・品質向上",
    },
    "Security": {
        "color": "#F2994A",
        "description": "セキュリティ脆弱性対策・認証認可強化・機密情報保護",
    },
    "Documentation": {
        "color": "#27AE60",
        "description": "要件定義書・設計書・仕様策定・ドキュメント作成",
    },
    "DevOps": {
        "color": "#A0522D",
        "description": "CI/CD・インフラ・環境構築・パッケージ整備・ツール作成",
    },
    "Research": {
        "color": "#F2C94C",
        "description": "技術調査・PoC・仕様選定・アイデア検討",
    },
}

DOMAIN_LABELS = {
    "Frontend": {
        "color": "#26B5CE",
        "description": "UI / UX / クライアント画面 / WebAssembly / ルーティング",
    },
    "Backend": {
        "color": "#E67E22",
        "description": "サーバーサイド API / ビジネスロジック / 計算エンジン / データ処理",
    },
    "Database": {
        "color": "#9B59B6",
        "description": "DB設計 / マイグレーション / スキーマ / クエリ最適化",
    },
    "Infra": {
        "color": "#7F8C8D",
        "description": "クラウド / デプロイ / 外部連携 (Drive/Dropbox/Slack) / CI/CD環境",
    },
    "Architecture": {
        "color": "#2980B9",
        "description": "システム全体構造 / アーキテクチャ / C4モデル / 共通仕様",
    },
}


def get_api_key() -> str:
    key = os.environ.get("LINEAR_API_KEY")
    if key:
        return key
    print("Error: LINEAR_API_KEY environment variable is not set.", file=sys.stderr)
    sys.exit(1)


def execute_query(query: str, variables: dict | None = None) -> dict:
    api_key = get_api_key()
    payload = {"query": query}
    if variables:
        payload["variables"] = variables

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=data,
        headers={
            "Authorization": api_key,
            "Content-Type": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.read().decode('utf-8')}", file=sys.stderr)
        sys.exit(1)


def ensure_labels(team_id: str) -> dict[str, str]:
    """Ensure all MECE labels exist and return name -> id mapping."""
    query = """
    query {
      issueLabels {
        nodes {
          id
          name
        }
      }
    }
    """
    res = execute_query(query)
    existing = {l["name"].lower(): l["id"] for l in res.get("data", {}).get("issueLabels", {}).get("nodes", [])}

    label_map = {}
    all_targets = {**TYPE_LABELS, **DOMAIN_LABELS}

    for name, meta in all_targets.items():
        key = name.lower()
        if key in existing:
            label_id = existing[key]
            label_map[name] = label_id
            mutation = """
            mutation UpdateLabel($id: String!, $input: IssueLabelUpdateInput!) {
              issueLabelUpdate(id: $id, input: $input) {
                success
                issueLabel { id name }
              }
            }
            """
            execute_query(
                mutation,
                {
                    "id": label_id,
                    "input": {
                        "name": name,
                        "color": meta["color"],
                        "description": meta["description"],
                    },
                },
            )
        else:
            mutation = """
            mutation CreateLabel($input: IssueLabelCreateInput!) {
              issueLabelCreate(input: $input) {
                success
                issueLabel { id name }
              }
            }
            """
            res = execute_query(
                mutation,
                {
                    "input": {
                        "name": name,
                        "color": meta["color"],
                        "description": meta["description"],
                        "teamId": team_id,
                    }
                },
            )
            created = res.get("data", {}).get("issueLabelCreate", {}).get("issueLabel", {})
            label_map[name] = created.get("id")

    return label_map


def fetch_all_issues(team_id: str) -> list[dict]:
    has_next = True
    after = None
    all_issues = []

    while has_next:
        after_clause = f', after: "{after}"' if after else ""
        query = f"""
        query GetAllIssues($teamId: String!) {{
          team(id: $teamId) {{
            issues(first: 100{after_clause}) {{
              pageInfo {{
                hasNextPage
                endCursor
              }}
              nodes {{
                id
                identifier
                title
                description
                priority
                state {{
                  name
                }}
                project {{
                  id
                  name
                }}
                labels {{
                  nodes {{
                    id
                    name
                  }}
                }}
              }}
            }}
          }}
        }}
        """
        res = execute_query(query, {"teamId": team_id})
        issues_data = res.get("data", {}).get("team", {}).get("issues", {})
        nodes = issues_data.get("nodes", [])
        all_issues.extend(nodes)
        page_info = issues_data.get("pageInfo", {})
        has_next = page_info.get("hasNextPage", False)
        after = page_info.get("endCursor")

    return all_issues


def classify_issue(issue: dict) -> tuple[str, list[str]]:
    """Classify an issue into (Type, [Domains])."""
    title = issue.get("title", "")
    desc = issue.get("description", "") or ""
    proj_name = (issue.get("project") or {}).get("name", "")
    full_text = f"{title} {desc} {proj_name}".lower()

    # 1. Type 判定
    if "[security]" in title.lower() or "脆弱性" in full_text or "ハードコード" in full_text or "cors" in full_text or "パストラバーサル" in full_text:
        chosen_type = "Security"
    elif (
        "[doc-" in title.lower()
        or "要件定義" in title
        or "設計書" in title
        or "adr" in title.lower()
        or "ドキュメント" in title
        or "docstring" in title.lower()
        or "license" in title.lower()
        or proj_name == "要件定義・設計書の形式定義" and ("形式" in title or "ルール" in title)
    ):
        chosen_type = "Documentation"
    elif (
        "ci" in title.lower()
        or "github actions" in full_text
        or "セットアップ" in title
        or "ワークフロー" in title
        or "noxの導入" in title.lower()
        or "カバレッジ閾値" in title
        or "パッケージ基盤" in title
        or "lint コマンド" in title.lower()
        or "new コマンド" in title.lower()
        or "ビルド失敗" in title
    ):
        chosen_type = "DevOps"
    elif (
        "バグ" in full_text
        or "エラー" in title
        or "異常" in title
        or "失敗" in title
        or "できない" in title
        or "不具合" in title
        or "おかしい" in title
        or "取り込まれている" in title
        or "反映されない" in title
        or "存在せず" in title
        or "許容されてしまう" in title
        or "不可能な" in title
        or "修正" in title
    ):
        chosen_type = "Bug"
    elif (
        "調査" in title
        or "選定" in title
        or "アイデア" in title
        or "情報収集" in title
        or "購入" in title
        or "デスク" in title
        or "検討" in title
        or "geminiの活用" in title
        or proj_name == "プライベート用タスク管理"
    ):
        chosen_type = "Research"
    elif (
        "改善" in title
        or "最適化" in title
        or "リファクタリング" in title
        or "高速化" in title
        or "変更" in title
        or "改修" in title
        or "強化" in title
        or "更新" in title
        or "テスト追加" in title
        or "カバレッジ向上" in title
        or "パフォーマンス" in title
    ):
        chosen_type = "Improvement"
    else:
        chosen_type = "Feature"

    # 2. Domain / Layer 判定
    chosen_domains = []
    if any(k in full_text for k in ["db", "データベース", "スキーマ", "テーブル", "クエリ", "sql", "分散してデータ", "[managerun-db]"]):
        chosen_domains.append("Database")

    if any(k in full_text for k in ["ui", "画面", "フロント", "frontend", "wasm", "webassembly", "ルーティング", "カレンダー", "[managerun-frontend]", "nextauth", "css"]):
        chosen_domains.append("Frontend")

    if any(k in full_text for k in ["render", "デプロイ", "docker", "actions", "google drive", "dropbox", "slack", "ci", "github"]):
        chosen_domains.append("Infra")

    if any(k in full_text for k in ["api", "backend", "エンジン", "pyo3", "rust", "rayon", "計算", "解析", "分析", "同期", "インポート", "バッチ", "ロジック", "役", "探索", "将棋", "麻雀", "シミュレーション", "fastapi", "[managerun-api]"]):
        chosen_domains.append("Backend")

    if any(k in full_text for k in ["[doc-", "アーキテクチャ", "要件定義", "設計書", "c4", "adr"]):
        if "Architecture" not in chosen_domains:
            chosen_domains.append("Architecture")

    if not chosen_domains:
        if chosen_type == "Documentation":
            chosen_domains.append("Architecture")
        elif chosen_type == "DevOps":
            chosen_domains.append("Infra")
        else:
            chosen_domains.append("Backend")

    if len(chosen_domains) > 2:
        chosen_domains = chosen_domains[:2]

    return chosen_type, chosen_domains


def run(team_id: str, only_unlabeled: bool = False, dry_run: bool = False):
    print(f"=== Initializing MECE Labels for Team {team_id} ===")
    label_map = ensure_labels(team_id)
    print(f"Labels verified: {list(label_map.keys())}")

    print("\n=== Fetching Issues from Linear ===")
    issues = fetch_all_issues(team_id)
    print(f"Total issues fetched: {len(issues)}")

    update_mutation = """
    mutation UpdateIssueLabels($id: String!, $labelIds: [String!]!) {
      issueUpdate(id: $id, input: { labelIds: $labelIds }) {
        success
        issue {
          identifier
          title
        }
      }
    }
    """

    updated_count = 0
    skipped_count = 0
    changes = []

    for issue in issues:
        existing_labels = [l["name"] for l in issue.get("labels", {}).get("nodes", [])]
        if only_unlabeled and existing_labels:
            skipped_count += 1
            continue

        ctype, cdomains = classify_issue(issue)
        target_labels = [ctype] + cdomains
        target_ids = [label_map[name] for name in target_labels if name in label_map]

        if set(existing_labels) == set(target_labels):
            skipped_count += 1
            continue

        changes.append({
            "identifier": issue["identifier"],
            "title": issue["title"],
            "before": existing_labels,
            "after": target_labels,
        })

        if not dry_run:
            res = execute_query(update_mutation, {"id": issue["id"], "labelIds": target_ids})
            if res.get("data", {}).get("issueUpdate", {}).get("success"):
                updated_count += 1
            else:
                print(f"Failed to update {issue['identifier']}: {res}", file=sys.stderr)
            time.sleep(0.05)
        else:
            updated_count += 1

    print("\n=== Execution Summary ===")
    print(f"Target issues: {len(issues)}")
    print(f"Updated issues: {updated_count}")
    print(f"Unchanged/Skipped: {skipped_count}")

    if changes:
        print("\n=== Sample of Changed Issues ===")
        for c in changes[:10]:
            print(f"- [{c['identifier']}] {c['title'][:40]}")
            print(f"  {c['before']} -> {c['after']}")


def main():
    parser = argparse.ArgumentParser(description="Linear MECE Labeler")
    parser.add_argument("--team-id", default=os.environ.get("LINEAR_TEAM_ID", DEFAULT_TEAM_ID), help="Linear Team ID")
    parser.add_argument("--only-unlabeled", action="store_true", help="Only process issues without labels")
    parser.add_argument("--dry-run", action="store_true", help="Simulate without applying changes")
    args = parser.parse_args()

    run(team_id=args.team_id, only_unlabeled=args.only_unlabeled, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
