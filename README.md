# persona-tech

**日本語** · [English](README.en.md) · [Deutsch](README.de.md)

技術者（設計・解析・試験・品質）と UX の人を中心にした、出典にもとづく人物像（ペルソナ）を作り、技術系の Web サイト・アプリの使いにくい所を、数えた事実から見つけて優先度をつけるためのスキルです。CAE・計算ツール、測定データの解析、ファイルの変換、ダッシュボード、技術文書、社内の業務フローに使えます。

姉妹スキル [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation)（一般の利用者向け）と同じ形で、技術系の道具に合わせています。

## できること

| やること | 中身 |
|---|---|
| 人物像を作る | 立場と重み、分野の熟練度、その道具への慣れ、設計の段階（6 段階）、動機（達成・影響・親和）、言語（日本語・英語・ドイツ語）、端末と画面幅、入力のしかた（マウス・キーボードだけ・読み上げ・200 % 拡大）、手元にデータがあるか |
| 画面を数える | 欄・ボタン・タブの数、押せない理由の無いボタン、マウスを置かないと見えない説明、文の長さ、カタカナの割合、説明の無い略語、空の画面、はみ出し・切れた文字、キーボードの焦点（3 言語 × 2 幅） |
| 実際の製品で作業させる | 一人ずつ、その人のやり方（言語、ドイツ語の小数点のコンマ、自分のデータか例か）で作業し、期待と照合 |
| 優先度をつける | 問題（K1〜K18）ごとに、困る人と重みの和（点）を出す。仮定の表を先頭に、通った項目と限界も書く |
| 100 人の雛形 | 設計・解析・試験・材料・電気・管理・UX・周辺の 100 人。名前は日本語・英語・ドイツ語 |

## このスキルの考え方

- 人物像は宣伝用の肖像ではなく、**テストのための人**です。
- **数えた事実が先、人物像は後**。人物像の感想だけで問題を言いません（Matthews ほか 2012）。
- 技術者は同じ職種でも一人ひとり違います（Ferguson ほか 2017）。性格より、熟練度・設計の段階・動機・言語で分けます。
- 数字には出典を付け、出典がないものは「仮定」と書きます。重みとしきい値も仮定です。
- 実在の人（自分・同僚・客先・協力会社）をもとにした人物像は作りません。社内の実データはテスト・画面写真・報告に入れません。

## 使い方

スキルとして使う場合は、このリポジトリのフォルダをそのまま Claude のスキルとして追加します（`SKILL.md` が入口です）。

スクリプトだけを使う場合：

```bash
pip install playwright && playwright install chromium
cd examples && ./selftest.sh        # デモで一通り動かす（レポートは /tmp/pt-selftest）
```

自分の製品で使うときの流れ：

1. `examples/presets/` から近い種類を選び、`spec.json` を書く（立場・割合・言語・端末・作業・期待。`"roster": "P001"` で 100 人の雛形を使える）
2. `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
3. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
4. 製品に合わせて `adapter.py` を書く（`examples/adapter_demo.py` が見本）
5. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`
6. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json -o SCORE.md`

## 構成

| パス | 内容 |
|---|---|
| `SKILL.md` | 手順と規則 |
| `references/persona_schema.md` | 人物像の項目（役割・人物像・数えた事実の 3 層）、手で書くべき端の人物像 |
| `references/roster.md` | 100 人の雛形（日本語・英語・ドイツ語） |
| `references/issues.md` | 問題の印 K1〜K18、数え方、しきい値、困る人 |
| `references/expertise.md` | 熟練度、設計の段階、動機、技術者の多様さ |
| `references/language.md` | 日本語・英語・ドイツ語の読む速さ、読みやすさ、小数点、長い複合語 |
| `references/domains.md` | 製品の種類ごとの出発点（CAE・計算・測定・変換・ダッシュボード・文書・業務フロー・試験計画） |
| `references/assumptions.md` | 仮定と出典 |
| `references/pitfalls.md` | つまずきやすい点（ヘッドレスブラウザの言語、小数点のコンマ、隠れたタブ、実データの混入など） |
| `references/report.md` | 報告と ToDo の型 |
| `references/bibliography.md` | 文献一覧（PDF は著作権のため含めない） |
| `scripts/` | 生成・計測・作業・点数（Python。生成と点数は標準ライブラリのみ） |
| `examples/roster.json` | 100 人の雛形（機械で読む形） |
| `examples/presets/` | 上の 8 種類の仕様の雛形 |
| `examples/` | 動作確認用の小さなデモ（3 か国語の、はりのたわみ計算。わざと 2 つ欠点を残してある）、仕様、アダプタ、画面の並び、手で確かめた事実、端の人物像、自己テスト |

## 限界

- 人物像は実際の利用者の代わりにはなりません。直す前と後で、本当の利用者 3〜5 人に同じ作業をしてもらうのが確かめ方です。
- 数えるのは、開いた画面と押したタブだけです。計算したあとの画面は、画面の並び（routes）かアダプタに手順を書く必要があります。
- 点数は重みとしきい値で変わります。感度の確かめ（`references/assumptions.md`）を一緒に出してください。

## ライセンス

MIT（`LICENSE` を参照）。`references/bibliography.md` に挙げた論文は含みません。
