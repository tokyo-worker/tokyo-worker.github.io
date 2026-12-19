---
layout: post
title: "Arrow & Kurz (1970) \"Public Investment, the Rate of Return, and Optimal Fiscal Policy\" 第I章（後編）：社会的投資の性質、リスク、割引率と技術進歩"
date: 2026-10-30 23:00:00 +0900
categories: [Economics, Macroeconomics, Public Finance]
tags: [Arrow-Kurz, Optimal Growth, Public Investment, Social Discount Rate, Risk Neutrality, Technical Progress]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Kenneth J. Arrow, Mordecai Kurz"
  year: 1970
  title: "Public Investment, the Rate of Return, and Optimal Fiscal Policy（単行本・第1〜5部）"
  source: "The Johns Hopkins Press for RFF"
  tag: "一般均衡・RBC/NK・公共投資"
---

## 0. 書誌と論文リンク {#sec0}

**書誌**：Kenneth J. Arrow and Mordecai Kurz, *Public Investment, the Rate of Return, and Optimal Fiscal Policy*, The Johns Hopkins Press for Resources for the Future, 1970（2011年に RFF Press から復刻）。

**論文リンク**：
- 無料で全文を読める版：確認できなかった
- 公式版（出版社・DOI）：<https://www.routledge.com/Public-Investment-the-Rate-of-Return-and-Optimal-Fiscal-Policy/Arrow-Kruz/p/book/9781617260308> （2011年の RFF Press（Routledge）復刻版の書籍ページ（有料の書籍。原著は 1970年、Johns Hopkins Press for Resources for the Future））

---

## 1. はじめに（概要と問題意識）

前回の記事では、Arrow & Kurz (1970) *Public Investment, the Rate of Return, and Optimal Fiscal Policy* の第I章より、新古典派成長モデルにおける**ソロー＝スワンの基本方程式**と**黄金律（Golden Rule of Accumulation）**の定式化を中心に解説しました。

本記事では、第I章のうちこれまで未解説であった **§1（社会的投資の特殊性）**、**§2（分散化と公共投資の割引因子）**、**§3（最適投資政策の一般的性質）**、および **§5後半（技術進歩の形態と新古典派成長理論における細部）** を網羅的に解説します。

民間の資本蓄積とは異なり、なぜ公共投資は固有の市場の失敗（外部性・非排除性）に直面するのか？民間利率と社会的割引率はなぜ一致しないのか？そして、政府のリスク負担能力（アロー＝リンドの定理への伏線）はどのように位置づけられるのか？これらの問いに対し、アローとクルツが提示した数理的・経済学的フレームワークを整理します。

---

## 2. 社会的投資の特殊性と市場の失敗（§1）

公共投資（Social Investment）が民間投資と本質的に異なる理由は、**市場メカニズムを通じた便益の回収不可能性（Inappropriability）**と**外部性（Externalities）**にあります。

### 2.1 便益の収受可能性（Appropriability）と非競合性・非排除性
市場経済において民間事業者は、自らの投資が生み出す成果を価格（料金）として排他的に回収できる場合（Appropriable）にのみ投資を行います。しかし、公共財や社会インフラ（道路、治水、基礎研究、水質浄化など）の多くは以下の性質を持ちます。

1. **非排除性（Non-excludability）**: 費用を支払わない利用者を排除することが不可能、あるいは著しく困難。
2. **非競合性（Non-rivalry）**: ある主体の消費が、他の主体の消費可能量を減少させない（限界費用 $\approx 0$）。

市場メカニズムに委ねた場合、適切な価格付け（Marginal Cost Pricing）を行うと費用回収が不可能（赤字）となるか、あるいは価格を課すことで社会的厚生が損なわれます。

### 2.2 生産便益と消費便益
Arrow & Kurz は公共資本 $G$（Government Capital / Social Capital）が提供するサービスを、以下の2つの経路に分類します。

1. **生産的サービス（Productive Services）**: 民間企業の生産関数 $Y = F(K, L, G)$ に直接入力され、民間労働や民間資本の限界生産性を引き上げる（例：交通網、産業港湾、通信基盤）。
2. **消費的サービス（Direct Consumption Services）**: 限界効用関数 $U(c, g)$（ここで $c$ は個人消費、$g$ は人当たりの公共資本サービス）に直接寄与し、国民のウェルビーイングを高める（例：国立公園、公立図書館、公衆衛生）。

民間市場では、投資家は「生産便益」のうち自己に帰属する収益しか考慮できませんが、政府の政策評価においては**生産・消費の双方にまたがる社会的限界便益（Social Marginal Benefit）**を算入する必要があります。

---

## 3. 分散化と公共投資の割引率（§2）

公共投資の収益率を評価する際、最大の対立点となるのが**「割引率（Discount Rate）に何を用いるべきか」**という点です。市場金利 $r$ をそのまま適用すべきか、あるいは社会的割引率（Social Discount Rate）を設定すべきか。Arrow & Kurz は以下の3つの視点から整理を行っています。

### 3.1 社会的時間選好と世代間不平等
民間主体の選好に基づく市場金利は、現存する世代の有限な寿命や個人的選好（Myopia: 近視眼的選好）を反映しています。しかし、国家（政府）は永続的な存在であり、**将来世代の福利（Intergenerational Equity）**を現在世代と同等に評価する責任を負います。

セン（A. Sen）やマーグリン（S. Marglin）の議論を引戴し、アローとクルツは「将来世代への配慮は集団的行動（Cooperative Behavior）を通じてのみ達成され、民間の分散的市場では社会的最適よりも過剰に高い割引率（＝将来の軽視）が選ばれる」と指摘します。

### 3.2 資本市場の不完全性と歪み（Distortions）
法人税や個人所得税の存在により、民間投資の税前限界力（Marginal Productivity of Capital）と、家計が受け取る税後利回りには大きな楔（Wedge）が存在します。

* 民間の資本生産性: $p$
* 家計の時間選好率: $\rho$
* 税制の存在: $p > r > \rho$

この状況下で公共投資を行う場合、資金調達が**民間投資の押し出し（Crowding Out）**によるものか、**民間消費の削減**によるものかによって、機会費用（Opportunity Cost）の評価が変化します。

### 3.3 リスクと政府のリスク中立性（アロー＝リンドの定理への連なり）
投資プロジェクトには常に将来の不確実性が伴います。民間企業は不確実性に対して「リスクプレミアム」を要求し、高い割引率を適用します。

しかし、Arrow & Kurz は政府の投資において**「社会的リスク分散（Risk Pooling / Risk Spreading）」**が働くことを示します。

* **リスクの分散**: 政府の投資リスクは数百万・数億人の納税者に極小に分割されて分散されるため、個人あたりの受容リスクはほぼゼロに近づく。
* **リスクの多様化**: 政府は膨大な数の独立したプロジェクトを同時に抱えるため、大数の法則により全体の不確実性が相殺される。

これにより、**民間市場においてリスクプレミアムが乗せられた割引率が用いられていても、政府の公共評価においては無リスク率（Risk-free Rate）または期待値基準（Expected Value Criterion）を用いることが社会的正当性を持つ**という示唆が導かれます。

---

## 4. 最適投資政策の一般性質（§3）

従来の公共投資評価（費用便益分析）では、期間ごとの資本減価償却率や投下資金の回収率（Throw-off Rate）を固定値として扱う単純なアプローチが多用されていました。しかし Arrow & Kurz は、**最適投資政策は動的な計画問題（Dynamic Optimization）としてしか定式化できない**ことを強調します。

### 4.1 ストックとフローの動態
時間 $t$ における民間資本ストック $K(t)$、公共資本ストック $G(t)$ の変化は、それぞれの投資フロー $I_p(t), I_g(t)$ および減価償却率 $\delta_p, \delta_g$ によって以下のように記述されます。

$$
\dot{K}(t) = I_p(t) - \delta_p K(t)
$$

$$
\dot{G}(t) = I_g(t) - \delta_g G(t)
$$

総生産 $Y(t) = F(K(t), L(t), G(t))$ から投資分を差し引いたものが消費 $C(t)$ となります。

$$
C(t) = F(K(t), L(t), G(t)) - I_p(t) - I_g(t)
$$

### 4.2 動的最適化（Optimal Control）の必要性
ある一時点での公共投資の決定は、将来すべての時点における生産可能性集合（Production Possibility Set）に影響を与えます。

単一プロジェクトの限界評価（Micro-project Evaluation）であっても、**「将来の全期間におけるマクロ経済全体の最適累積軌道（Optimal Accumulation Path）」との比較において影の価格（Shadow Price / Dual Variable）を測定しなければ、厳密な効率性は達成されない**という点が論証されます。これが、第II章以降で展開されるポントリャーギンの最大原理（Pontryagin's Maximum Principle）やハミルトニアン（Hamiltonian）の導入へと繋がります。

---

## 5. 新古典派成長理論における技術進歩の細部（§5後半）

第I章§5の後半部では、技術進歩（Technical Progress）を含んだ成長モデルにおける数理的条件が詳細に検証されています。

### 5.1 技術進歩の分類と定式化
技術進歩 $T(t)$ を伴う一次同次生産関数 $Y = F(K, L, t)$ は、技術進歩の現れ方によって以下のように分類されます。

1. **ヒックス中立（Hicks-Neutral）**:
   $$ Y(t) = A(t) F(K, L) $$
   資本・労働の限界生産力比率（限界代替率）を一定に保つ技術進歩。

2. **ハロッド中立（Harrod-Neutral / Labor-Augmenting）**:
   $$ Y(t) = F(K, A(t)L) $$
   労働の効率性を引き上げる技術進歩（効率労働 $E = A(t)L$）。

3. **ソロモン中立（Solow-Neutral / Capital-Augmenting）**:
   $$ Y(t) = F(A(t)K, L) $$
   資本の効率性を引き上げる技術進歩。

### 5.2 恒常成長（Steady State）とコブ＝ダグラス型生産関数
Arrow & Kurz は、**「資本分担率（Capital Share）および投資率が一定である安定な恒常成長軌道（Balancing Growth Path）が存在するためには、技術進歩がハロッド中立であるか、あるいは生産関数がコブ＝ダグラス型（Cobb-Douglas Production Function）でなければならない」**という著名な定理を再確認・拡張しています。

コブ＝ダグラス生産関数：
$$
Y = A K^\alpha L^{1-\alpha} \quad (0 < \alpha < 1)
$$

この形式のもとでは、ヒックス中立・ハロッド中立・ソロモン中立の区別は実質的に同一の表現に変換可能となり、技術進歩率を $\gamma$ とすると、人当たり変数（Per Capita Variables）はすべて同一の率 $\gamma$ で指数関数的に成長します。

### 5.3 外部性と Learning-by-Doing
さらにアローとクルツは、アロー自身が1962年に唱えた「学習効果（Learning-by-Doing）」モデルや、資本蓄積に伴う知識・技術の外部性についても触れています。

$$
A(t) = B K(t)^\phi \quad (0 < \phi < 1)
$$

このように社会的知識水準が全体の累計投資（資本ストック）の関数である場合、個別企業にとっては収穫一定（Constant Returns to Scale）であっても、**社会全体としては収穫漸増（Increasing Returns to Scale）**が働き、市場解と最適解の乖離（公共介入の必要性）が発生します。

---

## 6. まとめと政策インプリケーション

本記事で解説した Arrow & Kurz (1970) 第I章（後編）の主要なポイントは以下の通りです。

| 項目 | 分析内容 | 経済学的・政策的示唆 |
| :--- | :--- | :--- |
| **社会的投資の性質** | 非競合性・非排除性、生産/消費双方への直接的寄与 | 市場メカニズムでは供給不足に陥るため、政府による評価・供給が必須。 |
| **割引率とリスク** | 資本市場の不完全性、世代間倫理、政府のリスク分散 | 公共投資には民間投資のリスクプレミアム付き金利ではなく、低く抑えられた「社会的割引率」を適用すべき場合がある。 |
| **動的評価** | 資本ストックの長期的蓄積と影の価格（Shadow Price） | プロジェクト評価は単年度の収支ではなく、将来のマクロ最適成長軌道との整合性で判断される。 |
| **技術進歩** | ハロッド中立性・コブ＝ダグラス型・外部性の定式化 | 長期成長には労働増進型技術進歩が不可欠。資本蓄積を通じた技術外部性は公共投資の正当性を強める。 |

次回（第II章）では、本章で示された問題意識に基づき、政府の課税能力や借り入れに制約がある中で、どのようにして一国全体の消費・公共資本・民間資本の最適動的軌道を導出するのか（制御理論の応用）に踏み込んでいきます。

---

## 主要文献・関連論文 {#sec-refs}
* Arrow, K. J., & Kurz, M. (1970). *Public Investment, the Rate of Return, and Optimal Fiscal Policy*. Johns Hopkins Press.
* Arrow, K. J., & Lind, R. C. (1970). "Uncertainty and the Evaluation of Public Investment Decisions." *American Economic Review*, 60(3), 364–378.

---

## 著者について

**Kenneth Joseph Arrow（1921–2017）**
- **アカデミックな経歴**: ニューヨーク市立大学シティカレッジ（BA、1940）、コロンビア大学（MA、1941）。第二次大戦後にコロンビア大学で博士課程に復帰し、シカゴ大学のコウルズ委員会で研究。コロンビア大学で PhD（1951）。スタンフォード大学、ハーバード大学（本書刊行時はハーバード大学教授）、のちスタンフォード大学で教授を務めた。
- **主要な研究分野**: 社会的選択理論、一般均衡理論、リスクと不確実性の経済学、医療経済学、成長理論、オペレーションズ・リサーチ。
- **評判・学術的貢献**: 1972年にノーベル経済学賞（J. R. Hicks と共同受賞）。John Bates Clark 賞（1957年）、アメリカ国家科学賞（2004年）など。代表的業績は、社会的選択の不可能性定理、Arrow-Debreu モデル（一般均衡の存在）、Arrow-Pratt の絶対的リスク回避度、医療の不確実性に関する1963年の論文、learning by doing の論文（1962年）。

**Mordecai Kurz（1934年生）**
- **アカデミックな経歴**: ヘブライ大学（BA、1957）、イェール大学（MA、1958、PhD、1962）。スタンフォード大学で統計学の修士（1960）。スタンフォード大学で助教授、准教授を経て、1969年から教授。Joan Kenney Professor of Economics（のち名誉教授、2010年）。スタンフォード大学 IMSSS の経済部門のディレクターを1989年まで務めた。
- **主要な研究分野**: 新古典派成長理論、一般均衡理論、ゲーム理論、所得分配、合理的信念（rational beliefs）の理論、技術的市場支配力。
- **評判・学術的貢献**: 計量経済学会フェロー（1971年から）。Arrow との共著である本書と、Arrow との共著論文（*Econometrica* 1970 の不可逆投資のラムゼイモデル）が初期の代表作。のちに *Endogenous Economic Fluctuations*（1997）、*The Market Power of Technology*（2023）などを発表した。
