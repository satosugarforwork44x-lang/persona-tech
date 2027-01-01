# persona-tech

**日本語** · [English](README.en.md) · [Deutsch](README.de.md)

技術系の Web サイト・アプリの性格（誰が使うか、データ、配り方、置き換えるもの など）を最初に調べ、188 人の雛形から合う人物像（ペルソナ）だけを選んで、使いにくい所を数えた事実から見つけて優先度をつけるためのスキルです。CAE・計算ツール、測定データの解析、ファイルの変換、ダッシュボード、技術文書、社内の業務フローに使えます。

姉妹スキル [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation)（一般の利用者向け）と同じ形で、技術系の道具に合わせています。事業の案件を審査する [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz) は、技術的な懸念の指摘にこのスキルの雛形を使います。

## 効果

- **多面的な視点**：188 種類の雛形から、製品の性格に合う人だけを選ぶ。付属の例では、設計者だけが使う道具で 51 人、大学の研究室で 95 人、計算ツールで 99 人、顧客向けの SaaS で 133 人
- **トークンの削減**：画面の事実はスクリプトで数え、その結果だけを読む。有名な公開 Web アプリ（2048）では、ソース 61,277 字に対し測定結果は 1,515 字（約 2.5%）
- **同じ結果**：人の選び方は決まった規則なので、同じ答えなら毎回同じ人が選ばれる（付属の例 4 つで 2 回ずつ確認）。画面の測定も 2 回で一致

測り方と数字の詳細：[docs/EFFECTS.md](docs/EFFECTS.md)（2027-01-01 測定）

## できること

| やること | 中身 |
|---|---|
| アプリの性格を調べて人を選ぶ | 21 の質問（日本語・英語・ドイツ語）に答えると、188 人のうち合う人だけを選ぶ。外した分類と、答えれば増える人も出す。設計者だけの道具なら 51 人、客先向けで規制のある道具なら 133 人（例の 4 つの profile） |
| 人物像を作る | 立場と重み、分野の熟練度、その道具への慣れ、設計の段階（6 段階）、動機（達成・影響・親和）、言語（日本語・英語・ドイツ語）、端末と画面幅、入力のしかた（マウス・キーボードだけ・読み上げ・200 % 拡大）、手元にデータがあるか |
| 画面を数える | 欄・ボタン・タブの数、押せない理由の無いボタン、マウスを置かないと見えない説明、文の長さ、カタカナの割合、説明の無い略語、空の画面、はみ出し・切れた文字、キーボードの焦点（3 言語 × 2 幅） |
| 実際の製品で作業させる | 一人ずつ、その人のやり方（言語、ドイツ語の小数点のコンマ、自分のデータか例か）で作業し、期待と照合 |
| 優先度をつける | 問題（K1〜K27）ごとに、困る人と重みの和（点）を出す。使う人の点と、誤用の危険の点を分ける。仮定の表を先頭に、通った項目と限界も書く |
| 188 人の雛形 | 設計・解析・試験・材料・電気・管理・UX・周辺に、中途・分野の専門家・学生・教授・情報系・ガバナンス・法規・製造・客先・働き方と体、さらに反応・抵抗（批判したいだけの人、旧システムと比べて文句を言う人、ただ乗り など）と誤用（数字を合わせにいく人、AI に貼り付ける人 など）。名前は日本語・英語・ドイツ語 |

## このスキルの考え方

- 人物像は宣伝用の肖像ではなく、**テストのための人**です。
- **数えた事実が先、人物像は後**。人物像の感想だけで問題を言いません（Matthews ほか 2012）。
- 技術者は同じ職種でも一人ひとり違います（Ferguson ほか 2017）。性格より、熟練度・設計の段階・動機・言語で分けます。
- 数字には出典を付け、出典がないものは「仮定」と書きます。重みとしきい値も仮定です。
- **全員を使わない**。最初にアプリの性格を調べ、合う人だけで見ます（`references/app_profile.md`）。
- 反応・抵抗・誤用の人物像は、社会的ジレンマの研究からのたとえです。実在の同僚に当てはめません。批判は、まずテストの例として扱います（`references/resistance.md`）。
- 実在の人（自分・同僚・客先・協力会社）をもとにした人物像は作りません。社内の実データはテスト・画面写真・報告に入れません。

## 使い方

調査データから役割を作るときは、先に [persona-builder](https://github.com/satosugarforwork44x-lang/persona-builder) で設計用の人物像を作り、`export_spec.py --target tech` で spec に書き出せます。目的ごとの確認マーカーは、アダプタが画面から読み取れる形にしておきます（`references/persona_schema.md` の「Adapter markers」）。


スキルとして使う場合は、このリポジトリのフォルダをそのまま Claude のスキルとして追加します（`SKILL.md` が入口です）。

スクリプトだけを使う場合：

```bash
pip install playwright && playwright install chromium
python3 scripts/check_docs.py      # README・SKILL と実物（パス・件数）の一致を確認
cd examples && ./selftest.sh        # デモで一通り動かす（レポートは /tmp/pt-selftest）
```

自分の製品で使うときの流れ：

1. アプリの性格を答える：`python3 scripts/profile_app.py --questions --lang ja` で質問を見て `profile.json` を書く（`examples/profiles/` が見本）
2. `python3 scripts/profile_app.py profile.json -o selection.json --md SELECTION.md --spec spec.json`（合う人の一覧と、仕様の下書き）
3. `examples/presets/` から近い種類の作業と期待を `spec.json` に足し、`python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
4. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
5. 製品に合わせて `adapter.py` を書く（`examples/adapter_demo.py` が見本）
6. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`（`--control` を付けてもう一度回すと、製品をわざと壊し、期待が誤りに気づけるかを確かめられる）
7. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json --review review.json -o SCORE.md`（問題・合格・未確認・予想との差・代わりに決めたこと）

## 構成

| パス | 内容 |
|---|---|
| `docs/EFFECTS.md` | 効果の測り方と結果 |
| `SKILL.md` | 手順と規則 |
| `references/persona_schema.md` | 人物像の項目（役割・人物像・数えた事実の 3 層）、手で書くべき端の人物像 |
| `references/app_profile.md` | アプリの性格の質問（日本語・英語・ドイツ語）と、人を選ぶ決まり |
| `references/roster.md` | 188 人の雛形（日本語・英語・ドイツ語） |
| `references/resistance.md` | 反応・抵抗・誤用の人物像と、もとにした研究（社会的ジレンマ）、製品に要るもの |
| `references/issues.md` | 問題の印 K1〜K27、数え方、しきい値、困る人 |
| `references/expertise.md` | 熟練度、設計の段階、動機、技術者の多様さ |
| `references/language.md` | 日本語・英語・ドイツ語の読む速さ、読みやすさ、小数点、長い複合語 |
| `references/domains.md` | 製品の種類ごとの出発点（CAE・計算・測定・変換・ダッシュボード・文書・業務フロー・試験計画） |
| `references/assumptions.md` | 仮定と出典 |
| `references/pitfalls.md` | つまずきやすい点（ヘッドレスブラウザの言語、小数点のコンマ、隠れたタブ、実データの混入など） |
| `references/verification.md` | 審査そのものの確かめ方（先に予想を書く、わざと壊す、手で確かめ直す、代わりに決めたことを出す） |
| `references/report.md` | 報告と ToDo の型 |
| `references/bibliography.md` | 文献一覧（PDF は著作権のため含めない） |
| `scripts/` | 人を選ぶ・生成・計測・作業・点数（Python。選ぶ・生成・点数は標準ライブラリのみ） |
| `examples/roster.json` | 188 人の雛形（機械で読む形。当てはまる条件・立場・反応と対策つき） |
| `examples/profiles/` | アプリの性格の見本 4 つ（設計者だけ〜客先向けで規制あり） |
| `examples/presets/` | 上の 8 種類の仕様の雛形 |
| `examples/` | 動作確認用の小さなデモ（3 か国語の、はりのたわみ計算。わざと 2 つ欠点を残してある）、仕様、アダプタ、画面の並び、手で確かめた事実、端の人物像、自己テスト |

## Claude にスキルとして登録する

```bash
python3 scripts/build_skill.py          # SKILL.md を点検し dist/persona-tech.skill を作る
python3 scripts/build_skill.py --check  # 点検だけ
```

- **Claude（アプリ）**：`dist/persona-tech.skill` をスキルとして追加します（組織でアップロードが許可されている場合）。同じ名前のスキルは丸ごと置き換わります。
- **Claude Code**：zip を展開し、`persona-tech/` フォルダを `~/.claude/skills/`（自分用）またはプロジェクトの `.claude/skills/` に置きます。
- 点検する項目：`name` は英小文字・数字・ハイフンで 64 字以内、`description` は 1,024 字以内で山かっこを含まない。`.git`・`dist`・キャッシュは同梱しません。

## 限界

- 人物像は実際の利用者の代わりにはなりません。直す前と後で、本当の利用者 3〜5 人に同じ作業をしてもらうのが確かめ方です。
- 数えるのは、開いた画面と押したタブだけです。計算したあとの画面は、画面の並び（routes）かアダプタに手順を書く必要があります。
- 点数は重みとしきい値で変わります。感度の確かめ（`references/assumptions.md`）を一緒に出してください。

## ライセンス

MIT（`LICENSE` を参照）。`references/bibliography.md` に挙げた論文は含みません。
