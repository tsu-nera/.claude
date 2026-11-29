---
name: create-issue
description: 会話の内容から GitHub Issue を作成する。既定はやることが明確な Issue（変更対象と Acceptance Criteria つき）。本人が議論待ちの構想として頼んだ時だけ draft（inbox）。「issue立てて」「issueにして」「起票して」で起動。
user-invocable: true
allowed-tools: Bash, Read, Grep, Glob
---

# Issue作成スキル

**Issue 作成の唯一の入口。** 生 `gh issue create` は hook で deny される。

Issue は「やること」を管理する場所。気づき・感想は Issue にしない。

## Step 0: ready か draft か

既定は **ready**: 変更対象と Acceptance Criteria を書き切れるものだけ起票する。書き切れないなら:

- 調べれば書けるなら、その場で調べて書き切る
- 判断の前提・知見なら memory、経緯なら journal に残す
- やる価値が見合わないなら、却下と理由をユーザーに返す

**draft** は、本人が「議論待ち」「あとで詰める」と明示して構想の起票を頼んだ時だけ。agent が自分の判断で draft を選ばない（「迷ったら draft」・調査の副産物・follow-up の退避先にしない。2026-10 に xchain-arb で即日 close の inbox が量産された）。「とりあえず」だけでは draft にせず、ready で書き切れるか先に確かめる。

## Step 1: 本文を書いて作成

- **ready**: `references/ready.md` を読んでから書く。下流の `issue-to-pr` / codex が自走できる粒度・format・`autopilot` 判定はそこにある。
- **draft**: 探索で書き足さず、会話で出たことだけ書く。`--mode draft --label inbox` で作る（`autopilot` は付けられない）。本文:

```markdown
## 背景 / 目的
## 決めること
- [ ] （未決の論点。全部埋まったら変更対象と AC を書いて ready に書き換え、inbox を外す）
## これまでに出た案・制約
```

## 引数

`$ARGUMENTS` から抽出:
- `--repo=owner/repo`（省略時は `gh repo view --json nameWithOwner -q .nameWithOwner`）
- `--label=<label>`（複数可）
- それ以外のテキスト: Issue 内容の補足
