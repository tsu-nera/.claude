# linux-gui gaps

- 2026-11-04 Mixxx: 引数で渡した2曲がどのデッキに載ったか確認したい / niri の screenshot-window で目視 / Mixxx のデッキ状態を読む手段（記録用マッピングのログ出力が動けば代替できる）
- 2026-11-04 Mixxx: コントローラー操作が画面の fader/tempo に反映されたか確認 / niri screenshot-window を目視 + --controller-debug ログ照合 / Mixxx の ControlObject 値（volume・rate 等）を外から読む口
- 2026-11-15 Mixxx: Library の「オートDJ」を選ぶ・全画面化（Qt で AT-SPI にボタンが出ない） / niri focus + dotool key f11 + 全画面時の座標クリック / Mixxx の controller 経由（[AutoDJ],enabled 等）で GUI を通さず操作する道
- 2026-11-24 fcitx5-mozc: 変換候補の確認 / ghostty(cat) で fcitx5-remote -o → wtype denken → space → スクショしたが何も出ず断念(ユーザーが手で検証) / IME 経由の入力を agent から確認する手段（fcitx5 の DBus InputContext で ProcessKeyEvent する等）
