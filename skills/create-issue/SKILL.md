---
name: create-issue
description: 会話の内容から GitHub Issue を作成する。既定はやることが明確な Issue（変更対象と Acceptance Criteria つき）。本人が議論待ちの構想として頼んだ時だけ draft（inbox）。「issue立てて」「issueにして」「起票して」で起動。
user-invocable: true
allowed-tools: Bash, Read, Grep, Glob
---

# Issue作成スキル

Issue 作成の唯一の入口（生 `gh issue create` は hook で deny される）。作成は必ず:

```bash
~/.claude/bin/create-issue.sh [--mode draft] [--repo <owner/repo>] --title "<タイトル>" --body-file <path> --label <label>...
```

public リポジトリの Issue は全世界に公開される。会話の文脈を写すとき、気分・お金・健康の具体値を書かない。書く必要があるなら private リポジトリに立てる。

## ready（既定）

変更対象と Acceptance Criteria を書き切れるものだけ起票する。**`references/ready.md` を読んでから書く。**

「ユーザー判断」「本人決定」と書くのは、本人がその判断を会話で明言した時だけ。agent の推奨に異論が出なかった、別件で「進めて」と言われた、は決定ではない。未決定なら「未決定（agent の推奨: …）」と書く。

書き切れないなら起票しない。調べれば書けるならその場で調べて書き切る。判断の前提・知見は memory に残す（gtd では経緯を journal に）。価値が見合わなければ却下と理由を返す。「とりあえず」「メモ」と言われても同じ。

## draft

本人が「議論待ち」「あとで詰める」と明示して構想の起票を頼んだ時だけ。agent が自分の判断で選ばない（迷った時・調査の副産物・follow-up の退避先にしない）。`--mode draft --label inbox` で作る。

「決めること」には**本人が決める論点だけを、答えられる問いの形で**書く（候補があれば添える）。調べれば分かること・agent が決めてよいことは起票前に片付ける。探索で書き足さず、会話で出たことだけ書く。

```markdown
## 背景 / 目的
## 決めること
- [ ] （問い。決まったら [x] にして「→ 答え（本人 MM-DD）」を同じ行に足す）
## これまでに出た案・制約
```

全部 [x] になったら、ready.md に従って同じ Issue を書き換え（答えは「方針」へ畳む）、`inbox` を外す。`inbox` が付いたまま実装に入らない。
