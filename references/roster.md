# Roster: 188 archetypes for technical sites and apps

Starting point, not an answer: replace domain words, weights and goals with your own sources. Do not use the whole roster at once: `scripts/profile_app.py` picks the archetypes that fit the product from a short app profile (`references/app_profile.md`). Weight: 3 primary (decides with the tool daily), 2 secondary (helps or checks), 1 peripheral (reads or uses rarely). Stage: Cross design stages 1 clarify objectives, 2 functions, 3 requirements, 4 alternatives, 5 evaluate, 6 details. Motive: McClelland & Boyatzis (1982). Stance: `target` design for them, `reviewer` they inspect the product, `persuade` they resist or criticise and must be answered, `guard` they misuse it and must be guarded against (groups S and T: `references/resistance.md`). Machine-readable version with goals, likely issues and applicability: `examples/roster.json`.

## A Design engineering / 設計 / Konstruktion (20)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P001 | 設計・新人（機械系卒） | Design engineer, new (mechanical graduate) | Konstrukteur, neu (Maschinenbau-Absolvent) | 3 | 3,6 | achievement |
| P002 | 設計・新人（電気系卒） | Design engineer, new (electrical graduate) | Konstrukteur, neu (Elektrotechnik-Absolvent) | 3 | 3,5 | achievement |
| P003 | 設計・新人（他分野から異動） | Design engineer, new (moved from another field) | Konstrukteur, neu (aus anderem Fachgebiet) | 3 | 2,3 | achievement |
| P004 | 設計・新人（中途、他業界） | Design engineer, new (mid-career, other industry) | Konstrukteur, neu (Quereinsteiger, andere Branche) | 3 | 3 | affiliation |
| P005 | 設計・新人（院卒、解析経験あり） | Design engineer, new (master's, simulation background) | Konstrukteur, neu (Master, Simulationserfahrung) | 3 | 4,5 | achievement |
| P006 | 設計・中堅（主力製品） | Design engineer, mid-level (core product) | Konstrukteur, erfahren (Kernprodukt) | 3 | 4,5 | achievement |
| P007 | 設計・中堅（派生製品） | Design engineer, mid-level (product variants) | Konstrukteur, erfahren (Varianten) | 3 | 4,5 | achievement |
| P008 | 設計・中堅（周辺部品） | Design engineer, mid-level (peripheral parts) | Konstrukteur, erfahren (Anbauteile) | 3 | 5,6 | achievement |
| P009 | 設計・中堅（統合） | Design engineer, mid-level (integration) | Konstrukteur, erfahren (Integration) | 3 | 4,5 | power |
| P010 | 設計・中堅（取付・実装） | Design engineer, mid-level (mounting, installation) | Konstrukteur, erfahren (Einbau, Montage) | 3 | 5,6 | achievement |
| P011 | 設計・中堅（量産変更） | Design engineer, mid-level (series changes) | Konstrukteur, erfahren (Serienänderungen) | 3 | 6 | achievement |
| P012 | 設計・中堅（専門の部位担当） | Design engineer, mid-level (specialist subsystem) | Konstrukteur, erfahren (Spezial-Baugruppe) | 3 | 4,5 | achievement |
| P013 | 設計・中堅（測定データの解析） | Design engineer, mid-level (measurement analysis) | Konstrukteur, erfahren (Messdatenanalyse) | 3 | 5 | achievement |
| P014 | 設計・リーダー（見積もり窓口） | Design lead (quotation contact) | Entwicklungsleiter (Angebotsphase) | 3 | 1,3 | power |
| P015 | 設計・リーダー（設計審査の議長） | Design lead (design review chair) | Entwicklungsleiter (Vorsitz Design-Review) | 3 | 5 | power |
| P016 | 設計・リーダー（後進の育成） | Design lead (mentoring juniors) | Entwicklungsleiter (Einarbeitung Junioren) | 3 | 1,2,3,4,5,6 | affiliation |
| P017 | 設計・主任（標準化） | Principal engineer (standardisation) | Leitender Ingenieur (Standardisierung) | 2 | 3,6 | power |
| P018 | 設計・材料出身 | Design engineer from materials | Konstrukteur mit Werkstoffhintergrund | 3 | 2,3,5 | achievement |
| P019 | 設計・樹脂出身 | Design engineer from plastics | Konstrukteur mit Kunststoffhintergrund | 3 | 6 | achievement |
| P020 | 設計・金属出身 | Design engineer from metals | Konstrukteur mit Metallhintergrund | 3 | 4 | achievement |

## B Analysis and simulation / 解析・シミュレーション / Berechnung und Simulation (12)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P021 | 解析・構造（他ソフト常用） | Structural analyst (uses other FE software) | Strukturberechner (nutzt andere FE-Software) | 2 | 5 | achievement |
| P022 | 解析・電磁場 | Electromagnetic analyst | Elektromagnetik-Berechner | 2 | 5 | achievement |
| P023 | 解析・流体／音響 | Fluid / acoustic analyst | Strömungs- / Akustikberechner | 2 | 5 | achievement |
| P024 | 解析・新人 | Analyst, new | Berechner, neu | 2 | 5 | achievement |
| P025 | 解析・測定データ専任 | Measurement data specialist | Messdaten-Spezialist | 2 | 5 | achievement |
| P026 | 解析・信号処理 | Signal processing engineer | Signalverarbeitungs-Ingenieur | 2 | 5,6 | achievement |
| P027 | 解析・使用環境（現場条件） | Field conditions analyst | Analyst für Einsatzbedingungen | 2 | 5 | power |
| P028 | 解析・振動騒音 | NVH engineer | NVH-Ingenieur | 2 | 5 | achievement |
| P029 | 解析・先行開発 | Advanced development engineer | Ingenieur Vorentwicklung | 2 | 1,4 | achievement |
| P030 | 解析・計算の速さ担当 | Compute performance engineer | Ingenieur Rechenleistung | 2 | 5 | achievement |
| P031 | 解析・相関の検証 | Correlation engineer (test vs simulation) | Korrelationsingenieur (Versuch vs. Simulation) | 2 | 5 | achievement |
| P032 | 解析・規格（試験方法） | Standards engineer (test methods) | Normen-Ingenieur (Prüfverfahren) | 2 | 3 | power |

## C Test, evaluation and quality / 試験・評価・品質 / Versuch, Prüfung und Qualität (12)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P033 | 試験・技術員 | Test technician | Versuchstechniker | 2 | 5 | affiliation |
| P034 | 試験・専用測定器の担当 | Dedicated instrument operator | Bediener Spezialmessgerät | 2 | 5 | affiliation |
| P035 | 試験・環境（温度・湿度） | Environmental test engineer | Umweltprüf-Ingenieur | 2 | 5 | achievement |
| P036 | 試験・耐久（経時） | Durability test engineer | Dauerlauf-Ingenieur | 2 | 5 | achievement |
| P037 | 品質・監査対応 | Quality engineer (audits) | Qualitätsingenieur (Audits) | 2 | 5,6 | power |
| P038 | 品質・提出書類 | Quality engineer (submission documents) | Qualitätsingenieur (Bemusterungsunterlagen) | 2 | 6 | affiliation |
| P039 | 品質・不具合解析 | Failure analysis engineer | Schadensanalyse-Ingenieur | 2 | 5 | achievement |
| P040 | 試験・ライン検査 | Line inspector | Prüfer Fertigungslinie | 1 | 5 | affiliation |
| P041 | 試験・治具の設計 | Test fixture designer | Konstrukteur Prüfvorrichtungen | 2 | 3,6 | achievement |
| P042 | 試験・官能評価 | Sensory evaluation specialist | Spezialist sensorische Bewertung | 1 | 5 | affiliation |
| P043 | 品質・変更管理 | Change management engineer | Ingenieur Änderungsmanagement | 2 | 6 | power |
| P044 | 試験・新人 | Test engineer, new | Versuchsingenieur, neu | 2 | 5 | achievement |

## D Materials and mechanics / 材料・機構 / Werkstoffe und Mechanik (10)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P045 | 機構・樹脂部品 | Mechanical designer (plastic parts) | Konstrukteur Kunststoffteile | 2 | 6 | achievement |
| P046 | 機構・3D CAD 担当 | 3D CAD designer | 3D-CAD-Konstrukteur | 2 | 6 | achievement |
| P047 | 機構・金型の窓口 | Tooling contact | Ansprechpartner Werkzeugbau | 1 | 6 | power |
| P048 | 材料・樹脂の選定 | Materials engineer (polymer selection) | Werkstoffingenieur (Kunststoffauswahl) | 2 | 2,4 | achievement |
| P049 | 材料・複合材 | Materials engineer (composites) | Werkstoffingenieur (Verbundwerkstoffe) | 2 | 4 | achievement |
| P050 | 材料・購入品の窓口 | Materials contact for bought-in parts | Werkstoff-Ansprechpartner Zukaufteile | 2 | 4 | power |
| P051 | 材料・接着剤 | Adhesives engineer | Klebstoff-Ingenieur | 1 | 6 | achievement |
| P052 | 機構・意匠 | Industrial design engineer | Designingenieur | 2 | 6 | affiliation |
| P053 | 機構・公差設計 | Tolerance engineer | Toleranzingenieur | 2 | 6 | achievement |
| P054 | 材料・新人 | Materials engineer, new | Werkstoffingenieur, neu | 2 | 2 | achievement |

## E Electrical, software and systems / 電気・ソフト・システム / Elektrik, Software und Systeme (8)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P055 | 電気・回路設計 | Circuit designer | Schaltungsentwickler | 2 | 4,5 | achievement |
| P056 | 電気・電源／駆動 | Power / drive engineer | Ingenieur Leistungselektronik / Antrieb | 2 | 3 | achievement |
| P057 | システム・統合 | System integration engineer | Systemintegrations-Ingenieur | 2 | 5 | achievement |
| P058 | システム・配置 | Packaging engineer | Package-Ingenieur | 1 | 3,5 | power |
| P059 | 電気・EMC の窓口 | EMC contact | EMV-Ansprechpartner | 1 | 5 | affiliation |
| P060 | ソフト・組込み | Embedded software engineer | Embedded-Software-Ingenieur | 1 | 5 | affiliation |
| P061 | 電気・新人 | Electrical engineer, new | Elektroingenieur, neu | 2 | 4 | achievement |
| P062 | システム・アーキテクト | System architect | Systemarchitekt | 1 | 1 | power |

## F Management, planning, purchasing, sales / 管理・企画・調達・営業 / Management, Planung, Einkauf, Vertrieb (6)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P063 | 管理・課長 | Engineering manager | Abteilungsleiter Entwicklung | 2 | 5 | power |
| P064 | 企画・商品企画 | Product planner | Produktplaner | 1 | 1 | power |
| P065 | 調達・コスト（VA/VE） | Procurement / cost engineer (VA/VE) | Einkauf / Kostenengineering (VA/VE) | 1 | 4 | power |
| P066 | 営業技術 | Sales engineer | Vertriebsingenieur | 1 | 1 | power |
| P067 | 管理・プロジェクト（PM） | Project manager | Projektleiter | 1 | 1,2,3,4,5,6 | power |
| P068 | 管理・新任マネージャ | New manager | Neue Führungskraft | 1 | 1,2,3,4,5,6 | power |

## G UX, UI, accessibility, information design / UX・UI・アクセシビリティ・情報設計 / UX, UI, Barrierefreiheit, Informationsdesign (20)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P069 | UX リサーチャー | UX researcher | UX-Researcher | 2 |  | affiliation |
| P070 | UX リサーチャー（定量） | UX researcher (quantitative) | UX-Researcher (quantitativ) | 2 |  | achievement |
| P071 | UI デザイナー（業務系） | UI designer (business software) | UI-Designer (Fachanwendungen) | 2 |  | achievement |
| P072 | インタラクションデザイナー | Interaction designer | Interaction Designer | 2 |  | achievement |
| P073 | 情報設計（IA） | Information architect | Informationsarchitekt | 2 |  | achievement |
| P074 | テクニカルライター | Technical writer | Technischer Redakteur | 2 |  | affiliation |
| P075 | UX ライター | UX writer | UX-Writer | 2 |  | affiliation |
| P076 | アクセシビリティ（ロービジョン） | Accessibility specialist (low vision) | Barrierefreiheit (Sehbehinderung) | 2 |  | affiliation |
| P077 | アクセシビリティ（キーボードだけ） | Accessibility specialist (keyboard only) | Barrierefreiheit (nur Tastatur) | 2 |  | affiliation |
| P078 | アクセシビリティ（色覚） | Accessibility specialist (colour vision) | Barrierefreiheit (Farbsehen) | 2 |  | affiliation |
| P079 | データ可視化の専門家 | Data visualisation specialist | Spezialist Datenvisualisierung | 2 |  | achievement |
| P080 | フロントエンド技術者 | Front-end engineer | Frontend-Entwickler | 2 |  | achievement |
| P081 | ソフトの QA | Software QA | Software-QA | 2 |  | achievement |
| P082 | デザインシステム担当 | Design system owner | Verantwortlicher Designsystem | 2 |  | power |
| P083 | ローカライズ | Localisation specialist | Lokalisierungsspezialist | 1 |  | affiliation |
| P084 | 研修担当 | Trainer | Schulungsverantwortlicher | 2 |  | affiliation |
| P085 | ユーザビリティテスト実施者 | Usability test moderator | Usability-Test-Moderator | 2 |  | achievement |
| P086 | サービスデザイナー | Service designer | Service Designer | 1 |  | power |
| P087 | UX 責任者 | Head of UX | UX-Leitung | 2 |  | power |
| P088 | ヘルプ・サポート担当 | Help and support | Hilfe und Support | 1 |  | affiliation |

## H Edge contexts (language, setting, position) / 周辺（言葉・環境・立場） / Randkontexte (Sprache, Umgebung, Position) (12)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P089 | 海外の取引先の技術者（英語で読む） | Customer engineer abroad (reads English) | Ingenieur beim Kunden im Ausland (liest Englisch) | 1 | 5 | power |
| P090 | 外国籍の技術者（第二言語で読む） | Engineer reading in a second language | Ingenieur, liest in Zweitsprache | 2 | 5 | achievement |
| P091 | インターン（学生） | Intern (student) | Praktikant (Student) | 1 |  | affiliation |
| P092 | 休職から復帰 | Returning after leave | Rückkehrer nach Auszeit | 2 | 5 | achievement |
| P093 | 老眼の熟練者 | Senior expert with presbyopia | Erfahrener Experte mit Altersweitsichtigkeit | 2 | 5 | power |
| P094 | スマホでだけ見るレビュー者 | Reviewer on phone only | Prüfer nur am Smartphone | 1 | 5 | power |
| P095 | 小さいノート PC の出張者 | Traveller on a small laptop | Reisender mit kleinem Laptop | 2 | 5 | achievement |
| P096 | 色覚に特性のある技術者 | Engineer with colour vision deficiency | Ingenieur mit Farbsehschwäche | 2 | 5 | achievement |
| P097 | 情報システムの審査担当 | IT security reviewer | IT-Sicherheitsprüfer | 1 |  | power |
| P098 | 協力会社の技術者 | Supplier engineer | Ingenieur beim Zulieferer | 1 | 6 | affiliation |
| P099 | 海外拠点の技術者（英語画面） | Engineer at an overseas site (English UI) | Ingenieur an Auslandsstandort (englische Oberfläche) | 1 | 5 | achievement |
| P100 | 再雇用の相談役 | Re-hired senior adviser | Wiederbeschäftigter Seniorberater | 1 | 5 | power |

## I Mid-career hires / 中途・転職 / Quereinsteiger und Wechsler (8)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P101 | 同業他社から来た設計者（前の会社の道具に慣れている） | Design engineer from a competitor (used to their tools) | Konstrukteur vom Wettbewerber (an dessen Werkzeuge gewöhnt) | 3 | 4,5 | achievement |
| P102 | 医療機器から来た技術者 | Engineer from medical devices | Ingenieur aus der Medizintechnik | 2 | 3,5 | achievement |
| P103 | 半導体から来た技術者 | Engineer from semiconductors | Ingenieur aus der Halbleiterbranche | 2 | 5 | achievement |
| P104 | 化学メーカーから来た技術者 | Engineer from the chemical industry | Ingenieur aus der chemischen Industrie | 2 | 2,3 | achievement |
| P105 | 海外から来た技術者（日本語は第二言語） | Engineer hired from abroad (Japanese as a second language) | Aus dem Ausland eingestellter Ingenieur (Japanisch als Zweitsprache) | 2 | 3,5 | affiliation |
| P106 | 他社の CAE に慣れた解析者 | Analyst used to another vendor's CAE | Berechner, an fremde CAE-Software gewöhnt | 2 | 5 | achievement |
| P107 | 研究職から開発へ移った人 | Researcher moved into development | Aus der Forschung in die Entwicklung gewechselt | 2 | 2,4 | achievement |
| P108 | 製造現場から設計へ移った人 | Moved from the shop floor into design | Aus der Fertigung in die Konstruktion gewechselt | 3 | 6 | affiliation |

## J Domain experts / 分野の専門家 / Fachexperten (10)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P109 | 情報（計算機科学）の専門家 | Computer scientist | Informatiker | 1 | 5 | achievement |
| P110 | 電気電子の専門家 | Electrical and electronics expert | Experte für Elektrotechnik und Elektronik | 1 | 5 | achievement |
| P111 | 物理（音響・振動）の専門家 | Physicist (acoustics, vibration) | Physiker (Akustik, Schwingungen) | 1 | 5 | achievement |
| P112 | 物理（固体・磁性）の専門家 | Physicist (solid state, magnetism) | Physiker (Festkörper, Magnetismus) | 1 | 5 | achievement |
| P113 | 化学（高分子）の専門家 | Polymer chemist | Polymerchemiker | 1 | 5 | achievement |
| P114 | 化学（接着・表面）の専門家 | Chemist (adhesion, surfaces) | Chemiker (Kleben, Oberflächen) | 1 | 5,6 | achievement |
| P115 | 生化学・生物の専門家 | Biochemist / biologist | Biochemiker / Biologe | 1 | 5 | achievement |
| P116 | 機械力学（振動・強度）の専門家 | Expert in engineering mechanics (vibration, strength) | Experte für Technische Mechanik (Schwingung, Festigkeit) | 1 | 5 | achievement |
| P117 | 統計の専門家 | Statistician | Statistiker | 1 | 5 | achievement |
| P118 | 数値解析（応用数学）の専門家 | Numerical analyst (applied mathematics) | Numeriker (angewandte Mathematik) | 1 | 5 | achievement |

## K Students / 学生 / Studierende (5)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P119 | 修士の学生（研究で道具を使う） | Master's student (uses the tool for research) | Masterstudent (nutzt das Werkzeug in der Forschung) | 2 | 4,5 | achievement |
| P120 | 博士の学生（手法を論文に書く） | Doctoral student (writes the method into a paper) | Doktorand (beschreibt die Methode in einer Veröffentlichung) | 2 | 5 | achievement |
| P121 | 高専の学生 | Technical college student (kosen) | Student einer technischen Fachschule (Kōsen) | 1 | 3 | affiliation |
| P122 | 学部の卒業研究生 | Undergraduate thesis student | Bachelorand | 1 | 3,5 | achievement |
| P123 | 留学生（英語で読む） | International student (reads in English) | Internationaler Student (liest auf Englisch) | 1 | 5 | affiliation |

## L Professors and researchers / 教授・研究者 / Professoren und Forschende (4)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P124 | 専門分野の教授 | Professor in the field | Professor im Fachgebiet | 1 | 1,5 | power |
| P125 | 査読者の目で見る研究者 | Researcher reviewing like a referee | Forschende mit Gutachterblick | 1 | 5 | power |
| P126 | 共同研究先の研究者 | Researcher at a partner institute | Forschende am Partnerinstitut | 1 | 4,5 | affiliation |
| P127 | 公的研究機関の研究員 | Researcher at a public research institute | Forschende an einem öffentlichen Forschungsinstitut | 1 | 5 | achievement |

## M IT, data and compute / 情報系（データ・計算基盤・運用） / IT, Daten und Rechenbetrieb (8)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P128 | データエンジニア（取り込み・形式の変換） | Data engineer (ingest, format conversion) | Data Engineer (Datenimport, Formatumwandlung) | 2 | 6 | achievement |
| P129 | バックエンド・バッチ処理の技術者 | Backend and batch engineer | Backend- und Batch-Entwickler | 2 | 6 | achievement |
| P130 | CAE の計算基盤の担当（計算サーバー・ジョブ管理） | CAE compute infrastructure (servers, job scheduling) | CAE-Recheninfrastruktur (Server, Job-Verwaltung) | 2 | 6 | power |
| P131 | データサイエンティスト | Data scientist | Data Scientist | 2 | 5 | achievement |
| P132 | ML エンジニア | ML engineer | ML-Ingenieur | 1 | 5,6 | achievement |
| P133 | 運用（DevOps・SRE） | Operations (DevOps, SRE) | Betrieb (DevOps, SRE) | 2 | 6 | power |
| P134 | 社内ツールの保守を引き継ぐ開発者 | Developer inheriting an internal tool | Entwickler, der ein internes Werkzeug übernimmt | 2 | 6 | achievement |
| P135 | API で連携させる自動化担当 | Automation engineer connecting via API | Automatisierer, der über Schnittstellen anbindet | 2 | 6 | achievement |

## N Governance (security, access, records) / ガバナンス（セキュリティ・権限・記録） / Governance (Sicherheit, Berechtigungen, Aufzeichnungen) (8)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P136 | 情報セキュリティの担当（データの持ち出し） | Information security officer (data leaving) | Informationssicherheitsbeauftragter (Datenabfluss) | 2 | 5 | power |
| P137 | サーバー・インフラの管理 | Server and infrastructure administrator | Server- und Infrastrukturadministrator | 2 | 6 | power |
| P138 | アクセス権・ID の管理 | Access rights and identity management | Berechtigungs- und Identitätsverwaltung | 2 | 6 | power |
| P139 | 個人情報の担当（GDPR を含む） | Data protection officer (incl. GDPR) | Datenschutzbeauftragter (inkl. DSGVO) | 2 | 5 | power |
| P140 | 内部監査・内部統制 | Internal audit and controls | Interne Revision und Kontrollsystem | 1 | 5 | power |
| P141 | 品質の文書管理（ISO 9001） | Quality document control (ISO 9001) | Dokumentenlenkung (ISO 9001) | 1 | 6 | power |
| P142 | 記録の保存（記録管理） | Records retention | Aufbewahrung von Aufzeichnungen | 1 | 6 | power |
| P143 | ソフト資産・ライセンスの管理 | Software asset and licence management | Software-Asset- und Lizenzmanagement | 1 | 6 | power |

## O Regulation, safety and IP / 法規・安全・知財 / Recht, Sicherheit und geistiges Eigentum (4)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P144 | 機能安全の担当（ISO 26262） | Functional safety engineer (ISO 26262) | Funktionale Sicherheit (ISO 26262) | 2 | 5 | power |
| P145 | 化学物質の規制の担当（RoHS・REACH） | Chemical compliance (RoHS, REACH) | Stoffkonformität (RoHS, REACH) | 1 | 6 | power |
| P146 | 知財の担当（特許・ライセンス） | IP specialist (patents, licences) | Patent- und Lizenzfachmann | 1 | 1,5 | power |
| P147 | 輸出管理の担当（技術データ） | Export control officer (technical data) | Exportkontrollbeauftragter (technische Daten) | 1 | 6 | power |

## P Manufacturing and shop floor / 製造・現場 / Fertigung und Werkstatt (4)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P148 | 生産技術 | Production engineer | Fertigungsplaner | 2 | 6 | achievement |
| P149 | 現場のリーダー（手袋をしたまま操作） | Shop-floor lead (operates with gloves) | Schichtführer in der Fertigung (bedient mit Handschuhen) | 2 | 6 | power |
| P150 | 設備の保全 | Maintenance technician | Instandhalter | 1 | 6 | achievement |
| P151 | 市場の不具合の対応 | Field failure analyst | Analyst für Feldausfälle | 2 | 5 | power |

## Q Customers and suppliers / 客先・取引先 / Kunden und Lieferanten (4)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P152 | 客先の購買 | Customer's purchaser | Einkäufer beim Kunden | 1 | 1 | power |
| P153 | 客先の品質監査員（VDA） | Customer quality auditor (VDA) | Qualitätsauditor des Kunden (VDA) | 1 | 5 | power |
| P154 | 客先の技術者（ドイツ語で読む） | Customer engineer (reads in German) | Ingenieur beim Kunden (liest auf Deutsch) | 1 | 5 | power |
| P155 | 協力会社の品質担当 | Supplier quality engineer | Lieferantenqualität (Zulieferer) | 1 | 5 | affiliation |

## R Work situation, body and environment / 働き方・体・環境 / Arbeitssituation, Körper und Umgebung (10)

| ID | 日本語 | English | Deutsch | W | Stage | Motive |
|---|---|---|---|---|---|---|
| P156 | 時短勤務で中断が多い | Part-time with many interruptions | Teilzeit mit häufigen Unterbrechungen | 2 | 4,5 | achievement |
| P157 | 在宅で遅い回線（VPN 越し） | Working from home over a slow VPN | Homeoffice über ein langsames VPN | 2 | 5 | achievement |
| P158 | 夜勤（相談できる人がいない） | Night shift (nobody to ask) | Nachtschicht (niemand zum Fragen) | 2 | 6 | achievement |
| P159 | 外部モニターなしのノート PC | Laptop without an external monitor | Laptop ohne externen Monitor | 2 | 4,5 | achievement |
| P160 | 耳が聞こえにくい技術者 | Engineer who is hard of hearing | Schwerhöriger Ingenieur | 2 | 5 | achievement |
| P161 | 片手で操作（手首のけが） | One-handed (wrist injury) | Einhändig (Handgelenksverletzung) | 2 | 5,6 | achievement |
| P162 | 読むのが苦手（ディスレクシア） | Reading difficulty (dyslexia) | Leseschwierigkeiten (Legasthenie) | 2 | 5 | achievement |
| P163 | 社内の古いブラウザ | Locked-down old company browser | Veralteter, gesperrter Firmenbrowser | 2 | 5 | achievement |
| P164 | ネットにつながらない PC | Offline PC (no internet) | Offline-PC (ohne Internet) | 2 | 5 | achievement |
| P165 | ファイルの持ち込みに制限がある客先 | Customer site with file transfer restrictions | Kundenstandort mit Dateitransfer-Beschränkungen | 1 | 5 | power |

## S Reactions and resistance (social dilemmas) / 反応・抵抗（社会的ジレンマ） / Reaktionen und Widerstand (soziale Dilemmata) (17)

| ID | 日本語 | English | Deutsch | W | Stance | 反応（日本語） | 製品に要るもの（日本語） | Sources |
|---|---|---|---|---|---|---|---|---|
| P166 | 旧システムと比べて文句を言う人 | Compares with the old system and complains | Vergleicht mit dem Altsystem und beschwert sich | 2 | persuade | 「前の Excel なら 1 回で出た」と言い、同じ例で答えが違うと使わなくなる | 前の道具との対応表。同じ例で同じ答えになることを見せ、違う所は理由を書く | Balliet2014 |
| P167 | 批判したいだけの人 | Criticises for the sake of it | Kritisiert um der Kritik willen | 1 | persuade | 小さな欠点を一つ見つけると、全体を否定する | 限界と確かめた範囲を先に書く。指摘を受け付ける場所と、直ったかどうかを見せる | JettenHornsey2014, Ostrom2000 |
| P168 | 建設的に反対する人 | Constructive dissenter | Konstruktiver Widersprecher | 2 | target | 反例と条件を持ってきて、どこが違うかを示す | 反例を入れて試せ、結果を残せる。反対意見がそのままテストの例になる | JettenHornsey2014 |
| P169 | 外の部署・他社から批判する人 | Critic from another department or company | Kritiker aus einer anderen Abteilung oder Firma | 1 | persuade | 内の人の説明を信じず、外から見える根拠だけで判断する | 社内の人の言葉に頼らない根拠（公開の文献、確かめた例、版）が画面と書き出しにある | JettenHornsey2014 |
| P170 | ただ乗りする人 | Free rider | Trittbrettfahrer | 1 | persuade | 共有のライブラリや結果は使うが、自分の測定や直しは戻さない | 戻す手間を最小にする。戻した人の名前を残す（見返りを変える） | Kerr1983, CabreraCabrera2002 |
| P171 | 損をしたくなくて手を引く人 | Holds back so as not to be the sucker | Hält sich zurück, um nicht der Dumme zu sein | 2 | persuade | 自分だけが入力や確認をしていると感じると、やめる | 誰がどれだけ戻したか・確かめたかが見える | Kerr1983 |
| P172 | 集団の中で手を抜く人 | Social loafer | Hält in der Gruppe Leistung zurück | 1 | persuade | 審査で「誰かが見ただろう」と確認を飛ばす | 誰が何を確かめたかの記録（確認の印と日付） | Kerr1983, Baumeister2016 |
| P173 | 知識を抱え込む人 | Keeps know-how to themselves | Behält sein Wissen für sich | 2 | persuade | 自分のコツが道具に入ると自分の価値が下がると感じ、協力しないか欠点を言い立てる | 入れた知識に名前と出典を残す。専門家として確かめる役を作る | CabreraCabrera2002 |
| P174 | 周りが使えば使う人 | Joins in if others do (conditional cooperator) | Macht mit, wenn andere mitmachen | 2 | persuade | 同僚が使っている様子が見えれば使い、見えなければ様子を見る | 同じ部署の例や使われ方が見える（身近な手本） | Ostrom2000, Stout2011 |
| P175 | 自分のためだけに使う人 | Uses it only for themselves (individualist) | Nutzt es nur für sich (Individualist) | 2 | persuade | 自分の作業が速くなる所だけ使い、記録や共有は省く | 記録や共有を、作業の副産物にする（追加の手間をなくす） | VanLange2013, Ostrom2000 |
| P176 | 人に勝つために使う人 | Uses it to win arguments (competitor) | Nutzt es, um andere zu übertrumpfen | 1 | persuade | 自分に有利な結果だけを書き出して、議論に勝とうとする | 書き出しに条件と全体の結果を必ず付ける | VanLange2013 |
| P177 | 流行で飛びつき、すぐ離れる人 | Jumps on the hype and drops it quickly | Springt auf den Hype auf und lässt schnell nach | 1 | persuade | 最初の数分で成果が出ないと戻らない | 最初の作業が例ですぐ終わる。戻ったときに続きから始められる | Thomas2015 |
| P178 | 評判のために推す人 | Champions it for their reputation | Wirbt dafür für den eigenen Ruf | 2 | persuade | 社内に広めるが、限界を言わずに良い所だけを見せる | 「近似」「未確」の印が書き出しと画面写真にも残る | Hardy2007 |
| P179 | 賛成だが自分は使わない人 | Approves for others, will not use it themselves | Befürwortet es für andere, nutzt es selbst nicht | 1 | persuade | 「皆が使うべき」と言うが、自分の仕事では前のやり方を続ける | 本人にとっての得（時間・手戻り）を最初の画面で見せる | Bonnefon2016 |
| P180 | 誤りや誤用を知らせる人 | Reports errors or misuse (whistleblower) | Meldet Fehler oder Missbrauch (Hinweisgeber) | 1 | target | 結果の誤りや改ざんに気づくと、証拠を残せて安全に知らせられる経路を探す | 変更の記録。問題を知らせる経路があり、知らせた人が不利にならない | Anvari2019 |
| P181 | 脅威と感じて団結して拒む部署 | Department that closes ranks against it | Abteilung, die sich geschlossen dagegen stellt | 2 | persuade | 自分たちの仕事を奪うものと見て、使わない理由を集団で作る | その部署の判断を置き換えず助ける形にする。例と手順を一緒に作り、反対意見に記録で答える | Turner1992 |
| P182 | 追跡や操作を嫌う人 | Distrusts tracking and manipulative design | Misstraut Tracking und manipulativem Design | 1 | persuade | 外への通信や、使わせるための仕掛けを見ると使わなくなる | 外へ送らないことを書く。外への通信を最小にし、押しつけない | McDavid2020 |

## T Misuse and abuse / 誤用・不正 / Fehlgebrauch und Missbrauch (6)

| ID | 日本語 | English | Deutsch | W | Stance | 反応（日本語） | 製品に要るもの（日本語） | Sources |
|---|---|---|---|---|---|---|---|---|
| P183 | 数字を合わせにいく人 | Tweaks inputs until the number passes | Dreht an den Eingaben, bis die Zahl passt | 3 | guard | 「調整」と呼んで入力を少しずつ動かし、合格の数字にする | 入力の変更の記録。実測と仮定を分けて書き出し、合わせ込みの回数と範囲を残す | TenbrunselMessick2004 |
| P184 | 結果に頼り切る人 | Relies on the result without checking | Verlässt sich blind auf das Ergebnis | 2 | guard | 使える範囲の外でも、出た数字をそのまま使う | 使える範囲の外は警告する。根拠の印を結果のその場に付ける | Gibson2005 |
| P185 | AI に結果や資料を貼り付ける人 | Pastes results and data into an AI chat | Kopiert Ergebnisse und Daten in einen KI-Chat | 2 | guard | 社内の結果を AI のチャットに貼り、要約や結論を作らせる | 社内のデータを外へ出さない注意を書き出しに付ける。外に出してよい形（作り値）を用意する | Doshi2024 |
| P186 | 権限の外を見ようとする内部の人 | Insider looking beyond their access | Innentäter, der über seine Rechte hinaus schaut | 2 | guard | 協力するふりをして、担当外の結果やデータを開く | 見られる範囲を役割で絞り、誰が開いたかを残す | ISO27001, Szolnoki2014 |
| P187 | 誤って上書き・消してしまう人 | Overwrites or deletes by mistake | Überschreibt oder löscht versehentlich | 2 | guard | 急いで保存や削除を押し、前の結果を失う | 元に戻す。上書きの前に確かめる。自動で保存する | assumption |
| P188 | 巨大・壊れたファイルを入れる人 | Feeds huge or broken files | Lädt riesige oder defekte Dateien | 1 | guard | 大きすぎるファイルや形式違いのファイルを入れ、画面が固まる | 大きさと形式を先に確かめ、分かる言葉で知らせる。途中で止められる | assumption |
