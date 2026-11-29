---
name: android-home-screen
description: スマホ（xiaomi・bv5200）のホーム画面を Lawnchair のバックアップ経由で整理する。2ページ目のフォルダを使用頻度とカテゴリで組み直し、1ページ目に上げる候補と削除候補を出す。「ホーム画面を整理して」「フォルダ整理して」「アプリを並べ直して」「月1のホーム整理」、新しく入れたアプリをフォルダに入れたい時に使う。adb の一般的な操作は android-adb を先に読む。
---

# ホーム画面の整理

adb の操作は android-adb、端末の癖は `~/repo/agent-private/infra/phones.md` を先に読む。

## 持ち分（本人の決定、2026-11-29）

- agent が触るのは **2ページ目（`screen=1`）のフォルダとその中身だけ**。1ページ目・3ページ目以降・ドックは本人のもの。1ページ目は候補を一覧で出すまで
- 2ページ目のフォルダには、本人のページに置いてあるアプリを入れない（`apply_page2.py` が除く）
- 今年一度も使っていないアプリはフォルダから外し、削除候補として本人に出す（消すのは本人が決めてから）
- 回すのは月1回、本人がスマホを PC につないで頼んだ時。無人では回さない（復元に画面操作とロック解除が要る）

## 手順

Lawnchair の package は端末で違う（bv5200 `app.lawnchair`、xiaomi `app.lawnchair.play`）。以下 `$PKG`。

1. **今の配置を書き出す。** 毎回スマホの今の配置を土台にし、前回の配置案から作り直さない（本人が手で直した分が消える）
   ```
   adb shell am start -n $PKG/app.lawnchair.ui.preferences.PreferenceActivity
   ```
   サブページ（「ドック」など）で開くことがあるので、`一般設定` が見えなければ BACK。右上のメニュー（clickable の一番右上）→ `scripts/tap.sh '^バックアップを作成'` → `'^作成\|'` → `'^保存\|'`。`/sdcard/Download/Lawnchair_Backup ...lawnchairbackup` を pull
2. **使用頻度を取る。**
   ```
   adb shell dumpsys usagestats > us.txt
   adb shell cmd package query-activities --components -a android.intent.action.MAIN -c android.intent.category.LAUNCHER > launchables.txt
   python3 -I scripts/usage.py us.txt launchables.txt apps.json
   ```
   列は月の起動回数・月の使用分・年の起動回数・最後に使った日。`1970-01-01` と `-` は今年未使用
3. **フォルダの案を作る**（`spec.json`: `[["名前", ["pkg", ...]], ...]`）。設定作業で一時的に回数が増えたアプリ（Syncthing・Dawarich など）は頻度で判断しない。Google 検索は検索バーがあるので置かない
4. **2ページ目だけ作り直す。**
   ```
   python3 -I scripts/apply_page2.py cur.lawnchairbackup spec.json apps.json new.lawnchairbackup
   ```
   出力の `used_but_unplaced` が空になるまで spec を直す。`zip` コマンドは iiyama に無い
5. **戻す。** `/sdcard/Download/` に push → メニュー → `バックアップから復元` → ファイル → `復元`。復元は設定ごと置き換えるので、書き出してから復元までの間に本人が触った分は消える
6. **確かめる。** HOME してから `ui.sh` でフォルダ名を読み、フォルダを1つ開いて中身を見る

## 落とし穴

- ページ送りのスワイプは、上の At a Glance の上でやると At a Glance のページが変わるだけ。アイコンの行の境目（bounds の y の境）で横に短く（200ms）スワイプする。アイコンの上から長くスワイプするとアプリが起動することがある
- DB の `title` は Lawnchair がアプリ名で上書きするので package 名でよい。フォルダの `title` はそのまま出る
- `favorites` の `container`: -100=ホーム、-101=ドック、正の値=フォルダの `_id`。ドックの位置は `screen` と `cellX` の両方
- ドックを非表示にすると検索バーも消える
- adb install できない端末（HyperOS）は Play ストアの早期アクセス版 `app.lawnchair.play` を入れる
