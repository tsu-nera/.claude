---
skill: task-to-merge
description: Issue不要。チャットで渡したタスク記述か仕様の md ファイルを起点に、設計→実装→PR作成→独立レビュー→merge まで人間の確認なしで自走する。issue-to-merge の Issue なし版（Issue を増やさないための入口）。「issueを立てずに実装からmergeまでやって」「この md の仕様で merge まで」のように、Issueは無いが設計判断ごと委任してmergeまで一気に進めたい時に使う。手元に実装済みの未コミット変更がある場合は /pr-merge を使うこと。
user-invocable: true
---

# Task to Merge

Issue を立てずに `/issue-to-merge` の経路へ載せる入口。手順の正本は issue-to-merge で、ここに書くのは仕様の作り方だけ。

## 使い方
`/task-to-merge <タスクの説明 | 仕様 md のパス>`

## Instructions for Claude:

1. 仕様を自己完結した Markdown にする。worker は会話も memory も持たずにこれだけで実装するので、目的・変更対象の見当・設計方針・完了条件を書く。
   チャットの文脈から書き起こしたら `~/.local/share/tasks/<repo>/<YYYYMMDD>-<slug>.md` に保存する（repo 内には置かない。`~/.claude` は public なので置かない）。
   md のパスを渡されたらその中身を使う。要件が読めなければ尋ねて止まる。
2. `/issue-to-merge --spec <仕様本文>` を **Skill ツールで**起動する。本文はファイルの中身そのもの（パスは worker に無い）。
   Skill で呼ぶのは、require-merge-gate hook が issue-to-merge の起動を見て merge-gate なしの merge を止めるため。
   実行場所の振り分け・merge-gate・AC 改訂・エスカレーション・完了報告はすべて issue-to-merge に従う。
