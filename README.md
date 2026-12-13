# PECO UNION（QMK / Vial）

PECO70_SPLIT を一体型にしたキーボード、PECO UNION のファームウェアです。MCU は Seeed XIAO RP2040 Plus、QMK（vial-qmk）です。
キー配置・レイヤー・コンボ・マクロ・タップダンスは PECO70_SPLIT（ZMK）と同じです。

## ファームウェア

GitHub の **Actions** →「Build PECO UNION Vial firmware」の最新の実行 → Artifacts から、付けているトラックボールのセンサーに合うものをダウンロードします。

| ファイル | センサー |
|---|---|
| `peco_union_vial_pmw3360.uf2` | PMW3360（8 ピン FFC の PMW3360 ブレイクアウト） |
| `peco_union_vial_pmw3610.uf2` | PMW3610 |

書き込み: XIAO のリセットボタンを素早く 2 回押すと `RPI-RP2` ドライブが出るので、`.uf2` をコピーします。

Vial のロック解除は、左上のキー（0,0）と左手 3 段目の右端（2,6、Base の G）を同時に押します。

## マトリクスとピン（XIAO RP2040 Plus）

6 行 × 13 列、ダイオードは COL2ROW です。キーは 77 個です。

- Row4: Col7 は使いません。
- Row5: 13 列すべて使います。
- PECO70_SPLIT の右手親指列の先頭キー（ZMK の 62 番）は、Row4 の Col8 にあります。
- PECO70_SPLIT で追加した最下段のキーは次のように割り当てています。
  - 左手の ZMK 71〜74 → Row5 の Col0〜Col3
  - 右手の ZMK 75〜77 → Row5 の Col7〜Col9（右手 Col6 の 78 番は 14 列目がないので、なし）
  - 初期値は Base が Space、ほかのレイヤーは透過です

| 信号 | パッド | GPIO | 信号 | パッド | GPIO |
|---|---|---|---|---|---|
| Col0 | D0 | GP26 | Row0 | D22 | GP15 |
| Col1 | D19 | GP5 | Row1 | D4 | GP6 |
| Col2 | D1 | GP27 | Row2 | D23 | GP16 |
| Col3 | D20 | GP13 | Row3 | D5 | GP7 |
| Col4 | D2 | GP28 | Row4 | D24 | GP17 |
| Col5 | D21 | GP14 | Row5 | D25 | GP10 |
| Col6 | D3 | GP29 | Enc1_A | D27 | GP8 |
| Col7 | D17 | GP23 | Enc1_B | D26 | GP9 |
| Col8 | D16 | GP22 | NCS | D6 | GP0 |
| Col9 | D15 | GP19 | MOTION | D7 | GP1（未使用。センサーは定期的に読み出し） |
| Col10 | D14 | GP20 | SCLK | D8 | GP2 |
| Col11 | D13 | GP21 | MISO | D9 | GP4 |
| Col12 | D12 | GP18 | MOSI | D10 | GP3 |

## トラックボール

- **PMW3360**: QMK 本体の `pmw3360` ドライバを、ハードウェア SPI（SPI0、MOSI と MISO が別のピン）で使います。
- **PMW3610**: データ線が 1 本（SDIO）なので、MISO の線（GP4）で読み書きします（`pmw3610_sdio.c`）。MOSI（GP3）は使わず、入力のままです。
- 動きの処理は PECO70_SPLIT の右手トラックボールと同じです。
  - 普段はカーソルとして動き、動かすとマウスレイヤー（14）が自動で入ります。
  - マウスレイヤーは、マウスボタンを離してから 300ms 後、またはほかのキーを押すと切れます。
  - `LT(13, MS_BTN3)` を押している間は、スクロール（移動量 1/32）になります。
- 回転は `ROT+` / `ROT-` キーで 15° ずつ変わります。初期値は 255° で、設定はキーボードに保存されます。
- 速度（`TRACKBALL_CPI`、既定 800）と鏡写しの補正（`TRACKBALL_INVERT_X` / `_Y`）は `keyboards/peco_union/config.h` で変えられます。

## キーマップの元データ

`keymaps/vial/keymap_data.h` は、`tools/peco2vial.py` で PECO70_SPLIT の `config/peco70.keymap` から生成しています。

```sh
python3 tools/peco2vial.py ../PECO70_SPLIT/config/peco70.keymap keyboards/peco_union/keymaps/vial
python3 tools/gen_layout.py      # keyboard.json と vial.json
```

- コンボ（98 個）・タップダンス・マクロは Vial の初期値として書き込まれ、Vial で編集できます。初回起動時と「Reset EEPROM」のときに書き込まれます。
- ZMK の `layers = <...>` 付きのコンボは、同じレイヤーでだけ効くようにしています。
- ZMK の `macro_01`〜`macro_09`（パスワードのような文字列）は公開リポジトリに載せないため、中身を空にしています。Vial のマクロ M4〜M12 に入力してください（キーボード本体にだけ保存されます）。
- ZMK キーマップの BT / 出力切り替えなど、有線の QMK では意味のないキーは `KC_NO` にしています。

## ブートローダーに入る（ブートマジックキー）

ROW0/COL1（左側）または ROW0/COL7（右側）のキーを押したまま USB を接続すると UF2 ブートローダーに入ります（QMK Bootmagic、`keyboards/peco_union/peco_union.c`）。このとき EEPROM も消去され、Vial で変更したキーマップは初期状態に戻ります。
