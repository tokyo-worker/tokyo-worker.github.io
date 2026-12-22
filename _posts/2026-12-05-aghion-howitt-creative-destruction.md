---
layout: post
title: "Aghion & Howitt (1992) \"A Model of Growth Through Creative Destruction\"、Econometrica: 数理モデル"
date: 2026-12-05 00:00:00 +0900
categories: [経済成長, 内生的成長理論]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Philippe Aghion, Peter Howitt"
  year: 1992
  title: "A Model of Growth Through Creative Destruction"
  source: "Econometrica (Vol. 60, No. 2, pp. 323?351) / NBER Working Paper No. 3223"
  tag: "内生成長・最適課税・国際マクロ調整"
---

{% raw %}
# Aghion & Howitt (1992) "A Model of Growth Through Creative Destruction"、Econometrica: 数理モデル
### 創造的破壊が成長を生み、成長を速めすぎもし遅らせもする——ポアソン型の垂直イノベーション・モデル

---

## 目次

- [0. 論文の紹介](#sec0)
- [1. 数理モデル](#sec1)
  - 1.0 前提 ／ 1.1 技術と研究 ／ 1.2 中間財独占者の問題 ／ 1.3 研究と賃金の決定 ／ 1.4 完全予見均衡 ／ 1.5 均衡成長経路と産出過程 ／ 1.6 厚生：社会計画者との比較 ／ 1.7 learning by doing ／ 1.8 消費平滑 ／ 1.9 イノベーションの大きさの内生化 ／ 1.10 ランダムな到着パラメータ ／ 1.11 主要帰結：対数産出はドリフト付きランダムウォークで、成長率は研究量から内生的に決まる
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. 対象外の現象](#sec4)（4.1 主張しないこと／4.2 暗黙の仮定／4.4 今後の課題）
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - [A.0 構造図](#a0) ／ [A.1 使う道具](#a1) ／ [A.2 中間財独占者の問題の導出](#a2) ／ [A.3 研究の価値と賃金条件の導出](#a3) ／ [A.4 完全予見均衡と定常均衡の導出](#a4) ／ [A.5 傾き $$\mathcal F'(\hat x)$$ の導出](#a5) ／ [A.6 産出過程の導出](#a6) ／ [A.7 社会計画者の問題の導出](#a7) ／ [A.8 learning by doing の導出](#a8) ／ [A.9 消費平滑の導出](#a9) ／ [A.10 イノベーションの大きさの内生化の導出](#a10) ／ [A.11 ランダムな到着パラメータの導出](#a11)
  - [A.12 共通基準設例と全数式の具体的計算](#examples)
  - [A.13 サージェント12の教訓による総合レビュー](#sargent-review)
  - [A.14 著者について](#authors)

---

## 0. 論文の紹介 {#sec0}

**書誌**：Aghion, P. and Howitt, P., "A Model of Growth Through Creative Destruction," *Econometrica*, Vol. 60, No. 2 (March 1992), pp. 323–351. （本記事が参照した原稿は、同題の NBER Working Paper No. 3223, January 1990。以下「原論文」はこの原稿を指し、出版版と式番号や記述が異なる可能性がある。）

**論文リンク**：
- 無料で全文を読める版：NBER Working Paper 3223（1990年版）[https://nber.org/papers/w3223](https://nber.org/papers/w3223)（NBER公式ページ。PDFの案内あり）。出版版（Econometrica）のPDFも Harvard大学リポジトリ DASH に掲載があった：[https://dash.harvard.edu/entities/publication/73120378-cb4d-6bd4-e053-0100007fdf3b](https://dash.harvard.edu/entities/publication/73120378-cb4d-6bd4-e053-0100007fdf3b)（大学リポジトリ版。公開状況は変わりうる）。
- 公式版（出版社・DOI・JSTOR）：[https://doi.org/10.2307/2951599](https://doi.org/10.2307/2951599)、[https://www.jstor.org/stable/2951599](https://www.jstor.org/stable/2951599)（閲覧に契約や所属機関経由のアクセスが必要な場合がある）。

**論文の内容**：Schumpeter の創造的破壊を、研究企業・中間財独占者・最終財部門からなる一般均衡モデルに組み込み、イノベーションが旧技術の独占レントを破壊する効果を明示した内生成長理論の論文である。イノベーションは到着率 $$\lambda n$$ のポアソン過程で起こり（$$n$$ は研究に使う労働）、そのたびに最終財の単位費用が一定の比率 $$\gamma$$ に下がる。均衡では研究量が一定の均衡成長経路が一意に存在し、対数産出はドリフト付きランダムウォークとなり、平均成長率 $$-\lambda\hat n\ln\gamma$$ と変動 $$\lambda\hat n(\ln\gamma)^2$$ が内生的に決まる。市場経済の成長は、他者のレントを壊す効果（business stealing）のために速すぎることも、知識の波及のために遅すぎることもあり、イノベーションの大きさは過小になる。また完全予見均衡には、2サイクルや研究が止まる「no-growth trap」も現れる。

**本記事の位置づけ**：この記事は、この論文の背景にある数理モデルについての記事です。基本モデルと完全予見均衡、均衡成長経路の産出過程と厚生比較、learning by doing、消費平滑、イノベーションの大きさの内生化、到着率が確率的に変わる拡張までの式を、原論文の記号のまま扱います。原論文は実証を含まない理論論文なので、数値は原論文の例（第7章）に基づく基準設例と、本記事が補った値による計算で示します。

**読解の手がかり（5C）**：

- **Category**：理論モデル（研究企業が確率的な垂直イノベーションを起こす一般均衡の内生成長モデル）。
- **Context**：Romer (1986, 1988)・Lucas (1988) の内生成長理論、Reinganum (1985) などの特許競争の文献、Shleifer (1986) の実装循環の上に立つ（5章の文献と対応）。
- **Correctness（鍵となる仮定）**：A3（研究は収穫一定で無記憶のポアソン到着。外すと創造的破壊の項 $$\lambda n$$ の形が変わる）、A5（特許の一括売却とロイヤルティの排除。外すと負のロイヤルティで創造的破壊を抑える契約が望まれる）、A10（限界効用一定。外すと消費平滑によりイノベーションが大きいほど研究が減る場合が出る）。
- **Contributions**：旧技術の陳腐化（創造的破壊）を内生成長モデルに入れ、成長を内生的な確率過程として描き、成長が過大にも過小にもなりうること、イノベーションが小さすぎることを示した点。
- **Clarity**：実時間 $$\tau$$ とイノベーションの通し番号 $$t$$ の区別、$$\tilde x$$ とその逆関数 $$\tilde x^{-1}$$ の使い分け、略記 waloe（少なくとも一方が等号）が読みにくい。

**式番号の対応**：（本記事の式番号と原論文の式番号の対応。「—」は本記事が補った式）

| 本記事の式 | 原論文の式 |
|---|---|
| (1) | (2.1) |
| (2) | (2.2) |
| (3) | — (2.3) 直前の本文 |
| (4) | (2.3) |
| (5) | (2.4) 直前の本文 |
| (6) | (2.4) 直前の本文 |
| (7) | (2.4) |
| (8) | (2.4) 直後の本文 |
| (9) | (2.5) |
| (10) | (2.6) |
| (11) | (2.7) |
| (12) | (2.8) |
| (13) | (2.8) |
| (14) | 本文（ドラスティックの条件） |
| (15) | 本文（ドラスティックの条件） |
| (16) | (2.9) |
| (17) | (2.10) |
| (18) | (2.11) |
| (19) | (2.12) |
| (20) | (2.13) |
| (21) | (2.14) |
| (22) | (2.15) |
| (23) | (2.16) |
| (24) | (2.17) |
| (25) | (2.18) |
| (26) | (2.19) |
| (27) | (2.20) |
| (28) | (3.1) |
| (29) | (3.2) |
| (30) | (3.2) 直後 |
| (31) | 本文（SE の定義） |
| (32) | (3.3) |
| (33) | (3.6) |
| (34) | 本文（3.4 の上） |
| (35) | (3.4) |
| (36) | (3.5) |
| (37) | (3.7) |
| (38) | (3.8) |
| (39) | (4.1) |
| (40) | 脚注20 (4.1′) |
| (41) | 脚注29 |
| (42) | 本文（$$\mathscr H$$ の定義） |
| (43) | (4.2) |
| (44) | 補題3の証明 |
| (45) | (4.3) |
| (46) | (4.4) |
| (47) | (4.5) |
| (48) | (4.6) |
| (49) | (4.7) |
| (50) | (4.8) |
| (51) | (4.8) |
| (52) | (4.9) |
| (53) | (4.10) |
| (54) | (4.11) |
| (55) | (4.12) |
| (56) | (4.13) |
| (57) | (4.14) |
| (58) | —（脚注25に対応） |
| (59) | (4.15) |
| (60) | (4.16) |
| (61) | (4.17) |
| (62) | (4.18) |
| (63) | (4.19) |
| (64) | (4.20) |
| (65) | (4.21) |
| (66) | (4.22) |
| (67) | (4.23) |
| (68) | 本文（p.29） |
| (69) | 第5章冒頭 |
| (70) | 第5章本文 |
| (71) | (5.1) |
| (72) | (5.2) |
| (73) | (5.3) |
| (74) | (5.4) |
| (75) | (5.4) 直後 |
| (76) | (5.5) |
| (77) | 第6章本文 |
| (78) | 第6章本文 |
| (79) | (6.1) |
| (80) | (6.2) |
| (81) | (6.3) |
| (82) | (6.4) |
| (83) | (6.5) |
| (84) | (6.6) |
| (85) | (6.7) |
| (86) | (6.7) 直後 |
| (87) | (6.8) |
| (88) | (6.9) |
| (89) | (6.10) |
| (90) | 命題5 |
| (91) | (6.11) |
| (92) | (6.12) |
| (93) | (7.1) |
| (94) | (7.1) 直後 |
| (95) | (7.2) |
| (96) | (7.3) |
| (97) | (7.4) |
| (98) | (7.5) |
| (99) | — |

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間**

時間は連続で、実時間を $$\tau\ge0$$ と書く。質量 $$N$$ の同一で無限期間生きる個人がおり、各人は1単位の労働の流れをもつ。選好は生涯消費について加法的で、時間選好率は定数 $$r>0$$。1.8 節までは各時点で限界効用が一定とするので、$$r$$ が経済で唯一の利子率になる。労働の不効用はなく、土地の供給 $$H$$ は固定。取引される財は、土地、労働、最終財（消費財）、中間財 $$i\in[0,1]$$ の4種類。イノベーションの通し番号 $$t=0,1,\dots$$ で区間を区切り、区間 $$t$$ は $$t$$ 番目のイノベーション（$$t=0$$ は $$\tau=0$$）から $$t+1$$ 番目の直前までを指す。区間の長さはランダムである。

**A1 最終財の生産（収穫一定）**

最終財は土地と中間財から収穫一定で作られる。$$F'>0,\ F''<0$$。$$H$$ は固定なので生産関数に吸収される。土地・労働・知識（$$c$$ に体化）の3要素をあわせると収穫逓増である（原論文脚注8）。

**A2 中間財の線形技術**

各中間財は労働だけで1対1に作られる。

**A3 研究技術（無記憶のポアソン到着）**

研究に使う労働 $$n$$ に対し、イノベーションの到着率は $$\lambda n$$（$$\lambda$$ は研究技術で決まる定数）。到着率は現在の研究投入だけに依存し、過去の研究には依存しない。研究企業の間に同時点のスピルオーバーはない。

**A4 イノベーションの大きさと普及**

イノベーションは新しい中間財ラインの発明で、最終財の単位費用パラメータ $$c(i)$$ を一定の係数 $$\gamma\in(0,1)$$ 倍にする。普及のラグはなく、最新の中間財が全部門で作られ、$$c(i)$$ は全部門で同じ値になる。

**A5 特許・独占・一括払い**

成功した研究企業は、各中間財部門の特許を連続体として得る。反トラスト法は正の測度の部門で権利を保持することを禁じるので、特許は各部門の地元独占者に売られる。独占者は次のイノベーションまで独占する。価格は独占レントの期待現在価値に等しく、一括払いで支払われ、ロイヤルティなどの条件付き契約は排除する（1.3 節で、この排除の意味を述べる）。

**A6 最終財部門に特許なし**

新しい中間財の最終財部門での用途は自明で特許にならない。中間財と特許の市場以外は完全競争。

**A7 研究への自由参入**

研究企業の価値は $$W=0$$ に等しくなるまで参入が起こる。

**A8 限界収入の逓減（原論文 Assumption A.1）**

$$2F''(x)+xF'''(x)<0\ \ \forall x>0$$。$$F'''<0$$ なら自動的に成り立ち、CES でも成り立つ（原論文 Appendix 1）。

**A9 端点条件（原論文 Assumption A.2）**

$$\tilde x(0)=\infty,\ \tilde x(\infty)=0$$。

**A10 限界効用一定**

効用は線形で、1.8 節で外す。

**A11 研究費用の凸性（1.9 節のみ・原論文 Assumption A.3）**

イノベーションの大きさを選べる研究企業の平均費用 $$K(z,\gamma)$$ は狭義凸。

**特殊ケース（Cobb–Douglas）**：$$F(x)=x^\alpha,\ 0<\alpha<1$$。$$\alpha$$ は独占力の逆指標になる。

---

### 1.1 技術と研究

**最終財の生産**

$$
\underbrace{y}_{\text{最終財の産出}}\qquad=\qquad\int_0^1\underbrace{\frac{F[x(i)]}{c(i)}}_{\text{部門 }i\text{ の中間財投入からの寄与}}\mathrm{d}i\tag{1}
$$

> 部門ごとの費用パラメータ $$c(i)$$ が小さいほど、同じ中間財投入 $$x(i)$$ から多くの最終財が得られる。知識は $$c(i)$$ に体化されている。

**中間財の技術**

$$
\underbrace{x(i)}_{\text{部門 }i\text{ の中間財の産出}}\qquad=\qquad\underbrace{L(i)}_{\text{部門 }i\text{ に使う労働}}\tag{2}
$$

> 労働1単位が中間財1単位になる（A2）。

**研究が生む区間の長さ**

$$
\underbrace{f(\Delta_t)}_{\text{区間 }t\text{ の長さの密度}}\qquad=\qquad\underbrace{\lambda n_t}_{\text{到着率}}\;\underbrace{e^{-\lambda n_t\Delta_t}}_{\text{まだ到着していない確率}},\qquad\Delta_t\ge0\tag{3}
$$

> 区間 $$t$$ に一定の研究労働 $$n_t$$ を使うと、区間の長さは母数 $$\lambda n_t$$ の指数分布に従い、平均は $$1/(\lambda n_t)$$。無記憶性（A3）の表現である。

**単位費用の推移**

$$
\underbrace{c_t(i)}_{\text{区間 }t\text{ の部門 }i\text{ の費用}}\qquad=\qquad\underbrace{c_t}_{\text{全部門で共通}}\qquad=\qquad\underbrace{c_0}_{\text{歴史が与える初期値}}\;\underbrace{\gamma^{t}}_{t\text{ 回のイノベーションによる低下}}\tag{4}
$$

> イノベーションが起こるたびに $$c_t$$ は $$\gamma$$ 倍になり、$$y$$ は $$1/\gamma$$ 倍になる方向に効く（A4）。古い技術で最終財を作ることも常に可能。

| 記号・項目 | 意味 |
|---|---|
| $$F,\ x(i),\ L(i)$$ | 生産関数、中間財の産出、中間財部門の労働 |
| $$c_t,\ c_0,\ \gamma$$ | 区間 $$t$$ の単位費用パラメータ、初期値、1回のイノベーションでの低下係数 |
| $$\lambda,\ n_t,\ \Delta_t$$ | 研究の生産性、区間 $$t$$ の研究労働、区間 $$t$$ の長さ |

### 1.2 中間財独占者の問題

**中間財の総量と最終財の産出**

$$
\underbrace{x_t}_{\text{中間財の総量}}\;\equiv\;\int_0^1\underbrace{x_t(i)}_{\text{部門 }i\text{ の産出}}\mathrm{d}i\;=\;\int_0^1\underbrace{L_t(i)}_{\text{部門 }i\text{ の労働}}\mathrm{d}i\tag{5}
$$

$$
\underbrace{y_t}_{\text{区間 }t\text{ の最終財産出}}\qquad=\qquad\underbrace{\frac{F(x_t)}{c_t}}_{\text{対称性により各部門が同じ }x_t}\tag{6}
$$

> 地元独占者は同じ量 $$x_t$$ を選ぶ（対称性）。$$x_t$$ は製造業の総雇用でもある。

**逆需要と独占者の目的**

$$
\underbrace{p_t}_{\text{中間財の価格}}\qquad=\qquad\underbrace{F'(x_t)/c_t}_{\text{最終財部門の限界生産物}}\tag{7}
$$

$$
\underbrace{\max_{x_t}}_{\text{独占者が選ぶ量}}\;\Big[\underbrace{F'(x_t)/c_t}_{\text{価格}}\;-\;\underbrace{w_t}_{\text{賃金（限界費用）}}\Big]\underbrace{x_t}_{\text{販売量}}\tag{8}
$$

> 独占者は研究量（したがって区間の長さ）を所与とし、特許代金は埋没費用なので、各瞬間の営業利潤を最大化する。

**一階条件と解**

$$
\underbrace{c_tw_t}_{\text{効率単位あたり費用}}\qquad=\qquad\underbrace{F'(x_t)}_{\text{価格の効果}}\qquad+\qquad\underbrace{x_tF''(x_t)}_{\text{数量拡大が価格を下げる効果}}\tag{9}
$$

> 限界収入が賃金に等しくなる点。A8 により限界収入は右下がりで、解は一意。

$$
\underbrace{x_t}_{\text{製造業雇用}}\qquad=\qquad\underbrace{\tilde x(c_tw_t)}_{\text{厳密な減少関数}}\tag{10}
$$

$$
\underbrace{p_t}_{\text{価格}}\qquad=\qquad\underbrace{\tilde p(c_tw_t)/c_t}_{\text{厳密な増加関数 }\tilde p}\qquad\equiv\qquad\underbrace{F'\big(\tilde x(c_tw_t)\big)/c_t}_{\text{需要曲線上の価格}}\tag{11}
$$

$$
\underbrace{\pi_t}_{\text{営業利潤の流れ}}\qquad=\qquad\underbrace{\tilde\pi(c_tw_t)/c_t}_{\tilde\pi\text{ は厳密な減少関数}}\tag{12}
$$

$$
\underbrace{\tilde\pi(c_tw_t)}_{\text{規格化した利潤}}\;\equiv\;\underbrace{\big[\tilde p(c_tw_t)-c_tw_t\big]\tilde x(c_tw_t)}_{\text{（価格－費用）×数量}}\;=\;\underbrace{-\big[\tilde x(c_tw_t)\big]^2F''\big(\tilde x(c_tw_t)\big)}_{\text{一階条件を使った形}}\tag{13}
$$

> 費用の効率単位あたりの水準 $$c_tw_t$$ が上がると需要量も利潤も下がる。原論文は (2.8) の最終辺を $$1/c_t$$ なしで書いている。これは規格化した利潤 $$\tilde\pi$$ の値を指すので、本記事は $$\pi_t$$ の式 (12) と $$\tilde\pi$$ の式 (13) に分けて書いた（本記事による補足）。

**ドラスティックなイノベーションの条件**

$$
\underbrace{C(p^H_t,\,w_t)}_{\text{旧独占者から買うときの最終財の単位費用}}\qquad>\qquad\underbrace{\gamma c_t^{-1}}_{\text{新技術の単位費用の逆数}}\tag{14}
$$

$$
\underbrace{C(p^H_t,\,p_t)}_{\text{均衡の単位費用関数}}\qquad=\qquad\underbrace{c_t^{-1}}_{\text{土地と中間財の競争均衡}}\tag{15}
$$

> $$C(\cdot)$$ は $$F$$ に対応する単位費用関数、$$p^H_t$$ は土地の均衡価格。ドラスティックでなければ、新しい特許は旧特許の保有者にとって最も価値が高く、既存企業が実施する。ドラスティックなら新規参入者が実施する。独占者の問題の形はどちらでも同じ。

**Cobb–Douglas の場合**

$$
\underbrace{F(x_t)}_{\text{生産関数}}\qquad=\qquad\underbrace{x_t^{\alpha}}_{\alpha\text{ は独占力の逆指標}}\tag{16}
$$

$$
\underbrace{x_t}_{\text{製造業雇用}}\qquad=\qquad\underbrace{\big(c_tw_t/\alpha^2\big)^{1/(\alpha-1)}}_{\text{一階条件 }c_tw_t=\alpha^2x_t^{\alpha-1}\text{ を解いたもの}}\tag{17}
$$

$$
\underbrace{p_t}_{\text{価格}}\qquad=\qquad\underbrace{w_t/\alpha}_{\text{費用への一定の上乗せ }1/\alpha}\tag{18}
$$

$$
\underbrace{\pi_t}_{\text{営業利潤}}\qquad=\qquad\underbrace{\frac{1-\alpha}{\alpha}}_{\text{レントの比率}}\;\underbrace{w_tx_t}_{\text{賃金支払い額}}\tag{19}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad<\qquad\underbrace{\alpha^{\alpha}}_{\text{閾値}}\tag{20}
$$

> $$\gamma<\alpha^\alpha$$ のときちょうどドラスティックなイノベーション。$$1-\alpha$$ はラーナーの独占度（価格－限界費用を価格で割った値）、$$(1-\alpha)^{-1}$$ は独占者が直面する需要の弾力性、$$1-\alpha$$ は均衡収入のうち独占者に入る割合でもある。

| 記号・項目 | 意味 |
|---|---|
| $$p_t,\ w_t,\ \pi_t$$ | 中間財価格、賃金（最終財単位）、独占者の営業利潤の流れ |
| $$\tilde x,\ \tilde p,\ \tilde\pi$$ | $$c_tw_t$$ の関数としての需要量、価格、規格化した利潤 |
| $$C,\ p^H_t$$ | 単位費用関数、土地の均衡価格 |
| $$\alpha$$ | Cobb–Douglas の指数（独占力の逆指標） |

### 1.3 研究と賃金の決定

**研究企業のベルマン方程式**

$$
\underbrace{rW_t}_{\text{資産の要求収益}}\;=\;\max_{z\ge0}\Big\{\underbrace{\lambda zV_{t+1}}_{\text{自社の成功の期待利得}}\;+\;\underbrace{\lambda(\bar n_t+z)(W_{t+1}-W_t)}_{\text{誰かが成功したときの資本利得}}\;-\;\underbrace{w_tz}_{\text{労働費用}}\Big\}\tag{21}
$$

> $$z$$ は個別企業の研究雇用、$$\bar n_t=n_t-z$$ は他企業の研究雇用の合計。企業は $$w_t$$ と $$\bar n_t$$ を所与とする。$$W_t$$ は $$t$$ 番目のイノベーション後の研究企業の価値、$$V_t$$ は $$t$$ 番目のイノベーションの特許の価値。

**自由参入とクーン＝タッカー条件**

$$
0\;=\;\max_{z\ge0}\Big\{\underbrace{\lambda zV_{t+1}}_{\text{成功の期待利得}}\;-\;\underbrace{w_tz}_{\text{労働費用}}\Big\}\tag{22}
$$

$$
\underbrace{w_t}_{\text{賃金}}\;\ge\;\underbrace{\lambda V_{t+1}}_{\text{研究の限界収益}},\qquad\underbrace{z\ge0}_{\text{研究雇用}},\qquad\text{少なくとも一方が等号}\tag{23}
$$

**特許の価値**

$$
\underbrace{V_t}_{\text{特許の価値}}\qquad=\qquad\frac{\underbrace{\pi_t}_{\text{独占利潤の流れ}}}{\underbrace{r+\lambda n_t}_{\text{割引率＋創造的破壊による消滅率}}}\tag{24}
$$

> 区間の長さが指数分布なので、利潤の流れは平均して $$1/(\lambda n_t)$$ しか続かない。分母の $$\lambda n_t$$ が創造的破壊の項で、今期の研究が増えると現在の独占者の存続期間が縮み、特許価値が下がる。

**賃金条件**

$$
\underbrace{w_t}_{\text{賃金}}\;\ge\;\underbrace{\lambda V_{t+1}}_{\text{研究の機会費用}},\qquad\underbrace{n_t\ge0}_{\text{総研究雇用}},\qquad\text{少なくとも一方が等号}\tag{25}
$$

$$
\underbrace{x_t}_{\text{製造業雇用}}\;+\;\underbrace{n_t}_{\text{研究雇用}}\qquad=\qquad\underbrace{N}_{\text{労働の総供給}},\qquad t=0,1,\dots\tag{26}
$$

$$
\underbrace{w_t}_{\text{賃金}}\;\ge\;\underbrace{\frac{\lambda\pi_{t+1}}{r+\lambda n_{t+1}}}_{\lambda V_{t+1}}\;=\;\underbrace{\frac{\tilde\pi\big(c_{t+1}w_{t+1}\big)/c_{t+1}}{(r/\lambda)+N-\tilde x\big(c_{t+1}w_{t+1}\big)}}_{\text{(24)(12)(26) を代入し }\lambda\text{ で割った形}},\qquad x_t\le N,\ \text{少なくとも一方が等号}\tag{27}
$$

> 製造業が全労働を吸収しない限り、賃金は研究の機会費用 $$\lambda V_{t+1}$$ に等しい。この式と需要曲線(10)が、$$w_t,x_t$$ を $$w_{t+1},x_{t+1}$$ の関数として決める（原論文 Figure 1）。

**ロイヤルティを排除する意味**

イノベーターは負のロイヤルティの契約を望む。各独占者に $$\tilde x(c_tw_t)$$ より多く作らせると、利潤（分子）は包絡線定理により2次の小ささしか減らないが、研究雇用 $$n_t$$ が減って分母が1次で下がり、創造的破壊を抑えられる。独占者は自分では $$n_t$$ に影響できないので、契約なしにはそうしない。原論文は負のロイヤルティが観察されないこと、または産出の監視費用で A5 を正当化する。

| 記号・項目 | 意味 |
|---|---|
| $$W_t,\ V_t$$ | 研究企業の価値、特許の価値 |
| $$z,\ \bar n_t,\ n_t$$ | 個別企業の研究雇用、他企業の研究雇用、総研究雇用 |
| $$r,\ \lambda$$ | 時間選好率（利子率）、研究の生産性 |

### 1.4 完全予見均衡

**差分方程式**

$$
\underbrace{\tilde x^{-1}(x_t)}_{c_tw_t}\;\ge\;\frac{\underbrace{\tilde\pi\big(\tilde x^{-1}(x_{t+1})\big)/\gamma}_{\text{次期の独占利潤（規格化）}}}{\underbrace{r/\lambda+N-x_{t+1}}_{\text{割引と創造的破壊}}},\qquad x_t\le N,\ \text{少なくとも一方が等号}\tag{28}
$$

$$
\underbrace{x_t}_{\text{今期の製造業雇用}}\qquad=\qquad\underbrace{\mathcal F(x_{t+1})}_{\text{次期から今期への写像}}\qquad=\qquad\underbrace{\min\big(G(x_{t+1}),\,N\big)}_{\text{全労働を超えない}}\tag{29}
$$

$$
\underbrace{G(x_{t+1})}_{\text{内点解}}\qquad=\qquad\tilde x\Bigg[\frac{\underbrace{\tilde\pi\big(\tilde x^{-1}(x_{t+1})\big)/\gamma}_{\text{次期の規格化利潤}}}{\underbrace{r/\lambda+N-x_{t+1}}_{\text{割引と創造的破壊}}}\Bigg]\tag{30}
$$

> (28) は (27) に $$w_t=\tilde x^{-1}(x_t)/c_t$$ と $$c_{t+1}=\gamma c_t$$ を使って得る。**完全予見均衡（PFE）**は、(29) をすべての $$t\ge0$$ で満たす $$[0,N]$$ 上の数列 $$\{x_t\}$$ である。方程式が前向きなので、歴史は $$x_0$$ を決めず、$$x_0$$ で番号付けられた連続体の PFE が一般に存在する。

**補題1・命題1**

写像 $$x\mapsto G(x)$$ は減少関数（$$\tilde x,\tilde\pi$$ がともに減少関数であるため）。次期の製造業雇用が増えると、次期の独占レントは増えるが、研究と創造的破壊は減る。レントの増加が優り、今期の賃金 $$w_t$$ が上がり、独占者は今期の労働需要を減らす。このため、すべての PFE は、正の成長をもつ定常均衡（SE）、成長ゼロの SE、「実の」2サイクル、no-growth trap（NGT）のどれか、またはそれに漸近的に収束し、SE は常に一意に存在する（命題1）。$$k\ge3$$ のサイクルとカオスは起こらない。

**定常均衡と2サイクル**

$$
\underbrace{\hat x}_{\text{SE の製造業雇用}}\qquad=\qquad\underbrace{\mathcal F(\hat x)}_{\text{不動点}}\tag{31}
$$

$$
\underbrace{x^0=\mathcal F(x^1)}_{\text{偶数区間}},\qquad\underbrace{x^1=\mathcal F(x^0)}_{\text{奇数区間}},\qquad\underbrace{x^1\ne x^0}_{\text{2つの異なる値}},\qquad\underbrace{N\notin\{x^0,x^1\}}_{\text{研究が止まらない}}\tag{32}
$$

> $$\hat x<N$$ なら成長は正、$$\hat x=N$$ なら成長ゼロ（研究なしにイノベーションは起こらない）。実の2サイクルでは、製造業雇用が区間ごとに2つの値を行き来する。**no-growth trap（NGT）** は (32) の最初の3条件を満たすが $$N\in\{x^0,x^1\}$$ となる組で、将来に低い製造業雇用（多い研究）が予想されるため今期の研究誘因が潰れて研究が止まる。

$$
\underbrace{G(N)}_{\text{次期が全員製造業のときの今期の雇用}}\qquad<\qquad\underbrace{x^c}_{\text{閾値}}\;\equiv\;\underbrace{G^{-1}(N)}_{G(x)=N\text{ となる点}}\tag{33}
$$

> (33) のとき NGT が存在する（原論文 Figure 2・3）。$$r$$（または $$r/\lambda$$）が十分小さければ常に成り立つので、NGT は正の均衡成長がある経済にも存在する。

**Cobb–Douglas の SE**

$$
\underbrace{\hat x}_{\text{SE}}\;=\;G(\hat x)\;=\;\Bigg[\frac{\underbrace{\tfrac{1-\alpha}{\alpha}}_{\text{レント比率}}\cdot\underbrace{\hat x^{\alpha}/\gamma}_{\text{規格化した利潤}}}{\underbrace{r/\lambda+N-\hat x}_{\text{割引と創造的破壊}}}\Bigg]^{1/(\alpha-1)}\tag{34}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\tfrac{1-\alpha}{\alpha}\,\hat x}_{\text{規格化した利潤を賃金で割った値}}}{\underbrace{r/\lambda+N-\hat x}_{\text{割引と創造的破壊}}}\tag{35}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad<\qquad\underbrace{\frac{\lambda}{r}}_{\text{到着率／利子率}}\;\underbrace{\frac{1-\alpha}{\alpha}}_{\text{レント比率}}\;\underbrace{N}_{\text{労働総量}}\qquad\Longleftrightarrow\qquad\alpha<\alpha^*\equiv\frac{\lambda N}{\lambda N+\gamma r}\tag{36}
$$

> (36) は正の成長（$$\hat x<N$$）の必要十分条件。独占力が弱すぎる（$$\alpha\ge\alpha^*$$）と、次のイノベーションの独占レントを永久に保持できても研究を呼ぶには足りない。

**傾きと2サイクルの存在**

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE での傾き}}\qquad=\qquad\underbrace{(\eta-1)}_{\text{弾力性−1}}\cdot\Bigg[\frac{\underbrace{\gamma(1-\eta)}_{\text{イノベーションの大きさ}}}{\underbrace{1-\tfrac1\eta-\tfrac{x\eta'}{\eta}}_{\text{需要の曲率}}}-1\Bigg]\tag{37}
$$

$$
\underbrace{\eta}_{\text{中間財需要の弾力性}}\qquad=\qquad\underbrace{\frac{1}{1-\alpha}}_{\text{Cobb–Douglas のとき}}\tag{38}
$$

> $$\eta(x)\equiv-F'(x)/(xF''(x))$$。命題2：$$R=r/\lambda$$ が十分小さく $$\eta$$ が1に十分近いとき、実の2サイクルが存在する。$$\eta\to1$$ で $$\mathcal F'(\hat x)\to0$$ となり、$$d\mathcal F^2/dx\,(\hat x)=\big(\mathcal F'(\hat x)\big)^2<1$$ が成り立つためである。Cobb–Douglas では $$\alpha$$ が小さく $$G(N)<x^c$$ のとき存在する。

| 記号・項目 | 意味 |
|---|---|
| $$\mathcal F,\ G$$ | 次期の製造業雇用から今期の製造業雇用への写像、その内点解 |
| $$\hat x,\ x^c,\ \alpha^*$$ | SE の製造業雇用、NGT の閾値、成長が正になる $$\alpha$$ の上限 |
| $$\eta$$ | 中間財需要の価格弾力性 |

### 1.5 均衡成長経路と産出過程

以降の 1.5〜1.10 節は、原論文に従い、経済が常に正の均衡成長にあると仮定する（$$\hat x<N$$）。

**均衡成長の条件**

$$
\underbrace{\hat x}_{\text{製造業雇用}}\;=\;\tilde x\Bigg[\frac{\underbrace{(\lambda/\gamma)\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)}_{\text{次期の規格化利潤の価値}}}{\underbrace{r+\lambda(N-\hat x)}_{\text{割引と創造的破壊}}}\Bigg]\;=\;\underbrace{G(\hat x)}_{\text{(30) の不動点}}\tag{39}
$$

> パラメータ $$(r,\lambda,\gamma,N)$$ の関数として $$G(\hat x,r,\lambda,\gamma,N)$$ とも書く。研究量は $$\hat n=N-\hat x$$。

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\tfrac{1-\alpha}{\alpha}\,(N-\hat n)}_{\text{レント比率×製造業雇用}}}{\underbrace{r/\lambda+\hat n}_{\text{割引と創造的破壊}}}\tag{40}
$$

> Cobb–Douglas では (39) が (40) になる（原論文脚注20）。

$$
\underbrace{\hat n}_{\text{均衡の研究雇用}}\qquad=\qquad\frac{\underbrace{(1-\alpha)N-\alpha\gamma r/\lambda}_{\text{正であることが成長の条件}}}{\underbrace{(1-\alpha)+\alpha\gamma}_{\text{正の定数}}}\tag{41}
$$

> (40) を $$\hat n$$ について解いた形（原論文脚注29に同じ式がある）。分子が正であることは (36) に等しい。

**比較静学のための記号**

$$
\underbrace{\mathscr H(\hat x,r,\lambda,\gamma,N)}_{\text{均衡条件の残差}}\qquad\equiv\qquad\underbrace{G(\hat x)}_{\text{(39) の右辺}}\;-\;\underbrace{\hat x}_{\text{左辺}}\tag{42}
$$

> 補題2：$$\mathscr H_{\hat x}=G'_{\hat x}-1<0,\ \mathscr H_r>0,\ \mathscr H_\lambda<0,\ \mathscr H_\gamma>0,\ \mathscr H_N+\mathscr H_{\hat x}<0$$。これから、研究量 $$\hat n$$ は、(a) $$r$$ の増加で減り、(b) $$\lambda$$ の増加で増え、(c) イノベーションの大きさの増加（$$\gamma$$ の低下）で増え、(d) $$N$$ の増加で増える（命題3）。(b) では、研究の効果が現れる速さが上がる正の効果（分子）が創造的破壊の増加（分母）に優る。(c) は次期の独占レントが今期の研究費用に比べて増えるため。(d) は成功した革新者が「独占できる」市場が大きくなるため。

$$
\underbrace{F(x)}_{\text{生産関数}}\qquad=\qquad\underbrace{\big(f(x)\big)^{\alpha}}_{0<\alpha<1,\ \alpha\text{ は独占力の逆指標}}\tag{43}
$$

$$
\underbrace{\frac{\tilde\pi\big(\tilde x^{-1}(\hat x)\big)}{\tilde x^{-1}(\hat x)}}_{\text{規格化した利潤÷効率単位の費用}}\qquad=\qquad\underbrace{\frac{\hat x}{\eta(\hat x,\alpha)-1}}_{\text{需要の弾力性 }\eta\text{ に反比例}}\tag{44}
$$

> $$\eta$$ は $$\alpha$$ とともに増えるので、この比は $$\alpha$$ とともに減る。補題3：$$\mathscr H_\alpha>0$$。命題4：独占力の増加（$$\alpha$$ の低下）は均衡成長での研究量を増やす。原論文は右辺を符号付きで印字しているが、一階条件から導くと $$\hat x/(\eta-1)>0$$（付録 T4、本記事による補足）。

**産出過程**

$$
\underbrace{y_t}_{\text{区間 }t\text{ の産出}}\qquad=\qquad\underbrace{F(\hat x)/c_t}_{\text{製造業雇用が一定の }\hat x}\tag{45}
$$

$$
\underbrace{y_{t+1}}_{\text{次の区間の産出}}\qquad=\qquad\underbrace{\gamma^{-1}}_{\text{1回のイノベーションでの増加}}\;\underbrace{y_t}_{\text{今区間の産出}}\tag{46}
$$

> 対数産出 $$\ln y(\tau)$$ は、$$\ln y_0=\ln F(H,\hat x)-\ln c_0$$ から始まる階段関数で、各段の高さは $$-\ln\gamma>0$$、段の間隔は母数 $$\lambda\hat n$$ の指数分布に従う iid の確率変数である。

$$
\underbrace{\ln y(\tau+1)}_{\text{1単位時間後}}\qquad=\qquad\underbrace{\ln y(\tau)}_{\text{現在}}\;+\;\underbrace{\epsilon(\tau)}_{\text{イノベーションによる増分}},\qquad\epsilon(\tau)\equiv(-\ln\gamma)\times\#\{\text{区間 }[\tau,\tau+1]\text{ のイノベーション}\}\tag{47}
$$

$$
\underbrace{\ln y(\tau+1)}_{\text{1単位時間後}}\qquad=\qquad\underbrace{\ln y(\tau)}_{\text{現在}}\;\underbrace{-\,\lambda\hat n\ln\gamma}_{\text{正のドリフト}}\;+\;\underbrace{e(\tau)}_{\text{平均ゼロの撹乱}}\tag{48}
$$

$$
\underbrace{e(\tau)}_{\text{撹乱}}\;\equiv\;\epsilon(\tau)+\lambda\hat n\ln\gamma\ \ \text{は iid},\qquad\underbrace{E[e(\tau)]}_{=0},\qquad\underbrace{\operatorname{var}e(\tau)}_{\text{ポアソン分散×段の高さの2乗}}\;=\;\lambda\hat n(\ln\gamma)^2\tag{49}
$$

$$
\underbrace{\mathrm{AGR}}_{\text{平均成長率}}\qquad=\qquad\underbrace{-\lambda\hat n\ln\gamma}_{\text{到着率×対数の段の高さ}}\tag{50}
$$

$$
\underbrace{\mathrm{VGR}}_{\text{成長率の変動}}\qquad=\qquad\underbrace{\lambda\hat n(\ln\gamma)^2}_{\text{到着率×段の高さの2乗}}\tag{51}
$$

> $$\epsilon(\tau)/(-\ln\gamma)$$ は母数 $$\lambda\hat n$$ のポアソン分布に従う iid 列。(50)(51) と (39) が産出の確率過程を完全に決める。非定常な過程で、離散観測の対数産出はドリフト付きランダムウォーク。パラメータ変化の符号は、命題3・4により、到着パラメータ・イノベーションの大きさ・労働量・独占力の増加が AGR を高め、利子率の上昇が AGR を下げ、VGR も同じ向きに動く。産出は決して下がらない（すべてのイノベーションが知識の増加であるため）。$$e(\tau)$$ が負なのは知識の減少ではなく平均より小さな増加で、ここでの変動は景気循環ではなく産出の確率的トレンドを表す（2サイクルでは産出が下がりうる）。

| 記号・項目 | 意味 |
|---|---|
| $$\hat n=N-\hat x$$ | 均衡の研究雇用 |
| $$\mathscr H$$ | 均衡条件の残差（比較静学用） |
| $$\eta(x,\alpha)$$ | $$F=(f)^\alpha$$ のときの中間財需要の弾力性 |
| $$\epsilon(\tau),\ e(\tau)$$ | 1単位時間の対数産出の増分、その平均からの偏差 |
| $$\mathrm{AGR},\ \mathrm{VGR}$$ | 平均成長率、成長率の変動 |

### 1.6 厚生：社会計画者との比較

社会計画者は、消費の効用（線形）の期待現在価値を最大にするように $$x_t$$ を選ぶ。計画者の値 $$Z_t$$ は $$c_t$$ が歴史的に与えられたときの最大値。

**社会計画者のベルマン方程式と解**

$$
\underbrace{rZ_t}_{\text{要求収益}}\qquad=\qquad\max_{x_t\le N}\Big\{\underbrace{F(x_t)/c_t}_{\text{産出（効用）}}\;+\;\underbrace{\lambda(N-x_t)(Z_{t+1}-Z_t)}_{\text{研究によるイノベーションの期待利得}}\Big\}\tag{52}
$$

$$
\underbrace{F'(x_t)/c_t}_{\text{製造業の限界産出}}\qquad=\qquad\underbrace{\lambda(Z_{t+1}-Z_t)}_{\text{研究の社会的限界収益}}\tag{53}
$$

$$
\underbrace{Z^*_t}_{\text{最適な値}}\;=\;\underbrace{Z^*_{t-1}/\gamma}_{\text{イノベーションで }1/\gamma\text{ 倍}}\;=\;\frac{\underbrace{F(x^*)/c_t}_{\text{最適な産出}}}{\underbrace{r+\lambda(N-x^*)(1-\gamma^{-1})}_{\text{割引率－イノベーションによる成長率}}}\tag{54}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\lambda(1-\gamma)\Big[F(x^*)/F'(x^*)-x^*\Big]}_{\text{社会的な報酬}}}{\underbrace{r+\lambda N\big(1-\gamma^{-1}\big)}_{\text{割引と、永続する利益を考慮した分母}}}\tag{55}
$$

> 最適の製造業雇用 $$x^*$$ は (55) の解。最適では、イノベーションが到着率 $$\lambda(N-x^*)=\lambda n^*$$ で起こる以外は同じ確率過程で産出が成長する。したがって、市場の AGR が最適より大きい（小さい）のは $$\hat x<(>)x^*$$ のとき。

**市場の条件との比較**

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\lambda\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{民間の報酬（利潤÷費用）}}}{\underbrace{r+\lambda(N-\hat x)}_{\text{割引と創造的破壊}}}\tag{56}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\lambda(1-\gamma)\Big(\tfrac pw-1\Big)\hat x}_{\text{社会的報酬に対応する項}}\;+\;\underbrace{\lambda\gamma\,\tfrac pw\,\hat x}_{\text{business-stealing の項}}}{\underbrace{r+\lambda N}_{\text{永続しない利益の分母}}}\tag{57}
$$

> $$p/w=F'(\hat x)/(wc)$$ は均衡成長での価格と限界費用の比。(57) の右辺は民間の報酬を次期の実質賃金で割ったもの、(55) の右辺は対応する社会的報酬を次期の研究の影の費用で割ったもの。両者には3つの違いがある。①**異時点間のスピルオーバー効果**：(55) の分母に $$-\lambda N\gamma^{-1}$$ が現れる。革新者はレントを次の区間の間しか得ないが、社会的レントは永続する。$$Z_{t+1}$$ が計画者の値にあって民間の価値 $$V_t$$ にないためで、市場は研究が過少になる（$$\hat x>x^*$$）。②**business stealing 効果**：(57) の分子に $$\lambda\gamma(p/w)\hat x$$ が現れる。革新者は壊す旧独占者のレントを内部化せず、市場は研究が過剰になる（$$\hat x<x^*$$）。③**独占の歪み**：民間の報酬は利潤、社会的報酬は総産出だから、$$(p/w-1)\hat x$$ と $$F/F'-x^*$$ が入れ替わる。どちらの向きにも働く。Cobb–Douglas では存在しない（利潤が産出に比例するため）。
> イノベーションが大きい（$$\gamma$$ が小さい）と①が優り、市場の成長は最適より遅い。独占力が強く（Cobb–Douglas で $$\alpha$$ が0に近い）、イノベーションがあまり大きくない（$$\gamma$$ があまり小さくない）と②が優り、市場の成長は最適より速い。後者の場合は、独占レントの破壊がない Romer (1988) のモデルでは起こらない。

$$
\underbrace{x^*}_{\text{最適な製造業雇用}}\qquad=\qquad\frac{\underbrace{\alpha\big[\gamma r/\lambda-N(1-\gamma)\big]}_{\text{(55) に }F/F'-x=\tfrac{1-\alpha}{\alpha}x\text{ を入れて整理}}}{\underbrace{(1-\gamma)(1-\alpha)}_{\text{正の定数}}}\tag{58}
$$

> Cobb–Douglas で (55) を $$x^*$$ について解いた形（本記事による補足。原論文の脚注25は、$$\gamma/(1-\gamma)>\lambda N/(\alpha r)$$ のとき $$n^*=0$$ になること、すなわち (58) が $$N$$ を超える角点を述べている）。$$x^*$$ が内点になるには $$\gamma>\lambda N/(r+\lambda N)$$ が必要で、$$\gamma$$ がこの下限に近づくと $$x^*$$ は0に近づく（原論文脚注24）。

| 記号・項目 | 意味 |
|---|---|
| $$Z_t,\ Z_t^*$$ | 社会計画者の値、最適での値 |
| $$x^*,\ n^*=N-x^*$$ | 最適な製造業雇用、研究雇用 |
| $$p/w$$ | 価格と限界費用の比 |

### 1.7 learning by doing

イノベーションのほかに、中間財産業の製造を通じた学習（learning by doing, lbd）を成長の第2の源泉として入れる。lbd の便益は経済全体の企業に波及し（Young, Arrow, Romer, Dasgupta–Stiglitz）、各企業は経済全体の平均 $$x$$ を所与として自分の産出 $$x(i)$$ を選ぶ。

**学習のルールと価値**

$$
\underbrace{\dot c/c}_{\text{区間内の費用の変化率}}\qquad=\qquad\underbrace{-g\,x}_{\text{製造業雇用に比例する学習}},\qquad g>0\tag{59}
$$

$$
\underbrace{V_t(\tau)}_{\text{特許の価値}}\qquad=\qquad\frac{\underbrace{\pi_t(\tau)}_{\text{利潤の流れ（学習により }g\hat x\text{ で成長）}}}{\underbrace{r+\lambda\hat n-g\hat x}_{\text{割引＋創造的破壊－利潤の成長}}}\tag{60}
$$

$$
\underbrace{V_t(\tau)}_{\text{特許の価値}}\qquad=\qquad\frac{\underbrace{\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/c_t(\tau)}_{\text{利潤の流れ}}}{\underbrace{r+\lambda N-(\lambda+g)\hat x}_{\hat n=N-\hat x\text{ を使った分母}}}\tag{61}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\lambda\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{民間の報酬}}}{\underbrace{r+\lambda N-(\lambda+g)\hat x}_{\text{(56) の分母から }g\hat x\text{ を引いた形}}}\tag{62}
$$

> (62) は (56) に $$-g\hat x$$ の項が加わっただけで、1.5〜1.6 節は $$g=0$$ の特殊ケースになる。原論文の (4.18) の印字では分子の $$\lambda$$ が見えないが、(61) と一階条件 $$w_t(\tau)=\lambda V_{t+1}(\tau)$$ から導くと $$\lambda$$ が付く（付録 A.8、本記事による補足）。

**平均成長率と変動**

$$
\underbrace{\mathrm{AGR}}_{\text{平均成長率}}\qquad=\qquad\underbrace{g(N-\hat n)}_{\text{決定論的な学習による成長}}\qquad\underbrace{-\,\lambda\hat n\ln\gamma}_{\text{確率的なイノベーションによる成長}}\tag{63}
$$

$$
\underbrace{\mathrm{VGR}}_{\text{成長率の変動}}\qquad=\qquad\underbrace{\lambda\hat n(\ln\gamma)^2}_{\text{学習は決定論的なので (51) と同じ}}\tag{64}
$$

> 学習の速さ $$g$$ の上昇は AGR に直接プラスの効果（$$g(N-\hat n)$$）を持つ一方、(62) により市場の研究量 $$\hat n$$ を増やす（学習の便益は企業の外部効果で製造業の限界収益を上げないため、市場は研究を増やし製造業を減らす）。初期の $$g$$ が十分小さい（$$-\lambda\ln\gamma-g>0$$）と間接効果は AGR を高め、大きいとかえって成長を下げうる。$$r$$ の上昇は $$\hat n$$ と VGR を下げるが、AGR への効果は曖昧（確率的な部分は下がり、決定論的な部分は上がる）。

**社会計画者の解**

$$
\underbrace{rZ\big(c_t(\tau)\big)}_{\text{要求収益}}\;=\;\max_{x\le N}\Big\{\underbrace{\tfrac{F(x)}{c_t(\tau)}}_{\text{産出}}\;+\;\underbrace{\lambda(N-x)\big[Z(\gamma c_t(\tau))-Z(c_t(\tau))\big]}_{\text{イノベーションの利得}}\;-\;\underbrace{Z'(c_t(\tau))\,g\,x\,c_t(\tau)}_{\text{学習による費用低下の利得}}\Big\}\tag{65}
$$

$$
\underbrace{Z\big(c_t(\tau)\big)}_{\text{計画者の値}}\qquad=\qquad\underbrace{\frac{1}{c_t(\tau)}}_{\text{費用の逆数に比例}}\;\underbrace{\frac{\gamma F'(x^*)}{\lambda(1-\gamma)-g\gamma}}_{\text{係数}}\tag{66}
$$

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\big[\lambda(1-\gamma)-g\gamma\big]\Big[F(x^*)/F'(x^*)-x^*\Big]}_{\text{社会的な報酬（学習を内部化）}}}{\underbrace{r+\lambda N\big(1-\gamma^{-1}\big)}_{\text{(55) と同じ分母}}}\tag{67}
$$

> 民間の均衡 (62) と社会計画者の最適 (67) の比較には、1.6 節の3つの効果に加えて、lbd による歪みが入る。$$g$$ の項が (62) の分母では市場の研究を増やし、(67) の分子では最適な研究を減らす（社会計画者は $$g$$ の上昇に製造業へ労働を移して応える）。この効果は business stealing を強める。

$$
\underbrace{\mathrm{AGR}^*-\mathrm{AGR}}_{\text{最適との差}}\qquad=\qquad\underbrace{(g+\lambda\ln\gamma)}_{\text{製造業雇用の限界的な成長への寄与}}\;\underbrace{\big(x^*-\hat x\big)}_{\text{最適との製造業雇用の差}}\tag{68}
$$

> (63) を $$\mathrm{AGR}=(g+\lambda\ln\gamma)\hat x-\lambda N\ln\gamma$$ と書き直した（本記事による補足）。$$\hat x(0)\approx x^*(0)$$ で $$g$$ を導入すると $$g$$ について微分して $$x^*-\hat x+(g+\lambda\ln\gamma)(dx^*/dg-d\hat x/dg)$$ となり、$$dx^*/dg-d\hat x/dg>0$$ なので、限界で $$\mathrm{AGR}^*(dg)<\mathrm{AGR}(dg)$$：lbd は市場の成長を速すぎるものにしうる。

| 記号・項目 | 意味 |
|---|---|
| $$g$$ | lbd の速さ |
| $$c_t(\tau)$$ | 区間 $$t$$ 内の実時間 $$\tau$$ での費用パラメータ |
| $$V_t(\tau),\ Z(c)$$ | 特許の価値、計画者の値 |

### 1.8 消費平滑

限界効用一定の仮定（A10）を外し、瞬時効用を限界効用の弾力性が一定 $$\sigma>0$$ の形にする。$$\sigma$$ の逆数が異時点間の代替の弾力性。

$$
\underbrace{u(c)}_{\text{瞬時効用}}\qquad=\qquad\underbrace{\frac{1}{1-\sigma}\,c^{1-\sigma}}_{\sigma=0\text{ が線形（これまでの分析）}}\tag{69}
$$

$$
\underbrace{\frac{u'(y_{t+1}/N)}{u'(y_t/N)}}_{\text{イノベーションによる限界効用の比}}\qquad=\qquad\underbrace{\gamma^{\sigma}}_{y_{t+1}=y_t/\gamma\text{ による低下}}\tag{70}
$$

$$
\underbrace{w_t}_{\text{賃金}}\qquad=\qquad\underbrace{\lambda\gamma^{\sigma}V_{t+1}}_{\text{成功後の限界効用の低下で割り引いた研究の収益}}\tag{71}
$$

$$
\underbrace{w_t}_{\text{賃金}}\qquad=\qquad\frac{\underbrace{\lambda\gamma^{\sigma}\pi_{t+1}}_{\text{割り引いた次期の利潤}}}{\underbrace{r+\lambda n_{t+1}}_{\text{割引と創造的破壊}}}\tag{72}
$$

$$
\underbrace{\gamma^{1-\sigma}}_{\text{左辺に }\sigma\text{ が入る}}\qquad=\qquad\frac{\underbrace{\lambda\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{民間の報酬}}}{\underbrace{r+\lambda(N-\hat x)}_{\text{割引と創造的破壊}}}\tag{73}
$$

> (73) と (56) の違いは左辺の $$\sigma$$ だけで、$$\hat x$$ と研究量 $$\hat n$$ の決まり方、AGR・VGR（(50)(51)）は同じ形のまま。比較静学も同じだが、イノベーションの大きさだけが変わる。$$\sigma<1$$（代替の弾力性が1より大）なら、イノベーションの拡大（$$\gamma$$ の低下）は (73) の左辺を下げて研究を増やす。$$\sigma>1$$ なら研究は減り、弾力性が0に十分近いと AGR と VGR も下がる。$$\gamma$$ の低下は、研究の収益を消費財単位で高めるが、イノベーション後の限界効用を下げ、$$\sigma>1$$ ではこの効用の低下が強すぎて研究の効用収益率を下げる。標準的な2期間の重複世代モデルで $$\sigma>1$$ のとき貯蓄が右下がりになるのと似ている。$$\sigma$$ の低下（代替の弾力性の上昇）は研究、AGR、VGR を増やす。

**社会計画者**

$$
\underbrace{rZ_t}_{\text{要求収益}}\qquad=\qquad\max_{x_t\le N}\Big\{\underbrace{\frac{1}{1-\sigma}\Big[F(x_t)/c_t\Big]^{1-\sigma}}_{\text{効用}}\;+\;\underbrace{\lambda(N-x_t)(Z_{t+1}-Z_t)}_{\text{イノベーションの利得}}\Big\}\tag{74}
$$

$$
\underbrace{Z^*_t}_{\text{最適な値}}\;=\;\underbrace{Z^*_{t-1}/\gamma^{1-\sigma}}_{\text{イノベーションで }\gamma^{\sigma-1}\text{ 倍}}\;=\;\underbrace{\frac{F(x^*)^{-\sigma}F'(x^*)}{\lambda\big(\gamma^{\sigma-1}-1\big)}\,c_t^{\sigma-1}}_{\text{一階条件から決まる係数}}\tag{75}
$$

$$
\underbrace{\gamma^{1-\sigma}}_{\text{左辺}}\qquad=\qquad\frac{\underbrace{\lambda\big(1-\gamma^{1-\sigma}\big)\Big[F(x^*)/F'(x^*)-x^*\Big]}_{\text{社会的な報酬（原論文の印字）}}}{\underbrace{r+\lambda N\big(1-\gamma^{\sigma-1}\big)}_{\text{分母}}}\tag{76}
$$

> 厚生分析は1.6節とほぼ同じで、(76) と (73) の比較は同じ3つの違いを示すので、市場の研究は過剰にも過少にもなる。付録 A.9 で再導出すると、$$F/F'$$ の係数に $$1/(1-\sigma)$$ が付く形になり（$$\sigma=0$$ では一致）、原論文の印字（(76)）とは異なる。差は付録 A.9 と表 A・表 B で明記する（本記事による補足）。

| 記号・項目 | 意味 |
|---|---|
| $$\sigma$$ | 限界効用の弾力性（異時点間の代替の弾力性の逆数） |
| $$u(c),\ u'(c)$$ | 瞬時効用、限界効用 |

### 1.9 イノベーションの大きさの内生化

研究企業が、イノベーションの頻度に加えて大きさも選ぶ。個別企業が、大きさ $$\tilde\gamma$$ のイノベーションを到着率 $$\lambda\tilde z$$ で起こすには、労働 $$v(\tilde z,\tilde\gamma)$$ が要る（$$v_1>0,\ v_2<0$$）。U字型費用曲線を持つ同質な企業が無限に弾力的に供給される。定常均衡では、総研究雇用 $$n$$ が一定で、各企業の $$\tilde z,\tilde\gamma$$ は定数 $$z,\gamma$$ に等しく、$$c_tw_t=cw$$ が一定。

$$
\underbrace{K(z,\gamma)}_{\text{平均費用}}\qquad\equiv\qquad\underbrace{\gamma\,v(z,\gamma)/z}_{\text{研究の産出 }z/\gamma\text{ あたりの費用}}\ \ \text{は狭義凸（A11）},\qquad\underbrace{k}_{\text{定数}}\equiv v(z,\gamma)/z\tag{77}
$$

$$
\underbrace{\Lambda}_{\text{総到着率}}\qquad=\qquad\underbrace{\frac{n}{v(z,\gamma)}}_{\text{企業数}}\;\lambda z\qquad=\qquad\underbrace{(\lambda/k)\,n}_{\text{研究労働に比例する}}\tag{78}
$$

$$
\underbrace{V_{t+1}}_{t+1\text{ 番目の特許の価値}}\;=\;\frac{\tilde\pi(cw)/c_{t+1}}{r+(\lambda/k)n}\;=\;\underbrace{\frac{\tilde\pi(cw)/(cw)}{r+(\lambda/k)n}}_{A}\;\underbrace{w_{t+1}}_{\text{賃金}}\;\equiv\;\underbrace{A\,w_{t+1}}_{\text{賃金に比例する}}\tag{79}
$$

$$
\underbrace{w_{t+1}}_{\text{次の賃金}}\;=\;\underbrace{\frac{cw}{c_{t+1}}}_{c_{t+1}w_{t+1}=cw}\;=\;\underbrace{\Big(\frac{cw}{c_t}\Big)\tilde\gamma^{-1}}_{c_{t+1}=\tilde\gamma c_t}\;=\;\underbrace{w_t\,\tilde\gamma^{-1}}_{\text{今期の賃金の }1/\tilde\gamma\text{ 倍}}\tag{80}
$$

$$
\underbrace{\max_{\tilde z,\tilde\gamma}}_{\text{企業の選択}}\;\Big\{-\underbrace{w_t\,v(\tilde z,\tilde\gamma)}_{\text{研究労働費用}}\;+\;\underbrace{\lambda\tilde z\,A\,\tilde\gamma^{-1}w_t}_{\text{成功した場合の期待利得}}\Big\}\tag{81}
$$

> 企業は $$V_{t+1}$$ が (79)(80) で決まることと、$$A$$ と $$w_t$$ を所与とする。内点解を仮定すると、自由参入により最大化した値は0。

$$
\underbrace{v_1}_{\text{労働需要の }z\text{ 微分}}\qquad=\qquad\underbrace{v\,z^{-1}}_{\text{平均費用（労働）に等しい}}\tag{82}
$$

$$
\underbrace{v_2}_{\gamma\text{ 微分}}\qquad=\qquad\underbrace{-\,v\,\gamma^{-1}}_{\text{平均費用の最小化}}\tag{83}
$$

$$
\underbrace{(\hat z,\hat\gamma)}_{\text{均衡のイノベーション}}\qquad=\qquad\underbrace{\arg\min K(z,\gamma)}_{\text{平均費用を最小にする組}}\tag{84}
$$

> A11 より (82)(83) は唯一の組 $$(\hat z,\hat\gamma)$$ を決め、それは平均費用の最小化である。どのパラメータ $$(r,\lambda,N)$$ も (84) には入らないので、$$\hat\gamma,\hat z$$ はこれらから独立で、$$\hat\gamma$$ は独占力の度合いからも独立。したがって、1.5〜1.8 節の比較静学のうち、イノベーションの大きさの効果を除く結果はそのまま成り立つ。

**社会計画者と命題5**

$$
\underbrace{rZ(c_t)}_{\text{要求収益}}\;=\;\max_{z,\gamma,m}\Big\{\underbrace{F\big(N-m\,v(z,\gamma)\big)/c_t}_{\text{産出}}\;+\;\underbrace{\lambda mz\big(Z(\gamma c_t)-Z(c_t)\big)}_{\text{イノベーションの利得}}\Big\}\tag{85}
$$

$$
\underbrace{Z(c_t)}_{\text{最適な値}}\;=\;\underbrace{\gamma^{*-1}Z(c_{t-1})}_{\text{イノベーションで }1/\gamma^*\text{ 倍}}\;=\;\frac{\underbrace{F(N-n^*)/c_t}_{\text{最適な産出}}}{\underbrace{r-(\lambda/k^*)(\gamma^{*-1}-1)\,n^*}_{\text{割引率－イノベーションによる成長率}}}\tag{86}
$$

> $$m$$ は企業数、$$k^*=v(z^*,\gamma^*)/z^*$$、$$n^*=m^*v(z^*,\gamma^*)$$。非負制約は拘束しないとする。

$$
\underbrace{v_1}_{z\text{ 微分}}\;=\;\underbrace{v\,z^{*-1}}_{(82)\text{ と同じ}}\tag{87}
$$

$$
\underbrace{v_2}_{\gamma\text{ 微分}}\;=\;\underbrace{-(1-\gamma^*)^{-1}v\,\gamma^{*-1}}_{(83)\text{ より大きな絶対値}}\tag{88}
$$

$$
\underbrace{(z^*,\gamma^*)}_{\text{社会的に最適な組}}\;=\;\underbrace{\arg\min\big\{K(z,\gamma)+a\gamma\big\}}_{\text{平均費用に }a\gamma\text{ を加えたものの最小化}},\qquad a\equiv\frac{\gamma^*v(z^*,\gamma^*)}{z^*(1-\gamma^*)}>0\tag{89}
$$

$$
\underbrace{\hat\gamma}_{\text{市場}}\qquad>\qquad\underbrace{\gamma^*}_{\text{最適}}\tag{90}
$$

> 命題5：イノベーションは市場では小さすぎる。証明は、$$K(\hat z,\hat\gamma)<K(z^*,\gamma^*)$$ と $$K(\hat z,\hat\gamma)+a\hat\gamma>K(z^*,\gamma^*)+a\gamma^*$$ から $$a\hat\gamma>a\gamma^*$$ を得て $$a>0$$ で割る（付録 A.10）。これは business stealing 効果のもう一つの現れで、イノベーションが小さいほど陳腐化の損失が革新の利得に比べて大きいのに、民間企業はこの費用を無視する。

**市場と最適の研究量の条件**

$$
\underbrace{\hat\gamma}_{\text{市場のイノベーションの大きさ}}\qquad=\qquad\frac{\underbrace{\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{民間の報酬}}}{\underbrace{\hat kr/\lambda+N-\hat x}_{\text{割引と創造的破壊}}}\tag{91}
$$

$$
\underbrace{\gamma^*}_{\text{最適な大きさ}}\qquad=\qquad\frac{\underbrace{(1-\gamma^*)\Big[F(x^*)/F'(x^*)-x^*\Big]}_{\text{社会的な報酬}}}{\underbrace{k^*r/\lambda+\big(1-\gamma^{*-1}\big)N}_{\text{分母}}}\tag{92}
$$

> $$\hat k=v(\hat z,\hat\gamma)/\hat z$$。(91) と (92) の比較は同じ3つの歪みを示す。さらに、$$\hat\gamma>\gamma^*$$ は研究を過少にする方向に、$$k^*\ne\hat k$$ も歪みを生む。研究の総量は過剰にも過少にもなる。

| 記号・項目 | 意味 |
|---|---|
| $$v(z,\gamma)$$ | 到着率 $$\lambda z$$・大きさ $$\gamma$$ のイノベーションに必要な研究労働 |
| $$K,\ k$$ | 平均費用 $$\gamma v/z$$、$$v/z$$ |
| $$m,\ n$$ | 研究企業数、総研究雇用 |
| $$a$$ | 計画者の問題を平均費用の最小化に直したときの係数 |

### 1.10 ランダムな到着パラメータ

到着パラメータ $$\lambda$$ が確率的に変わる場合を考える。$$\{\lambda_1,\dots,\lambda_m\}$$ を $$\lambda$$ の取りうる値の有限集合とし、イノベーションが起こるたびに推移行列 $$A=(a_{ij})$$ に従って新しい $$\lambda$$ が引かれ、研究企業はその値を知る。高い $$\lambda$$ の状態への推移は Schumpeter 的な波を、低い状態への推移は研究の行き詰まりを表す。均衡の確率的な対応物は、製造業雇用が状態だけに依存し時間に依存しない均衡。$$V_j/c_t$$ は、$$t$$ 番目のイノベーションを起こして状態 $$j$$ に移る価値。

$$
\underbrace{rV_i}_{\text{要求収益}}\;=\;\underbrace{\tilde\pi\Big(\lambda_i\textstyle\sum_ja_{ij}V_j/\gamma\Big)}_{\text{状態 }i\text{ の規格化利潤}}\;-\;\underbrace{\lambda_i\Big[N-\tilde x\Big(\lambda_i\textstyle\sum_ja_{ij}V_j/\gamma\Big)\Big]}_{\text{創造的破壊の率 }\lambda_in_i}V_i,\qquad i=1,\dots,m\tag{93}
$$

> 状態 $$i$$ の区間 $$t$$ の研究の限界期待収益は $$\lambda_i\sum_ja_{ij}V_j/c_{t+1}$$（研究が行われる状態では賃金に等しい）。

$$
\underbrace{n_i}_{\text{状態 }i\text{ の研究雇用}}\;\equiv\;N-\tilde x\Big(\lambda_i\textstyle\sum_ja_{ij}V_j/\gamma\Big),\qquad\underbrace{\mathrm{AGR}}_{\text{平均成長率}}\;=\;\underbrace{-f\ln\gamma}_{f\text{ は漸近的なイノベーションの頻度}}\tag{94}
$$

$$
\underbrace{f}_{\text{イノベーションの頻度}}\qquad=\qquad\sum_{i=1}^m\underbrace{\lambda_in_i}_{\text{状態 }i\text{ の到着率}}\;\underbrace{q_i}_{\text{状態 }i\text{ にいる漸近的な時間の割合}}\tag{95}
$$

**$$m=2,\ a_{ij}=1/2$$ の例**

$$
\underbrace{q_1}_{\text{状態1にいる時間の割合}}\;=\;1-q_2\;=\;\frac{\underbrace{\lambda_2n_2}_{\text{状態2の到着率}}}{\underbrace{\lambda_1n_1+\lambda_2n_2}_{\text{到着率の和}}}\tag{96}
$$

$$
\underbrace{f}_{\text{イノベーションの頻度}}\qquad=\qquad\frac{\underbrace{2\lambda_1\lambda_2\,n_1n_2}_{\text{積}}}{\underbrace{\lambda_1n_1+\lambda_2n_2}_{\text{到着率の和}}}\tag{97}
$$

$$
\underbrace{V_1}_{\text{状態1の価値}}=\big[16(V_1+V_2)\big]^{-1}-\Big\{1-\big[4(V_1+V_2)\big]^{-2}\Big\}V_1,\qquad\underbrace{V_2}_{\text{状態2の価値}}=\big[16\lambda_2(V_1+V_2)\big]^{-1}-\lambda_2\Big\{1-\big[4\lambda_2(V_1+V_2)\big]^{-2}\Big\}V_2\tag{98}
$$

> (98) は、Cobb–Douglas（$$F(x)=x^\alpha$$）で $$\alpha=\gamma=1/2,\ r=N=\lambda_1=1$$ とし、(2.10)(2.12) 相当の (17)(19) を (93) に入れた形（原論文の例）。$$\lambda_2=1$$ のとき解は $$V_1=V_2=\sqrt{3/2}/8$$、$$n_1=n_2=1/3,\ f=1/3$$。$$\lambda_2=\infty$$ のとき、原論文は $$n_1=0,\ n_2=1,\ f=0$$ と述べ、成長が消えるとする。$$\lambda_2$$ が大きいと、状態2の高い研究の見込みが創造的破壊として状態1の研究を抑え、成長を消すほどになりうる。本記事の数値解では、極限で $$V_1\to1/4,\ V_2\to0$$ となり、原論文の記載 $$V_2=3/4$$ とは合わない（結論 $$n_1=0,\ n_2=1,\ f=0$$ は一致。表 A の備考と付録 A.11 を参照）。

| 記号・項目 | 意味 |
|---|---|
| $$\lambda_i,\ a_{ij}$$ | 状態 $$i$$ の到着パラメータ、状態 $$i$$ から $$j$$ への推移確率 |
| $$V_i,\ n_i,\ q_i$$ | 状態 $$i$$ の価値、研究雇用、時間の割合 |
| $$f$$ | イノベーションの漸近的な頻度 |

### 1.11 主要帰結：対数産出はドリフト付きランダムウォークで、成長率は研究量から内生的に決まる

**主要式**

$$
\boxed{\begin{aligned}
\underbrace{\gamma}_{\text{イノベーションの係数}}&=\frac{\underbrace{\lambda\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{次期の独占レントの価値}}}{\underbrace{r+\lambda(N-\hat x)}_{\text{割引と創造的破壊}}}\\[2ex]
\underbrace{\mathrm{AGR}}_{\text{平均成長率}}&=\underbrace{-\lambda\hat n\ln\gamma}_{\text{到着率×段の高さ}}\\[1ex]
\underbrace{\mathrm{VGR}}_{\text{成長率の変動}}&=\underbrace{\lambda\hat n(\ln\gamma)^2}_{\text{到着率×段の高さの2乗}}
\end{aligned}}\tag{99}
$$

**主要式の読み方**

**ひと目で言うと**：次のイノベーションが運ぶ独占レントを、利子率と創造的破壊（自分より後の研究）で割り引いた報酬が、今期の研究の費用（賃金）と釣り合うところで、研究と製造業への労働の配分 $$\hat x,\hat n$$ が決まる。その配分が一定のまま、イノベーションがポアソンに到着し、対数産出は到着ごとに $$-\ln\gamma$$ だけ跳ぶ。したがって平均成長率と変動は、研究量・イノベーションの大きさ・独占力などから内生的に決まり、成長は確率的な階段になる。

**① 研究配分の均衡条件**

$$
\underbrace{\gamma}_{\text{イノベーションの係数}}\qquad=\qquad\frac{\underbrace{\lambda\,\tilde\pi\big(\tilde x^{-1}(\hat x)\big)/\tilde x^{-1}(\hat x)}_{\text{次期の独占レントの価値}}}{\underbrace{r+\lambda(N-\hat x)}_{\text{割引と創造的破壊}}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\gamma$$ | 1回のイノベーションの費用低下係数 | 研究の限界収益を賃金 $$c_tw_t$$ で割ったものが $$\gamma$$ に等しい（(39) と同値、$$c_{t+1}=\gamma c_t$$ による）。 |
| $$\lambda\tilde\pi/\tilde x^{-1}$$ | 次期の独占レントの価値（賃金で割った値） | 独占者の営業利潤の流れ（(13)）に研究の生産性を掛けたもの。A8 の下で $$\tilde\pi$$ は減少関数。 |
| $$r+\lambda(N-\hat x)$$ | 割引と創造的破壊 | $$\lambda\hat n$$ が創造的破壊の項。今期の研究が増えるとレントの寿命が縮む（(24)）。 |

**意味**：研究への配分は、「レントの価値」が「賃金で測った研究費用」と釣り合う点で決まる。**結論へのつながり**：この条件の解が一意で（命題1）、$$\hat n>0$$ のとき成長が正。Cobb–Douglas では $$\alpha<\alpha^*$$（(36)）が必要十分。

**② 平均成長率**

$$
\underbrace{\mathrm{AGR}}_{\text{平均成長率}}\qquad=\qquad\underbrace{-\lambda\hat n\ln\gamma}_{\text{到着率×段の高さ}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\lambda\hat n$$ | イノベーションの到着率 | 研究量 $$\hat n$$ は ① から決まり、$$r$$ で減り、$$\lambda,N$$、イノベーションの大きさ、独占力で増える（命題3・4）。 |
| $$-\ln\gamma$$ | 1回の到着での対数産出の増分 | 正の定数（(46)）。 |

**意味**：成長は、到着率に段の高さを掛けたもの。**結論へのつながり**：経済の平均成長率が、技術の外生的な進歩でなく、研究への資源配分から内生的に決まる（命題3・4）。

**③ 成長率の変動**

$$
\underbrace{\mathrm{VGR}}_{\text{成長率の変動}}\qquad=\qquad\underbrace{\lambda\hat n(\ln\gamma)^2}_{\text{到着率×段の高さの2乗}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\lambda\hat n$$ | 到着率（ポアソンの分散） | ポアソンでは平均と分散が等しい（(49)）。 |
| $$(\ln\gamma)^2$$ | 段の高さの2乗 | 分散は高さの2乗に比例する。 |

**意味**：産出の確率的な揺れは、成長を決める経済要因と同じもので決まる。**結論へのつながり**：技術ショックの分布が政策や選好に反応して変わる（Lucas 批判の対象になる）。研究が成長を生まない均衡では VGR も0。

**主要式のつながり**

```
(39)（研究配分 x̂, n̂ を決める）
   ├→ (50) AGR = -λ n̂ ln γ   ← 到着率 λ n̂ と段の高さ -ln γ
   └→ (51) VGR = λ n̂ (ln γ)^2
          ↑
   (48)(49)：ln y はドリフト AGR・分散 VGR のランダムウォーク
```

**比較静学**

| 変化 | 結果 | 符号・式 |
|---|---|---|
| 利子率 $$r$$ の上昇 | $$\hat n$$ が減り、AGR・VGR が下がる | 命題3(a)、$$\mathscr H_r>0$$ |
| 到着パラメータ $$\lambda$$ の上昇 | $$\hat n$$ が増え、AGR・VGR が上がる | 命題3(b)、$$\mathscr H_\lambda<0$$ |
| イノベーションの拡大（$$\gamma$$ の低下） | $$\hat n$$、AGR、VGR が増える（$$\sigma>1$$ では逆もありうる） | 命題3(c)、1.8節 |
| 労働量 $$N$$ の増加 | $$\hat n$$ が増える（大きい経済ほど速く成長する含意） | 命題3(d)、(40)で $$N$$ について2倍以上 |
| 独占力の上昇（$$\alpha$$ の低下） | $$\hat n$$ が増え、AGR・VGR が上がる | 命題4、補題3 |
| 学習の速さ $$g$$ の上昇 | 市場は研究を増やす。AGR は $$g$$ が小さければ上がる | 1.7節、(63) |
| 成長の最適性 | 速すぎも遅すぎもありうる | 1.6節、$$\hat x\lessgtr x^*$$ |
| イノベーションの大きさ | 市場では小さすぎる | 命題5、(90) |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 |
|---|---|
| 産出トレンドに確率的な要素（Nelson–Plosser、Campbell–Mankiw） | イノベーションがポアソンに到着し、対数産出がドリフト付きランダムウォークになる（(48)(49)）。内生成長モデルに外生ショックを足す必要がない。 |
| 成長の変動が政策・選好で変わる | VGR が研究量と同じ要因で決まる（(51)）。 |
| 将来の高い研究水準が今日の研究を妨げる | 創造的破壊の項 $$\lambda n$$ が (24) の分母に入り、将来の研究が現在のレントを壊す。 |
| 独占力と成長 | $$\alpha$$ が小さいほど研究・AGR が増え、独占力が弱すぎる（$$\alpha\ge\alpha^*$$）と成長が起こらない。 |
| 市場経済の成長が速すぎることと遅すぎること | business stealing 効果と異時点間スピルオーバーの綱引き（(55)(57)）。 |
| イノベーションが小さすぎる | business stealing が小さな革新を選ばせる（命題5）。 |
| 研究の停止（no-growth trap）と2サイクル | 完全予見均衡で、将来の研究予想が現在の誘因を潰す（(29)(33)）。 |
| 既存企業と新規参入者の役割分担（原論文の予測） | 非ドラスティックなイノベーションは既存企業が、ドラスティックなものは新規参入者が実施する（(20)）。 |

## 3. 整理している点 {#sec3}

- 成長を「技術進歩」に一本化し、技術進歩を研究企業の最適化の結果として内生化している。成長の確率的な性質（ランダムウォーク）も研究の均衡量から決まる。
- 内生成長で従来は正の外部性（スピルオーバー）しかなかったところに、負の外部性（陳腐化）を加え、成長が過大にも過小にもなる条件を、3つ（4つ）の効果に分解している。
- 研究・製造業の間の労働配分という1本の差分方程式（(29)）に、定常均衡・2サイクル・no-growth trap をまとめている。

## 4. 対象外の現象 {#sec4}

### 4.1 論文が主張しないこと

- 景気循環の完全な説明：産出は下がらず、ランダムな変動は産出のトレンドを描くと原論文自身が述べる（2サイクルを除く）。
- 国際比較・人口規模と成長の関係：$$N$$ が大きいほど成長が速いという含意は望ましくなく、モデルは修正なしにこの関係を語らないと原論文が述べる。
- 2サイクルの実証的な重要性：学習の下での不安定性、研究の変動の大きさの問題を未解決とする。
- 資本（物的・人的・R&D 資本）、失業、総需要の外部性は扱わない（原論文の結論が今後の課題として挙げる）。

### 4.2 結論を支えている暗黙の仮定

| 暗黙の仮定 | 外すと何が変わるか | 原論文は検討しているか |
|---|---|---|
| 特許・反トラスト法の執行が外生的で完全（A5）。 | 独占レントの大きさ（$$\alpha$$）と創造的破壊の程度が執行に左右され、成長の水準と比較静学が変わる。 | 検討していない（本記事による補足）。 |
| ロイヤルティなど条件付き契約が排除される（A5）。 | 負のロイヤルティで創造的破壊を抑えられ、特許の価値と研究の誘因が変わる。 | 検討している（1.3 節）。 |
| 研究が収穫一定で、到着率が一定、イノベーションの大きさが一定（A3, A4）。 | 到着率が確率的になると研究が阻害されうる（1.10 節）。大きさの内生化で小さすぎる結果が出る（1.9 節）。 | 一部を検討している（脚注8、第6〜7章）。 |
| 完全予見・合理的期待の下での均衡選択。 | 学習の下で不安定な 2 サイクルは観察されない可能性がある。 | 検討している（第3章の結び）。 |

### 4.4 未解決の問い・今後の課題

- イノベーションの大きさが徐々に低下し、技術が最終的に有界であるケース（原論文）。
- 部門間の構造を豊かにして普及の動学と部門間スピルオーバーの規範的効果を調べること（原論文）。
- 資本・失業・総需要の外部性を導入し、技術変化と景気循環の相互作用を調べること（原論文）。

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Schumpeter, J. A. (1942). Capitalism, Socialism and Democracy. New York: Harper & Brothers.
  - 創造的破壊の概念を提示した著作で、本モデルの出発点。独占レントが研究の誘因となり、次のイノベーションがそれを壊す。
- **[前提]** Romer, P. M. (1986). Increasing Returns and Long-Run Growth. *Journal of Political Economy*, 94(5), 1002–1037.
  - 知識のスピルオーバーによる内生成長モデル。本論文は、スピルオーバーしかない（成長が過小になる）枠組みに陳腐化を加える。
- **[前提]** Lucas, R. E., Jr. (1988). On the Mechanics of Economic Development. *Journal of Monetary Economics*, 22(1), 3–42.
  - 人的資本の蓄積による内生成長。本論文が出発点とする内生成長の第2の柱。
- **[前提]** Reinganum, J. F. (1985). Innovation and Industry Evolution. *Quarterly Journal of Economics*, 100(1), 81–99.
  - 創造的破壊に近い特許競争の連続を扱った論文。本論文はこれを一般均衡に埋め込む。
- **[対抗]** Romer, P. M. (1990). Endogenous Technological Change. *Journal of Political Economy*, 98(5, Part 2), S71–S102.
  - 新しい中間財が既存財を置き換えない（陳腐化なし）モデルで、成長は市場で過小になる。本論文は陳腐化を入れて、過大な成長もありうることを示す。
- **[拡張]** Aghion, P., & Howitt, P. (1994). Growth and Unemployment. *Review of Economic Studies*, 61(3), 477–494.
  - 本論文の枠組みに労働市場の摩擦（失業）を入れた拡張。結論で挙げた今後の課題に対応する。
- **[対抗]** Aghion, P., Bloom, N., Blundell, R., Griffith, R., & Howitt, P. (2005). Competition and Innovation: An Inverted-U Relationship. *Quarterly Journal of Economics*, 120(2), 701–728.
  - 競争と研究の関係が逆U字になることを示す。独占力が強いほど研究が増えるという本論文の命題4と異なる関係を出す。
- **[後続]** Aghion, P., Akcigit, U., & Howitt, P. (2014). What Do We Learn From Schumpeterian Growth Theory? In P. Aghion & S. N. Durlauf (Eds.), *Handbook of Economic Growth*, Vol. 2B, 515–563.
  - シュンペーター的成長理論のサーベイで、本論文以降の発展を整理している。

---

## 付録：導出手順 {#appendix}

### A.0 構造図 {#a0}

```
[A1〜A9] 技術・特許・独占・研究
   │
   ├→ 独占者の問題 (9)(10)(11)(12)(13)   … A.2
   │      └ Cobb–Douglas (17)(18)(19)
   │
   ├→ 研究の価値 (21)(22)(23)(24)(25)(26)(27)  … A.3
   │
   ├→ 完全予見均衡 (28)(29)(30)              … A.4
   │      ├ 定常均衡 (35)(36)(41)
   │      └ 傾き (37)(38)                      … A.5
   │
   ├→ 均衡成長 (39)(40)
   │      └ 産出過程 (45)〜(51)                 … A.6
   │
   ├→ 社会計画者 (52)〜(57)(58)                … A.7
   ├→ learning by doing (59)〜(68)             … A.8
   ├→ 消費平滑 (71)〜(76)                        … A.9
   ├→ イノベーションの大きさの内生化 (77)〜(92)    … A.10
   └→ ランダムな到着パラメータ (93)〜(98)        … A.11
```

### A.1 使う道具 {#a1}

数値例は、[A.12 の表B](#examples) にある。

**T1 指数分布の割引**

$$
\underbrace{E\big[e^{-rT}\big]}_{\text{割引因子の期待値}}\;=\;\frac{\underbrace{\rho}_{\text{到着率}}}{\underbrace{r+\rho}_{\text{割引率＋到着率}}},\qquad T\sim\text{Exp}(\rho)\tag{100}
$$

$$
\underbrace{E\!\int_0^Te^{-rs}\,\mathrm ds}_{\text{定額の流れの割引現在価値}}\;=\;\frac{1}{r}\Big(1-\underbrace{E\big[e^{-rT}\big]}_{\rho/(r+\rho)}\Big)\;=\;\frac{1}{\underbrace{r+\rho}_{\text{割引率＋到着率}}}\tag{101}
$$

> 区間の長さが指数分布のとき、利潤の流れ1単位の価値は $$1/(r+\rho)$$。(24) の分母を作る。

**T2 独立な指数分布の最小**

$$
\underbrace{T=\min(T',T'')}_{\text{最初の到着}}\sim\text{Exp}\big(\underbrace{\rho'+\rho''}_{\text{到着率の和}}\big),\qquad\underbrace{\Pr(T=T''\mid T)}_{\text{$T''$ が先に到着する確率}}\;=\;\frac{\rho''}{\rho'+\rho''}\tag{102}
$$

> $$T'\sim\text{Exp}(\rho'),\ T''\sim\text{Exp}(\rho'')$$ が独立のとき。他社の到着と自社の到着の競争に使う。

**T3 ポアソン過程の平均と分散**

$$
\underbrace{E[\mathcal N]}_{\text{到着回数の平均}}\;=\;\underbrace{\operatorname{var}(\mathcal N)}_{\text{分散}}\;=\;\underbrace{\rho}_{\text{単位時間の到着率}},\qquad\mathcal N\sim\text{Poisson}(\rho)\tag{103}
$$

> 単位時間あたりの到着回数の分布。(49) の分散を作る。

**T4 弾力性と限界収入**

$$
\underbrace{c_tw_t}_{\text{限界収入}}\;=\;\underbrace{F'(x)\Big(1-\frac1{\eta(x)}\Big)}_{\text{(9) の右辺を }\eta\equiv-F'/(xF'')\text{ で書く}},\qquad\underbrace{\frac{\tilde\pi}{c_tw_t}}_{\text{利潤÷費用}}\;=\;\underbrace{\frac{x}{\eta-1}}_{\text{(9)(13) を使う}}\tag{104}
$$

> (9) は $$F'+xF''=F'(1+xF''/F')=F'(1-1/\eta)$$。(13) の $$\tilde\pi=-x^2F''=x^2F'/(x\eta)$$ を割ると右辺を得る。(44) の根拠。

**T5 包絡線定理**

$$
\underbrace{\frac{d\tilde\pi(m)}{dm}}_{\text{最大化した利潤の微分}}\;=\;\underbrace{-\tilde x(m)}_{\text{最適な数量に費用を掛けた量}},\qquad\tilde\pi(m)=\max_x\big[F'(x)-m\big]x\tag{105}
$$

> $$m=c_tw_t$$。最適な $$x$$ の変化は1次の効果を持たないので、$$m$$ の直接効果だけが残る。A.5 で使う。

**T6 値関数の推測解**

$$
\underbrace{Z(c)}_{\text{計画者の値}}\;=\;\underbrace{\Phi/c}_{\text{係数 }\Phi\text{ を未定}},\qquad\underbrace{Z(\gamma c)-Z(c)}_{\text{1回のイノベーションでの変化}}\;=\;\frac{\Phi\,(1-\gamma)}{\gamma\,c}\tag{106}
$$

> 産出が $$1/c$$ に比例するので値も $$1/c$$ に比例する。A.7・A.8・A.10 で使う。

**T7 合成関数の微分**

$$
\underbrace{\frac{d\,\mathcal F^2}{dx}(\hat x)}_{\text{2回合成の傾き}}\;=\;\underbrace{\mathcal F'(\mathcal F(\hat x))\,\mathcal F'(\hat x)}_{\text{連鎖律}}\;=\;\underbrace{\big(\mathcal F'(\hat x)\big)^2}_{\mathcal F(\hat x)=\hat x\text{ のとき}}\tag{107}
$$

> 命題2の証明（SE での $$\mathcal F^2$$ の傾きが1より小さいこと）に使う。

### A.2 中間財独占者の問題の導出 {#a2}

数値例は、[A.12 の表B](#examples) にある。

**Step 1　独占者の利潤の微分**〔使う仮定：A5, A6〕

$$
\underbrace{\frac{d}{dx}\Big\{\big[F'(x)/c_t-w_t\big]x\Big\}}_{\text{利潤の微分}}\;=\;\underbrace{\big[F'(x)+xF''(x)\big]/c_t}_{\text{限界収入}}\;-\;\underbrace{w_t}_{\text{限界費用}}\tag{108}
$$

> 右辺 $$=0$$ が (9)。

**Step 2　限界収入の逓減と一意性**〔使う仮定：A8〕

$$
\underbrace{\frac{d}{dx}\big[F'(x)+xF''(x)\big]}_{\text{限界収入の微分}}\;=\;\underbrace{2F''(x)+xF'''(x)}_{\text{A8 の左辺}}\;<\;0\tag{109}
$$

> 限界収入が減少関数なので、(9) は $$c_tw_t$$ に対して一意な解を持つ。$$c_tw_t$$ が上がれば解は下がる（(10)）。

**Step 3　利潤の別の形**

$$
\underbrace{\tilde\pi}_{\text{規格化した利潤}}\;=\;\big[\tilde p-c_tw_t\big]\tilde x\;=\;\underbrace{\big[F'(\tilde x)-\big(F'(\tilde x)+\tilde xF''(\tilde x)\big)\big]\tilde x}_{\text{(9) で }c_tw_t\text{ を置き換え}}\;=\;\underbrace{-\,\tilde x^2F''(\tilde x)}_{(13)}\tag{110}
$$

**Step 4　Cobb–Douglas の一階条件**〔使う仮定：A1〕

$$
\underbrace{c_tw_t}_{\text{(9)}}\;=\;\underbrace{\alpha x^{\alpha-1}}_{F'}\;+\;\underbrace{x\cdot\alpha(\alpha-1)x^{\alpha-2}}_{xF''}\;=\;\underbrace{\alpha^2x^{\alpha-1}}_{\text{整理}}\tag{111}
$$

**Step 5　解と価格**

$$
\underbrace{p_t}_{\text{価格}}\;=\;\frac{\alpha x_t^{\alpha-1}}{c_t}\;=\;\underbrace{\frac{c_tw_t/\alpha}{c_t}}_{\alpha x^{\alpha-1}=c_tw_t/\alpha\text{（(111)）}}\;=\;\underbrace{w_t/\alpha}_{(18)}\tag{112}
$$

> $$x$$ について (111) を解くと (17) を得る。

**Step 6　利潤**

$$
\underbrace{\pi_t}_{\text{営業利潤}}\;=\;\underbrace{\big(p_t-w_t\big)x_t}_{\text{（価格－限界費用）×数量}}\;=\;\underbrace{\Big(\frac1\alpha-1\Big)w_tx_t}_{p_t=w_t/\alpha}\;=\;\underbrace{\frac{1-\alpha}{\alpha}\,w_tx_t}_{(19)}\tag{113}
$$

**Step 7　A8 の Cobb–Douglas での確認**

$$
\underbrace{2F''+xF'''}_{\text{A8 の左辺}}\;=\;\underbrace{\alpha(\alpha-1)x^{\alpha-2}\big[2+(\alpha-2)\big]}_{F''=\alpha(\alpha-1)x^{\alpha-2},\ F'''=\alpha(\alpha-1)(\alpha-2)x^{\alpha-3}}\;=\;\underbrace{\alpha^2(\alpha-1)x^{\alpha-2}}_{<0}\tag{114}
$$

**Step 8　規格化した利潤と費用の関係（後で使う）**

$$
\underbrace{\tilde\pi\big(\tilde x^{-1}(x)\big)}_{\text{規格化した利潤}}\;=\;\underbrace{\alpha(1-\alpha)\,x^{\alpha}}_{\tilde x^{-1}(x)=\alpha^2x^{\alpha-1}\text{ を (110) に入れた値}}\tag{115}
$$

**確認**

Cobb–Douglas の価格と利潤は、一般の (9)(13) と一致する。

| 入力・使う道具 | 内容 |
|---|---|
| (9), A8, T4 | Step 1〜3：一般の独占者の解と利潤 |
| Cobb–Douglas | Step 4〜8：$$x_t,\ p_t=w_t/\alpha,\ \pi_t,\ \tilde\pi$$ |
| 確認 | (113) の値が (19) と一致 |

### A.3 研究の価値と賃金条件の導出 {#a3}

数値例は、[A.12 の表B](#examples) にある。（原論文脚注10の別導出に従う。）

**Step 1　次のイノベーションまでの時間**〔使う仮定：A3, A7〕

$$
\underbrace{T}_{\text{次のイノベーションまでの時間}}\;=\;\min(T',T''),\qquad\underbrace{T'\sim\text{Exp}(\lambda\bar n_t)}_{\text{他企業}},\quad\underbrace{T''\sim\text{Exp}(\lambda z)}_{\text{この企業}},\qquad\underbrace{T\sim\text{Exp}\big(\lambda(\bar n_t+z)\big)}_{\text{(102)}}\tag{116}
$$

**Step 2　この企業が勝つ確率**

$$
\underbrace{\Pr(T=T''\mid T)}_{\text{自社が成功する確率}}\;=\;\underbrace{\frac{z}{\bar n_t+z}}_{\text{(102)}}\tag{117}
$$

**Step 3　時間 $$T$$ までの価値**

$$
\underbrace{W_t(T)}_{\text{条件付きの価値}}\;=\;\underbrace{e^{-rT}\Big[W_{t+1}+\frac{z}{\bar n_t+z}V_{t+1}\Big]}_{\text{到着後の価値の割引}}\;-\;\underbrace{\frac{1}{r}\big(1-e^{-rT}\big)\,w_tz}_{\text{研究労働費用の割引総額}}\tag{118}
$$

**Step 4　期待値をとる**

$$
\underbrace{W_t}_{\text{企業の価値}}\;=\;\max_{z\ge0}\;\frac{\underbrace{\lambda(\bar n_t+z)W_{t+1}+\lambda zV_{t+1}-w_tz}_{\text{(100) を (118) に適用}}}{\underbrace{r+\lambda(\bar n_t+z)}_{\text{割引率＋到着率}}}\tag{119}
$$

**Step 5　(21) との同値**

$$
\underbrace{rW_t+\lambda(\bar n_t+z)W_t}_{(119)\text{ の分母を払う}}\;=\;\underbrace{\lambda(\bar n_t+z)W_{t+1}+\lambda zV_{t+1}-w_tz}_{\text{分子}}\;\Longrightarrow\;(21)\tag{120}
$$

**Step 6　自由参入と (23)**

$$
\underbrace{W_t=W_{t+1}=0}_{\text{自由参入}}\;\Longrightarrow\;0=\max_{z\ge0}\big\{\lambda zV_{t+1}-w_tz\big\}\;\Longrightarrow\;\underbrace{w_t\ge\lambda V_{t+1},\ z\ge0\text{（少なくとも一方が等号）}}_{(23)}\tag{121}
$$

**Step 7　特許の価値**〔使う仮定：A5〕

$$
\underbrace{V_t}_{\text{特許の価値}}\;=\;\underbrace{\pi_t\,E\!\int_0^{\Delta_t}e^{-rs}\,\mathrm ds}_{\text{一定の利潤を区間の長さの間受け取る}}\;=\;\underbrace{\pi_t/(r+\lambda n_t)}_{\text{(101)}\ \rho=\lambda n_t}\tag{122}
$$

**Step 8　(27) の導出**

$$
\underbrace{w_t}_{\text{賃金}}\;\ge\;\underbrace{\lambda V_{t+1}}_{(25)}\;=\;\underbrace{\frac{\lambda\,\tilde\pi(c_{t+1}w_{t+1})/c_{t+1}}{r+\lambda(N-\tilde x(c_{t+1}w_{t+1}))}}_{(12)(122)\ \text{と}\ n_{t+1}=N-x_{t+1}}\;=\;\underbrace{\frac{\tilde\pi(c_{t+1}w_{t+1})/c_{t+1}}{(r/\lambda)+N-\tilde x(c_{t+1}w_{t+1})}}_{\text{分子と分母を }\lambda\text{ で割る}}\tag{123}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T1, T2 | Step 1〜4：指数分布の最小と割引 |
| (21)(22)(23) | Step 5〜6：自由参入の条件 |
| (24)(27) | Step 7〜8：特許価値と賃金条件 |
| 確認 | (123) の右辺の値が (27) の右辺と一致 |

### A.4 完全予見均衡と定常均衡の導出 {#a4}

数値例は、[A.12 の表B](#examples) にある。

**Step 0　補題1**〔使う仮定：A8, A9〕

> $$x$$ が上がる → $$\tilde x^{-1}(x)$$ が下がる（$$\tilde x$$ が減少関数）→ $$\tilde\pi(\cdot)$$ が上がる（$$\tilde\pi$$ が減少関数）。分母 $$r/\lambda+N-x$$ は下がるので比 $$\tilde\pi/\gamma/(\cdot)$$ が上がり、$$\tilde x$$ が減少関数なので $$G(x)$$ は下がる。したがって $$G$$ は減少関数。

**Step 1　(28) の導出**

$$
\underbrace{w_t}_{\text{賃金}}\;=\;\underbrace{\tilde x^{-1}(x_t)/c_t}_{(10)\text{ の逆}},\qquad\underbrace{c_{t+1}}_{\text{次期の費用}}\;=\;\underbrace{\gamma\,c_t}_{(4)}\ \ \Longrightarrow\ \ (27)\times c_t\ \text{が}\ (28)\tag{124}
$$

**Step 2　Cobb–Douglas の $$G$$**

$$
\underbrace{G(x)}_{\text{内点解}}\;=\;\Bigg[\frac{\tfrac{1}{\gamma}\,\alpha(1-\alpha)x^{\alpha}/\alpha^2}{r/\lambda+N-x}\Bigg]^{1/(\alpha-1)}\;=\;\underbrace{\Bigg[\frac{\tfrac{1-\alpha}{\alpha}\,x^{\alpha}/\gamma}{r/\lambda+N-x}\Bigg]^{1/(\alpha-1)}}_{(34)}\tag{125}
$$

> (115) と $$\tilde x(u)=(u/\alpha^2)^{1/(\alpha-1)}$$ を (30) に代入した。

**Step 3　不動点から (35)**

$$
\underbrace{x^{\alpha-1}}_{\hat x=G(\hat x)\text{ の両辺を }(\alpha-1)\text{ 乗}}\;=\;\frac{\tfrac{1-\alpha}{\alpha}\,x^{\alpha}/\gamma}{r/\lambda+N-x}\ \Longrightarrow\ \underbrace{\gamma=\frac{\tfrac{1-\alpha}{\alpha}\,x}{r/\lambda+N-x}}_{x^{\alpha}/x^{\alpha-1}=x}\tag{126}
$$

**Step 4　正の成長の条件**

$$
\underbrace{\hat x<N}_{\text{正の成長}}\;\Longleftrightarrow\;\underbrace{\gamma<\frac{\tfrac{1-\alpha}{\alpha}\,N}{r/\lambda}}_{(126)\text{ の右辺は }x\text{ の増加関数で }x=N\text{ の値と比べる}}\;\Longleftrightarrow\;\underbrace{\alpha<\frac{\lambda N}{\lambda N+\gamma r}}_{(36)}\tag{127}
$$

**Step 5　解の閉じた形**

$$
\underbrace{\hat x}_{\text{SE}}\;=\;\frac{\underbrace{\gamma\,(r/\lambda+N)}_{(126)\text{ を }x\text{ について解く}}}{\underbrace{\tfrac{1-\alpha}{\alpha}+\gamma}_{\text{正の定数}}}\;,\qquad\underbrace{\hat n}_{N-\hat x}\;=\;(41)\tag{128}
$$

**確認**

(128) の $$\hat x$$ を (35) に代入すると $$\gamma$$ に戻る。

| 入力・使う道具 | 内容 |
|---|---|
| 補題1, (115) | Step 0〜2：写像 $$G$$ の形 |
| 不動点・代数 | Step 3〜5：(35)(36)(41) |
| 確認 | $$\hat x$$ を (35) に戻して $$\gamma$$ が一致 |

### A.5 傾き $$\mathcal F'(\hat x)$$ の導出 {#a5}

数値例は、[A.12 の表B](#examples) にある。（原論文 Appendix 2。）記号：$$m\equiv c_tw_t=\tilde x^{-1}(\hat x),\ D\equiv r/\lambda+N-\hat x$$。

**Step 1　連鎖律**〔使う仮定：A8〕

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE での傾き}}\;=\;\frac{\underbrace{\tilde x'(m)}_{\text{外側の微分}}}{\underbrace{\gamma D}_{\text{分母}}}\Bigg[\underbrace{\frac{\tilde\pi'(m)}{\tilde x'(m)}}_{\tilde\pi\text{ の変化}}+\underbrace{\frac{\tilde\pi(m)}{D}}_{\text{分母の変化}}\Bigg]\tag{129}
$$

**Step 2　SE の条件を使う**

$$
\underbrace{\frac{\tilde\pi(m)}{D}}_{\text{(39) の }x=\hat x\text{ での値}}\;=\;\underbrace{\gamma\,m}_{\text{SE：}\gamma D\,m=\tilde\pi(m)},\qquad\underbrace{\mathcal F'(\hat x)}_{\text{整理}}\;=\;\frac{1}{\gamma D}\Big[\tilde\pi'(m)+\gamma\,m\,\tilde x'(m)\Big]\tag{130}
$$

**Step 3　包絡線**

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE での傾き}}\;=\;\underbrace{\frac{m}{\tilde\pi(m)}}_{1/(\gamma D)\text{ を (130) で置換}}\Big[\underbrace{-\tilde x(m)}_{(105)}+\gamma\,m\,\tilde x'(m)\Big]\tag{131}
$$

**Step 4　弾力性で書く**

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE での傾き}}\;=\;\underbrace{(\eta-1)}_{m\tilde x/\tilde\pi\ \text{(104)}}\Big(-\gamma\,\eta^{x}_{m}-1\Big),\qquad\eta^x_m\equiv-\frac{m\,\tilde x'(m)}{\tilde x(m)}\tag{132}
$$

**Step 5　需要量の弾力性**

$$
\underbrace{\eta^x_m}_{\tilde x\text{ の費用弾力性}}\;=\;\underbrace{\frac{\eta-1}{1-\tfrac1\eta-\tfrac{x\eta'}{\eta}}}_{F'(x)(1-1/\eta(x))=m\text{ を }m\text{ で微分}}\tag{133}
$$

**Step 6　(37)**

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE での傾き}}\;=\;(\eta-1)\Big[\underbrace{\frac{\gamma(1-\eta)}{1-\tfrac1\eta-\tfrac{x\eta'}{\eta}}}_{-\gamma\eta^x_m}-1\Big]\;\Longrightarrow\;(37)\tag{134}
$$

**Step 7　Cobb–Douglas**

$$
\underbrace{\mathcal F'(\hat x)}_{\text{SE の傾き}}\;=\;\underbrace{-\frac{\alpha(1-\alpha+\gamma)}{(1-\alpha)^2}}_{\eta=1/(1-\alpha),\ \eta'=0\ \text{を (134) に代入}}\tag{135}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T4, T5, T7 | Step 1〜6：連鎖律・包絡線・弾力性 |
| (38) | Step 7：Cobb–Douglas の傾き |
| 確認 | $$G$$ の数値微分が (135) と一致（表B） |

### A.6 産出過程の導出 {#a6}

数値例は、[A.12 の表B](#examples) にある。

**Step 1　1単位時間のイノベーション回数**〔使う仮定：A3〕

$$
\underbrace{\epsilon(\tau)/(-\ln\gamma)}_{[\tau,\tau+1]\text{ の到着回数}}\;\sim\;\text{Poisson}(\lambda\hat n),\qquad\underbrace{E[\epsilon(\tau)]}_{=\ (-\ln\gamma)\lambda\hat n},\qquad\underbrace{\operatorname{var}\epsilon(\tau)}_{=\ (\ln\gamma)^2\lambda\hat n\ \text{(103)}}\tag{136}
$$

**Step 2　ドリフトと撹乱**

$$
\underbrace{e(\tau)}_{\text{(49) の撹乱}}\;=\;\epsilon(\tau)-E[\epsilon(\tau)]\;=\;\underbrace{\epsilon(\tau)+\lambda\hat n\ln\gamma}_{\text{(136) の平均を引く}}\tag{137}
$$

**Step 3　AGR と VGR**

$$
\underbrace{\mathrm{AGR}}_{E[\epsilon]}\;=\;\underbrace{-\lambda\hat n\ln\gamma}_{(50)},\qquad\underbrace{\mathrm{VGR}}_{\operatorname{var}e}\;=\;\underbrace{\lambda\hat n(\ln\gamma)^2}_{(51)}\tag{138}
$$

**Step 4　1区間の産出の跳び**

$$
\underbrace{\ln y_{t+1}-\ln y_t}_{\text{産出の対数の変化}}\;=\;\underbrace{\ln\!\big(\gamma^{-1}\big)}_{(46)}\;=\;\underbrace{-\ln\gamma}_{>0}\tag{139}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T3 | Step 1〜3：ポアソンの平均・分散 |
| (46) | Step 4：1回の跳び |
| 確認 | (138) が (50)(51) と一致 |

### A.7 社会計画者の問題の導出 {#a7}

数値例は、[A.12 の表B](#examples) にある。

**Step 1　一階条件と推測解**〔使う仮定：A1〕

$$
\underbrace{F'(x)/c_t}_{\text{(53) の左辺}}\;=\;\underbrace{\lambda\,Z_t(1-\gamma)/\gamma}_{(106)\ \Phi=Z_tc_t\ \text{を使った右辺}}\tag{140}
$$

**Step 2　値の方程式**

$$
\underbrace{Z_t\Big[r+\lambda(N-x)\big(1-\gamma^{-1}\big)\Big]}_{(52)\text{ の }Z_t\text{ をまとめる}}\;=\;\underbrace{F(x)/c_t}_{\text{産出}}\ \Longrightarrow\ (54)\tag{141}
$$

**Step 3　(55)**

$$
\underbrace{\gamma\Big[r+\lambda(N-x)\big(1-\gamma^{-1}\big)\Big]}_{\text{(140) と (141) を割る}}\;=\;\underbrace{\lambda(1-\gamma)\,F/F'}_{\text{右辺}}\ \Longrightarrow\ (55)\tag{142}
$$

> 整理して $$\gamma r+\lambda N(\gamma-1)=\lambda(1-\gamma)(F/F'-x)$$ を得る。これが (55)。

**Step 4　(57)**

$$
\underbrace{\gamma\big(r+\lambda N\big)}_{(56)\text{ の分母を払う}}\;=\;\underbrace{\lambda\Big(\tfrac pw-1\Big)\hat x+\gamma\lambda\hat x}_{\tilde\pi/(wc)=(p/w-1)\hat x}\;=\;\underbrace{\lambda(1-\gamma)\Big(\tfrac pw-1\Big)\hat x+\lambda\gamma\tfrac pw\hat x}_{(57)}\tag{143}
$$

**Step 5　Cobb–Douglas の最適な製造業雇用**

$$
\underbrace{x^*}_{\text{最適}}\;=\;\frac{\alpha\big[\gamma r/\lambda-N(1-\gamma)\big]}{(1-\gamma)(1-\alpha)}\;,\qquad\underbrace{F/F'-x}_{\text{(55) に入れる}}=\underbrace{\tfrac{1-\alpha}{\alpha}\,x}_{F=x^\alpha}\tag{144}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T6 | Step 1〜3：計画者の解と (55) |
| (56) | Step 4：民間の条件を (57) に |
| 確認 | (144) の $$x^*$$ を (55) に戻して $$\gamma$$ が一致 |

### A.8 learning by doing の導出 {#a8}

数値例は、[A.12 の表B](#examples) にある。

**Step 1　利潤の成長と特許の価値**〔使う仮定：A3, A5〕

$$
\underbrace{\pi_t(\tau)}_{\text{利潤の流れ}}\;=\;\underbrace{\pi_t(0)\,e^{g\hat x\tau}}_{c_t(\tau)\text{ が }g\hat x\text{ で低下}},\qquad\underbrace{V_t}_{\text{特許の価値}}\;=\;\underbrace{\frac{\pi_t(0)}{r+\lambda\hat n-g\hat x}}_{E\int e^{-(r-g\hat x)s}\mathrm ds\ \text{(101)}}\tag{145}
$$

**Step 2　(61)**

$$
\underbrace{r+\lambda\hat n-g\hat x}_{(145)\text{ の分母}}\;=\;\underbrace{r+\lambda N-(\lambda+g)\hat x}_{\hat n=N-\hat x}\tag{146}
$$

**Step 3　(62) の導出**

$$
\underbrace{c_tw_t}_{\text{一階条件 }w_t(\tau)=\lambda V_{t+1}(\tau)}\;=\;\frac{\underbrace{(\lambda/\gamma)\,\tilde\pi}_{c_{t+1}(\tau)=\gamma c_t(\tau)}}{r+\lambda N-(\lambda+g)\hat x}\ \Longrightarrow\ \gamma\;=\;\frac{\lambda\,\tilde\pi/c_tw_t}{r+\lambda N-(\lambda+g)\hat x}\tag{147}
$$

> 分子に $$\lambda$$ が付く。Cobb–Douglas では $$\tilde\pi/(c_tw_t)=\tfrac{1-\alpha}{\alpha}\hat x$$ なので、$$\hat x=\gamma\,(r+\lambda N)\big/\big[\lambda\tfrac{1-\alpha}{\alpha}+\gamma(\lambda+g)\big]$$。

**Step 4　平均成長率**

$$
\underbrace{\mathrm{AGR}}_{\text{平均成長率}}\;=\;\underbrace{g\hat x}_{\text{学習}}\;+\;\underbrace{\lambda\hat n(-\ln\gamma)}_{\text{イノベーション}}\;=\;\underbrace{g(N-\hat n)-\lambda\hat n\ln\gamma}_{(63)}\tag{148}
$$

**Step 5　計画者の値の推測解**〔使う仮定：A1〕

$$
\underbrace{Z(c)}_{\text{計画者の値}}\;=\;\underbrace{A/c}_{(106)\ A=\Phi},\qquad\underbrace{-Z'(c)\,g\,x\,c}_{\text{学習の項}}\;=\;\underbrace{A\,g\,x/c}_{Z'=-A/c^2}\tag{149}
$$

**Step 6　一階条件**

$$
\underbrace{F'(x)}_{\text{製造業の限界産出}}\;=\;\underbrace{A\big[\lambda(1/\gamma-1)-g\big]}_{(65)\text{ を }x\text{ で微分して }c\text{ を掛ける}}\ \Longrightarrow\ \underbrace{A=\frac{\gamma F'(x^*)}{\lambda(1-\gamma)-g\gamma}}_{(66)}\tag{150}
$$

**Step 7　(67)**

$$
\underbrace{A\Big[r-\lambda(N-x)\big(\gamma^{-1}-1\big)-g\,x\Big]}_{(65)\text{ に }Z=A/c\text{ を入れて整理}}\;=\;\underbrace{F(x)}_{\text{産出}}\ \Longrightarrow\ (67)\tag{151}
$$

> 整理すると $$\gamma r-\lambda(1-\gamma)N=\big(\lambda(1-\gamma)-g\gamma\big)(F/F'-x)$$。左辺は $$\gamma\,[r+\lambda N(1-\gamma^{-1})]$$。

**Step 8　Cobb–Douglas の最適な製造業雇用と差**

$$
\underbrace{x^*(g)}_{\text{最適}}\;=\;\frac{\alpha\,\gamma\,\big[r+\lambda N(1-\gamma^{-1})\big]}{(1-\alpha)\big[\lambda(1-\gamma)-g\gamma\big]},\qquad\underbrace{\mathrm{AGR}^*-\mathrm{AGR}}_{(68)}\;=\;(g+\lambda\ln\gamma)(x^*-\hat x)\tag{152}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T1b, T6 | Step 1〜2, 5〜7：価値と計画者の値 |
| 一階条件 | Step 3, 6：(62)(66) |
| 確認 | $$g=0$$ で (147)(152) が (56)(144) に戻る |

### A.9 消費平滑の導出 {#a9}

数値例は、[A.12 の表B](#examples) にある。

**Step 1　特許の価値（効用単位）**〔使う仮定：A10 を外す〕

$$
\underbrace{w_t}_{\text{賃金}}\;=\;\underbrace{\lambda\gamma^{\sigma}V_{t+1}}_{(70)\ \text{を (23) に掛ける}}\;=\;\underbrace{\lambda\gamma^{\sigma}\pi_{t+1}/(r+\lambda n_{t+1})}_{(24)}\tag{153}
$$

**Step 2　(73)**

$$
\underbrace{\gamma^{1-\sigma}}_{\text{左辺}}\;=\;\frac{\lambda\,\tilde\pi/(c_tw_t)}{r+\lambda(N-\hat x)}\;,\qquad\underbrace{\hat x}_{\text{Cobb–Douglas}}\;=\;\frac{\gamma^{1-\sigma}(r/\lambda+N)}{\tfrac{1-\alpha}{\alpha}+\gamma^{1-\sigma}}\tag{154}
$$

> (153) に $$c_{t+1}=\gamma c_t$$ を使うと $$c_tw_t=\lambda\gamma^{\sigma-1}\tilde\pi/(r+\lambda n)$$。Cobb–Douglas では (128) の $$\gamma$$ を $$\gamma^{1-\sigma}$$ に置き換えた形。

**Step 3　計画者の値**〔使う仮定：A1〕

$$
\underbrace{Z_t}_{\text{計画者の値}}\;=\;\underbrace{B\,c_t^{\sigma-1}}_{u=[F/c]^{1-\sigma}/(1-\sigma)\ \propto\ c^{\sigma-1}},\qquad\underbrace{B}_{\text{係数}}\;=\;\frac{F(x^*)^{-\sigma}F'(x^*)}{\lambda\big(\gamma^{\sigma-1}-1\big)}\tag{155}
$$

**Step 4　値の方程式**

$$
\underbrace{B\Big[r-\lambda(N-x)\big(\gamma^{\sigma-1}-1\big)\Big]}_{(74)\text{ に }Z_{t+1}=\gamma^{\sigma-1}Z_t\text{ を入れる}}\;=\;\underbrace{\frac{F(x)^{1-\sigma}}{1-\sigma}}_{\text{効用}}\tag{156}
$$

**Step 5　再導出された (76)**

$$
\underbrace{\gamma^{1-\sigma}}_{\text{左辺}}\;=\;\frac{\underbrace{\lambda\big(1-\gamma^{1-\sigma}\big)\Big[\dfrac{F(x^*)}{(1-\sigma)F'(x^*)}-x^*\Big]}_{\text{(155)(156) から}}}{\underbrace{r+\lambda N\big(1-\gamma^{\sigma-1}\big)}_{\text{分母}}}\tag{157}
$$

> $$\sigma=0$$ で (76) と一致する。$$\sigma\ne0$$ では $$F/F'$$ に $$1/(1-\sigma)$$ が付き、原論文の (76) の印字とは異なる（本記事による補足）。

**Step 6　Cobb–Douglas の最適な製造業雇用（2通り）**

$$
\underbrace{x^*_{\text{印字}}}_{(76)}\;=\;\frac{\alpha\,\gamma^{1-\sigma}\big[r+\lambda N(1-\gamma^{\sigma-1})\big]}{(1-\alpha)\,\lambda\big(1-\gamma^{1-\sigma}\big)},\qquad\underbrace{x^*_{\text{導出}}}_{(157)}\;=\;\frac{\gamma^{1-\sigma}\big[r+\lambda N(1-\gamma^{\sigma-1})\big]}{\lambda\big(1-\gamma^{1-\sigma}\big)\Big[\tfrac{1}{\alpha(1-\sigma)}-1\Big]}\tag{158}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| (70), (24) | Step 1〜2：民間の条件 |
| T6 | Step 3〜5：計画者の解 |
| 確認 | $$\sigma=0$$ で (154)(158) が (128)(144) に一致 |

### A.10 イノベーションの大きさの内生化の導出 {#a10}

数値例は、[A.12 の表B](#examples) にある。**関数形（本記事による補足）**：原論文は $$v$$ の形を指定しない。数値例では $$K(z,\gamma)=a_Kz+b_K/z+d_K/\gamma+e_K/(1-\gamma)$$ とし（狭義凸で、(82)(83) の解は内点にある）、$$v=zK/\gamma$$ とする。

**Step 1　企業の問題と一階条件**〔使う仮定：A7, A11〕

$$
\underbrace{-w_tv_1+\lambda A\gamma^{-1}w_t}_{z\text{ の一階条件}}\;=\;0,\qquad\underbrace{-w_tv_2-\lambda zA\gamma^{-2}w_t}_{\gamma\text{ の一階条件}}\;=\;0\tag{159}
$$

**Step 2　ゼロ利潤との組合せ**

$$
\underbrace{v}_{\text{自由参入：}\lambda zA\gamma^{-1}=v}\;=\;\lambda zA/\gamma\ \Longrightarrow\ \underbrace{v_1=v/z,\ \ v_2=-v/\gamma}_{(82)(83)}\tag{160}
$$

**Step 3　平均費用の最小化**

$$
\underbrace{\partial K/\partial z}_{\gamma(zv_1-v)/z^2}\;=\;0,\qquad\underbrace{\partial K/\partial\gamma}_{(v+\gamma v_2)/z}\;=\;0\ \Longleftrightarrow\ (82)(83)\tag{161}
$$

**Step 4　(91)**

$$
\underbrace{\hat\gamma\,\hat k}_{K(\hat z,\hat\gamma)=\lambda A}\;=\;\underbrace{\lambda\,\frac{\tilde\pi/(cw)}{r+(\lambda/\hat k)\hat n}}_{A\text{ の定義 (79)}}\ \Longrightarrow\ \underbrace{\hat\gamma\,\Big(\hat kr/\lambda+\hat n\Big)=\tilde\pi/(cw)}_{(91)}\tag{162}
$$

**Step 5　計画者の一階条件**〔使う仮定：A1〕

$$
\underbrace{F'v}_{\text{(i)}}\;=\;\lambda z\Phi\frac{1-\gamma}{\gamma},\qquad\underbrace{F'v_1}_{\text{(ii)}}\;=\;\lambda\Phi\frac{1-\gamma}{\gamma},\qquad\underbrace{F'v_2}_{\text{(iii)}}\;=\;-\frac{\lambda z\Phi}{\gamma^2}\tag{163}
$$

> $$Z(c)=\Phi/c$$（(106)）を (85) の一階条件に入れた。(i)/(ii) が (87)、(iii)/(ii) が (88)。

**Step 6　(89) の $$a$$**

$$
\underbrace{a}_{\text{(89)}}\;=\;\underbrace{\frac{\gamma^*v(z^*,\gamma^*)}{z^*(1-\gamma^*)}}_{\partial_\gamma[K+a\gamma]=0\ \text{を (88) と合わせて解く}}\;>\;0\tag{164}
$$

**Step 7　命題5の証明**〔使う仮定：A11〕

$$
\underbrace{K(\hat z,\hat\gamma)+a\hat\gamma}_{\text{(84) の最小値 +a}\hat\gamma}\;>\;\underbrace{K(z^*,\gamma^*)+a\gamma^*}_{(89)\text{ の最小値}},\qquad\underbrace{K(\hat z,\hat\gamma)}_{(84)\text{ の最小値}}\;<\;K(z^*,\gamma^*)\ \Longrightarrow\ a\hat\gamma>a\gamma^*\tag{165}
$$

**Step 8　(92)**

$$
\underbrace{\gamma^*\Big[k^*r/\lambda+\big(1-\gamma^{*-1}\big)N\Big]}_{(86)\ \text{と (i) から}}\;=\;\underbrace{(1-\gamma^*)\big[F/F'-x^*\big]}_{\text{右辺}}\ \Longrightarrow\ (92)\tag{166}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T6 | Step 5〜8：計画者の解 |
| 平均費用の最小化 | Step 1〜4：(82)〜(84) |
| 確認 | 数値例で (92) の $$\gamma^*$$ が (89) の最小点と一致（表B） |

### A.11 ランダムな到着パラメータの導出 {#a11}

数値例は、[A.12 の表B](#examples) にある。（$$m=2,\ a_{ij}=1/2$$ の例。）

**Step 1　状態の継続時間**〔使う仮定：A3〕

$$
\underbrace{E[\text{状態 }i\text{ の区間の長さ}]}_{\text{指数分布の平均}}\;=\;\underbrace{1/(\lambda_in_i)}_{(100)\ \rho=\lambda_in_i}\tag{167}
$$

**Step 2　時間の割合**

$$
\underbrace{q_i}_{\text{状態 }i\text{ の時間の割合}}\;=\;\frac{\underbrace{\tfrac12\cdot\tfrac{1}{\lambda_in_i}}_{\text{到着ごとに状態は確率 }1/2\text{ で引かれる}}}{\underbrace{\sum_j\tfrac12\cdot\tfrac{1}{\lambda_jn_j}}_{\text{合計}}}\ \Longrightarrow\ q_1=\frac{\lambda_2n_2}{\lambda_1n_1+\lambda_2n_2}\tag{168}
$$

**Step 3　頻度**

$$
\underbrace{f}_{\sum_i\lambda_in_iq_i}\;=\;\underbrace{\frac{2}{1/(\lambda_1n_1)+1/(\lambda_2n_2)}}_{\text{(168) を代入}}\;=\;\underbrace{\frac{2\lambda_1\lambda_2n_1n_2}{\lambda_1n_1+\lambda_2n_2}}_{(97)}\tag{169}
$$

**Step 4　Cobb–Douglas の関数形**〔使う仮定：A1〕

$$
\underbrace{\tilde x(u)}_{\alpha=1/2}\;=\;\underbrace{\big(4u\big)^{-2}}_{(u/\alpha^2)^{1/(\alpha-1)}},\qquad\underbrace{\tilde\pi(u)}_{\alpha=1/2}\;=\;\underbrace{\frac{1}{16\,u}}_{\alpha(1-\alpha)\tilde x^{\alpha}}\tag{170}
$$

**Step 5　(98)**

$$
\underbrace{u_i}_{\lambda_i\sum_ja_{ij}V_j/\gamma}\;=\;\underbrace{\lambda_i\,(V_1+V_2)}_{a_{ij}=1/2,\ \gamma=1/2}\ \Longrightarrow\ \underbrace{\tilde\pi(u_i),\ \tilde x(u_i)}_{\text{(170) に入れる}}\ \Longrightarrow\ (98)\tag{171}
$$

**Step 6　$$\lambda_2=1$$ の対称解と極限**

$$
\underbrace{V_1=V_2=V}_{\lambda_2=1}\ \Longrightarrow\ \underbrace{2V=\frac{3}{64\,V}}_{(98)\text{ を整理}}\ \Longrightarrow\ V=\sqrt{3/128},\qquad\underbrace{V_1\xrightarrow{\lambda_2\to\infty}\frac14}_{V_2\to0}\tag{172}
$$

**確認**

| 入力・使う道具 | 内容 |
|---|---|
| T1 | Step 1〜3：時間の割合と頻度 |
| (93) | Step 4〜6：Cobb–Douglas の連立方程式 |
| 確認 | $$\lambda_2=1$$ で $$f=1/3$$、$$\lambda_2$$ 大で $$f\to0$$（表B） |


### A.12 共通基準設例と全数式の具体的計算 {#examples}

本文と付録のすべての式に、同じ基準設例値を代入して数値で確かめる。表Aは本文の式、表Bは付録の式（使う道具 T1〜T7 を含む）、表Cは比較静学の数値確認である。

**基準設例値**

原論文の数値例（第7章：$$\alpha=\gamma=1/2,\ r=N=\lambda_1=1$$）を出発点にする。ただし $$\gamma=1/2$$ のままだと、$$\lambda N/(r+\lambda N)=1/2=\gamma$$ となり、社会計画者の分母 $$r+\lambda N(1-\gamma^{-1})$$ が 0 で厚生の式（(54)(55) など）が定義できない。そこで $$\gamma$$ だけを 0.6 に変え、残りは原論文の例と同じにした（本記事による補足）。第7章の式（(93)〜(98)）は原論文の設例値（$$\gamma=1/2$$）で計算する。

| 記号 | 値 | 意味・由来 |
|---|---|---|
| $$\alpha$$ | 0.5 | Cobb–Douglas の指数（原論文の例） |
| $$\gamma$$ | 0.6 | 1回のイノベーションの係数（本記事で 0.5 から変更） |
| $$r,\ \lambda,\ N,\ c_0$$ | 1, 1, 1, 1 | 時間選好率、研究の生産性、労働量、初期費用（原論文の例。$$c_0$$ は本記事の補足） |
| $$g$$ | 0.1 | learning by doing の速さ（本記事の補足） |
| $$\sigma$$ | 0.2 | 限界効用の弾力性（本記事の補足） |
| $$a_K,\ b_K,\ d_K,\ e_K$$ | 0.1, 0.1, 0.144, 0.064 | 1.9 節の費用関数 $$K=a_Kz+b_K/z+d_K/\gamma+e_K/(1-\gamma)$$ の係数（本記事の補足。$$\hat\gamma=0.6,\ \hat z=1,\ \hat k=1$$ になるよう選んだ） |

**基準設例値が仮定を満たすことの確認**：Cobb–Douglas なので A8（$$2F^{\prime\prime}+xF^{\prime\prime\prime}<0$$）は成り立つ（(114)）。A9 は $$\tilde x(u)=(u/\alpha^2)^{-2}$$ で成り立つ。$$0<\gamma<1$$。正の成長条件 $$\alpha=0.5<\alpha^*=0.6250$$。社会計画者の内点条件 $$\gamma=0.6>\lambda N/(r+\lambda N)=0.5$$。学習では $$r+\lambda\hat n-g\hat x=1.2048>0$$ と $$\lambda(1-\gamma)-g\gamma=0.34>0$$。ドラスティックの条件 $$\gamma<\alpha^\alpha=0.7071$$ も成り立つ。

**表A　本文の式の具体的計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) | $$F(\hat x)/c_0=0.75^{0.5}/1$$ | $$y=0.8660$$ | 全部門で $$x(i)=\hat x=0.75,\ c=c_0=1$$ のとき産出は 0.8660 になる。 |
| (2) | $$x(i)=L(i)=0.75$$ | $$x(i)=0.75$$ | 労働 0.75 がそのまま中間財 0.75 になる。 |
| (3) | $$f(4)=0.25\,e^{-0.25\times4}$$ | $$f(4)=0.0920$$ | 平均区間長は $$1/(\lambda\hat n)=4$$ で、その長さの密度は 0.0920。 |
| (4) | $$c_t=1\times0.6^{t}$$ | $$c_1=0.6000,\ c_2=0.3600$$ | イノベーションのたびに費用係数が 0.6 倍になる。 |
| (5) | $$\int_0^1 0.75\,\mathrm di$$ | $$x_t=0.75$$ | 対称なので総量は部門当たりの量に等しい。 |
| (6) | $$0.75^{0.5}/1$$ | $$y_0=0.8660$$ | (1) と同じ値になる。 |
| (7) | $$0.5\times0.75^{-0.5}/1$$ | $$p_0=0.5774$$ | 需要曲線上の価格は 0.5774。 |
| (8) | $$[F'(x)-w_0]x\ \ (x=0.7,\,0.75,\,0.8)$$ | $$0.2163,\ 0.2165,\ 0.2163$$ | $$x=0.75$$ の利潤が両隣より大きく、最大化されている。 |
| (9) | $$F'+xF''=0.5774+0.75\times(-0.3849)$$ | $$c_0w_0=0.2887$$ | 右辺が $$\alpha^2\hat x^{\alpha-1}=0.2887$$ に一致する。 |
| (10) | $$\tilde x(0.2887)=(0.2887/0.25)^{-2}$$ | $$x_0=0.7500$$ | 需要関数は $$\hat x=0.75$$ を返す。 |
| (11) | $$\tilde p/c_0=F'(0.75)/1$$ | $$p_0=0.5774$$ | (7) の価格と一致する。 |
| (12) | $$\tilde\pi(0.2887)/c_0$$ | $$\pi_0=0.2165$$ | 区間0の営業利潤の流れ。 |
| (13) | $$(0.5774-0.2887)\times0.75=-0.75^2\times(-0.3849)$$ | $$\tilde\pi=0.2165$$ | 2つの形が同じ値になる。 |
| (14) | $$C(p^H,w)=\alpha^\alpha c^{-1}=0.7071\ \text{vs}\ \gamma c^{-1}=0.6$$ | $$0.7071>0.6$$ | $$F=H^{1-\alpha}x^\alpha$$ とした本記事の補足で、成り立つのでドラスティック。 |
| (15) | $$C(p^H,p_0)=p_0^{0.5}(p^H)^{0.5}/0.5$$ | $$p^H=0.4330,\ C=1.0000$$ | 土地価格 $$p^H=0.4330$$ のとき単位費用が $$c_0^{-1}=1$$ になる（本記事の補足）。 |
| (16) | $$0.75^{0.5}$$ | $$F=0.8660$$ | (1) の値と一致する。 |
| (17) | $$(0.2887/0.25)^{1/(0.5-1)}$$ | $$x_0=0.7500$$ | (10) と一致する。 |
| (18) | $$w_0/\alpha=0.2887/0.5$$ | $$p_0=0.5774$$ | (11) の価格と一致する。 |
| (19) | $$\tfrac{0.5}{0.5}\times0.2887\times0.75$$ | $$\pi_0=0.2165$$ | (12) の利潤と一致する。 |
| (20) | $$\gamma=0.6\ \text{vs}\ \alpha^\alpha=0.7071$$ | $$0.6<0.7071$$ | ドラスティックなイノベーション。 |
| (21) | $$\lambda zV_1-w_0z+0\ \ (z=0.1)$$ | $$rW_0=0$$ | 自由参入の下で $$z$$ にかかわらず右辺が 0 になる。 |
| (22) | $$1\times0.1\times0.2887-0.2887\times0.1$$ | $$0$$ | 成功の期待利得と労働費用が等しい。 |
| (23) | $$w_0=0.2887\ \text{vs}\ \lambda V_1=0.2887$$ | $$w_0=\lambda V_1$$ | 等号が成り立ち、研究雇用が正でも矛盾しない。 |
| (24) | $$V_0=0.2165/(1+1\times0.25)$$ | $$V_0=0.1732$$ | 特許の価値は利潤を 1.25（割引＋創造的破壊）で割った値。 |
| (25) | $$w_0=0.2887\ \text{vs}\ \lambda V_1=0.2887$$ | $$w_0=\lambda V_1$$ | 賃金が研究の機会費用に等しい。 |
| (26) | $$0.75+0.25$$ | $$1=N$$ | 労働の配分が資源制約を満たす。 |
| (27) | $$\frac{0.2165/0.6000}{1+1-0.75}=\frac{0.3608}{1.25}$$ | $$0.2887=w_0$$ | 右辺が賃金 $$w_0$$ に等しい。 |
| (28) | $$\text{左辺 0.2887},\ \text{右辺 }\frac{0.2165/0.6}{1+1-0.75}$$ | $$0.2887=0.2887$$ | 等号が成り立つ。 |
| (29) | $$\min(G(0.75),1)=\min(0.75,1)$$ | $$x_t=0.7500$$ | 次期も $$0.75$$ なら今期も $$0.75$$ になる。 |
| (30) | $$\tilde x\big[0.2887\big]=(0.2887/0.25)^{-2}$$ | $$G(0.75)=0.7500$$ | 不動点になっている。 |
| (31) | $$\mathcal F(0.75)=\min(0.75,1)$$ | $$\hat x=0.7500$$ | SE は $$0.75$$。2回合成の不動点は 0.36, 0.75, 1 の3つだけ（数値探索）。 |
| (32) | $$x^0=\mathcal F(1)=0.3600,\ x^1=\mathcal F(0.3600)=\min(2.6896,1)$$ | $$(x^0,x^1)=(0.3600,\,1)$$ | $$N\in\{x^0,x^1\}$$ なので実の2サイクルでなく NGT。実の2サイクルは見つからない。 |
| (33) | $$G(1)=0.3600\ \text{vs}\ x^c=0.6531$$ | $$0.3600<0.6531$$ | NGT が存在する条件を満たす。 |
| (34) | $$\Big[\frac{1\times0.75^{0.5}/0.6}{1+1-0.75}\Big]^{-2}$$ | $$G(0.75)=0.7500$$ | CD の形でも不動点。 |
| (35) | $$\frac{1\times0.75}{1+1-0.75}$$ | $$\gamma=0.6$$ | 基準値の $$\gamma$$ に戻る。 |
| (36) | $$0.6<\tfrac11\times1\times1;\ \alpha^*=\tfrac{1}{1+0.6}$$ | $$0.6<1,\ \alpha^*=0.6250$$ | $$\alpha=0.5<0.625$$ で正の成長。 |
| (37) | $$(2-1)\Big[\tfrac{0.6(1-2)}{1-0.5-0}-1\Big]$$ | $$\mathcal F'(\hat x)=-2.2000$$ | $$G$$ の数値微分 -2.2000 に一致。$$\lvert\mathcal F'\rvert>1$$。 |
| (38) | $$\tfrac{1}{1-0.5}$$ | $$\eta=2$$ | $$-F'/(xF'')=0.5774/(0.75\times-0.3849)$$ の絶対値も 2。 |
| (39) | $$\tilde x\Big[\frac{(1/0.6)\times0.2165}{1+1\times0.25}\Big]=\tilde x[0.2887]$$ | $$\hat x=0.7500$$ | (30) の不動点と同じ。 |
| (40) | $$\tfrac{0.5}{0.5}\times\frac{0.75}{1+0.25}$$ | $$\gamma=0.6$$ | (35) と一致する。 |
| (41) | $$\frac{0.5\times1-0.5\times0.6\times1}{0.5+0.3}$$ | $$\hat n=0.2500$$ | $$N-\hat x=0.25$$ に一致する。 |
| (42) | $$G(0.75)-0.75$$ | $$\mathscr H=0$$ | 均衡では残差が 0。 |
| (43) | $$f(x)=x:\ (0.75)^{0.5}$$ | $$F=0.8660$$ | $$f(x)=x$$ のとき CD。 |
| (44) | $$\frac{0.2165}{0.2887}\ \text{vs}\ \frac{0.75}{2-1}$$ | $$0.7500=0.7500$$ | 符号は正。 |
| (45) | $$0.75^{0.5}/c_t$$ | $$y_0=0.8660,\ y_1=1.4434$$ | 区間1は $$c_1=0.6$$ なので産出が増える。 |
| (46) | $$y_0/0.6$$ | $$y_1=1.4434$$ | (45) の $$y_1$$ と一致する。 |
| (47) | $$(-\ln0.6)\times1$$ | $$\epsilon=0.5108$$ | 1回のイノベーションで対数産出が 0.5108 上がる。平均は 0.25 回分で 0.1277。 |
| (48) | $$-1\times0.25\times\ln0.6$$ | $$\text{drift}=0.1277$$ | 1単位時間の平均増分。 |
| (49) | $$0.25\times(\ln0.6)^2$$ | $$\operatorname{var}e=0.0652$$ | ポアソンの分散に段の高さの2乗を掛けた値。 |
| (50) | $$-1\times0.25\times\ln0.6$$ | $$\mathrm{AGR}=0.1277$$ | 年率換算で約 12.8%。 |
| (51) | $$1\times0.25\times(\ln0.6)^2$$ | $$\mathrm{VGR}=0.0652$$ | 標準偏差は約 0.2554。 |
| (52) | $$\tfrac{F(0.5)}{1}+1(1-0.5)(Z_1-Z_0)=0.7071+0.5(1.7678-1.0607)$$ | $$rZ_0=1.0607$$ | 左辺の $$rZ_0=1\times1.0607$$ に一致する。 |
| (53) | $$F'(0.5)/1=0.7071,\ \lambda(Z_1-Z_0)=1\times1.0607(1/0.6-1)$$ | $$0.7071=0.7071$$ | 一階条件が成り立つ。 |
| (54) | $$\frac{F(0.5)/c_1}{1+0.5(1-1/0.6)}=\frac{0.7071/0.6}{0.6667}$$ | $$Z_1=1.7678=Z_0/0.6$$ | $$Z_1$$ が $$Z_0/\gamma$$ に等しい。 |
| (55) | $$\frac{1\times0.4\times[1-0.5]}{1+1(1-1/0.6)}=\frac{0.4\times0.5}{0.3333}$$ | $$\gamma=0.6$$ | $$x^*=0.5$$ が最適の条件を満たす。 |
| (56) | $$\frac{1\times0.2165/0.2887}{1+1\times0.25}=\frac{0.75}{1.25}$$ | $$\gamma=0.6$$ | 民間の条件も $$\hat x=0.75$$ で成り立つ。 |
| (57) | $$\frac{1\times0.4\times(2-1)\times0.75+1\times0.6\times2\times0.75}{1+1}$$ | $$\gamma=0.6$$ | $$p/w=2$$ で (56) と一致する。 |
| (58) | $$\frac{0.5[0.6\times1-1\times0.4]}{0.4\times0.5}$$ | $$x^*=0.5000$$ | 最適な製造業雇用は 0.5 で $$\hat x=0.75$$ より小さい。研究量は最適 0.5、市場 0.25 で、市場は過少で成長も遅い（AGR 0.1277 に対し最適 0.2554）。 |
| (59) | $$-0.1\times0.7229$$ | $$\dot c/c=-0.0723$$ | 製造業雇用 0.7229 のとき費用は年率 7.2% で下がる。 |
| (60) | $$\frac{0.2126}{1+1\times0.2771-0.1\times0.7229}$$ | $$V=0.1764$$ | $$g=0.1$$ のとき $$\hat x=0.7229$$（基準 0.75 より小さい）。 |
| (61) | $$\frac{0.2126}{1+1-1.1\times0.7229}=\frac{0.2126}{1.2048}$$ | $$V=0.1764$$ | (60) と同じ値。 |
| (62) | $$\frac{1\times0.7229}{1+1-1.1\times0.7229}$$ | $$\gamma=0.6$$ | $$\lambda$$ を付けた形で $$\gamma$$ に戻る。 |
| (63) | $$0.1\times0.7229+1\times0.2771\times0.5108$$ | $$\mathrm{AGR}=0.2138$$ | $$g=0$$ の 0.1277 より高い。 |
| (64) | $$1\times0.2771\times(\ln0.6)^2$$ | $$\mathrm{VGR}=0.0723$$ | $$g=0$$ の 0.0652 より大きい。 |
| (65) | $$\tfrac{F(x^*)}{1}+\lambda(N-x^*)\,A(1/\gamma-1)+A\,g\,x^*\ \ (x^*=0.5882)$$ | $$0.7670+0.3158+0.0677=1.1504$$ | 右辺の合計が $$rZ=A$$ に一致する。 |
| (66) | $$\frac{0.6\times0.6519}{1\times0.4-0.1\times0.6}$$ | $$A=1.1504$$ | $$Z(c_0)=A/c_0$$。 |
| (67) | $$\frac{(0.4-0.06)\times[0.5882/0.5-0.5882]}{1+1(1-1/0.6)}$$ | $$\gamma=0.6$$ | $$x^*=0.5882$$ が条件を満たす。 |
| (68) | $$(0.1+\ln0.6)(0.5882-0.7229)$$ | $$0.2692-0.2138=0.0553$$ | 最適の AGR は 0.2692、市場は 0.2138。 |
| (69) | $$c^{0.8}/0.8\ \ (c=1,\,2)$$ | $$1.2500,\ 2.1764$$ | $$\sigma=0.2$$ の効用。 |
| (70) | $$(y_1/y_0)^{-0.2}=(1/0.6)^{-0.2}$$ | $$0.6^{0.2}=0.9029$$ | $$\gamma^\sigma$$ に一致する。 |
| (71) | $$1\times0.9029\times V_1,\ V_1=0.3099$$ | $$0.2798=w_0$$ | $$\sigma=0.2$$ のときの賃金に一致する。 |
| (72) | $$\frac{0.9029\times0.3723}{1+1\times0.2015}$$ | $$0.2798=w_0$$ | (71) と一致する。 |
| (73) | $$\frac{0.7985}{1+1\times0.2015}$$ | $$0.6645=\gamma^{0.8}$$ | $$\hat x=0.7985$$、研究 $$\hat n=0.2015$$ は $$\sigma=0$$ の 0.25 より少ない。 |
| (74) | $$\text{残差}=rB-\big[F^{1-\sigma}/(1-\sigma)+\lambda(N-x)Bq\big]$$ | $$x^*_{\text{導出}}:\ 0;\ x^*_{\text{印字}}:\ -0.2481$$ | $$x^*=0.6540$$（導出）では残差0、$$x^*=0.9810$$（印字）では 0 にならない。 |
| (75) | $$Z_0=B=1.2779,\ Z_1=Z_0/0.6^{0.8}$$ | $$Z_1=1.2779\times1.5049$$ | $$Z_t$$ は $$\gamma^{\sigma-1}$$ 倍で増える（導出の $$x^*$$ で評価）。 |
| (76) | $$\text{右辺}=\frac{1\times(1-0.6645)[x^*/0.5-x^*]}{1+(1-0.6^{-0.8})}\ \ (x^*=0.9810,\ 0.6540)$$ | $$0.6645,\ 0.4430\ \text{vs}\ 0.6645$$ | 印字式は $$x^*=0.9810$$ で左辺 0.6645 に一致するが、再導出の $$x^*=0.6540$$ では一致しない（差あり）。 |
| (77) | $$K(1,0.6)=0.1+0.1+\tfrac{0.144}{0.6}+\tfrac{0.064}{0.4}$$ | $$K=0.6000,\ k=v/z=1.0000$$ | 本記事の補足の関数形で $$k=1$$ となり、基準設例の $$\lambda=1$$ と整合する。 |
| (78) | $$\frac{0.25}{v(1,0.6)}\times1\times1$$ | $$\Lambda=0.2500$$ | $$k=1$$ なので総到着率は $$\lambda\hat n=0.25$$。 |
| (79) | $$A=\frac{0.2165/0.2887}{1+0.25}=0.6000;\ A\,w_1=0.6000\times0.4811$$ | $$V_1=0.2887$$ | $$\tilde\pi/(cw)/(r+\lambda n/k)\times w_1$$ が $$V_1$$ に一致する。 |
| (80) | $$0.2887/0.6=0.4811;\ w_0/0.6$$ | $$w_1=0.4811$$ | $$cw$$ が一定なので賃金は $$1/\gamma$$ 倍。 |
| (81) | $$-w_0v(1,0.6)+1\times1\times A\times\tfrac{1}{0.6}w_0$$ | $$-0.2887+0.2887=0$$ | 自由参入でゼロ利潤。 |
| (82) | $$v_1=K/\gamma\ (K_z=0)\ \text{vs}\ v/z$$ | $$1.0000=1.0000$$ | $$v_1=v/z=1$$ が成り立つ。 |
| (83) | $$v_2=\frac{z(\gamma K_\gamma-K)}{\gamma^2}\ \text{vs}\ -v/\gamma$$ | $$-1.6667=-1.6667$$ | $$K_\gamma=0.0000$$ で一階条件が成り立つ。 |
| (84) | $$K(1,0.6)\ \text{vs}\ K(1.1,0.6)$$ | $$0.6000<0.6009$$ | $$(1,0.6)$$ が最小点。 |
| (85) | $$F(x^*)+\lambda m^*z^*\Phi(1/\gamma^*-1),\ \Phi=1.8029$$ | $$1.8029=\Phi$$ | 右辺の合計が $$r\Phi$$（$$r=1$$）に一致する。 |
| (86) | $$Z_0=\Phi=1.8029;\ Z_1=\Phi/\gamma^*$$ | $$Z_1=5.2883$$ | 分母 0.1679 は正で有限。 |
| (87) | $$v_1=K^*/\gamma^*\ \text{vs}\ v^*/z^*$$ | $$2.1105=2.1105$$ | $$z^*=1$$ で (82) と同じ条件。 |
| (88) | $$\frac{z(\gamma K_\gamma-K)}{\gamma^2}\ \text{vs}\ -\frac{v}{\gamma(1-\gamma)}$$ | $$-9.3928=-9.3928$$ | $$\gamma^*=0.3409$$ で成り立つ。 |
| (89) | $$a=\frac{0.3409\times2.1105}{1\times(1-0.3409)}$$ | $$a=1.0917,\ K_\gamma+a=-1.0917+1.0917$$ | $$K_\gamma+a=0$$ で $$\gamma^*$$ が最小点。 |
| (90) | $$\hat\gamma=0.6\ \text{vs}\ \gamma^*=0.3409$$ | $$0.6>0.3409$$ | 市場のイノベーションは最適より小さい（$$\gamma$$ が大きい）。 |
| (91) | $$\frac{0.2165/0.2887}{1\times1/1+1-0.75}$$ | $$\hat\gamma=0.6$$ | $$\hat k=1$$ なので (56) と同じ。 |
| (92) | $$\frac{(1-0.3409)\times0.0917}{2.1105\times1+(1-1/0.3409)\times1}$$ | $$0.3409=\gamma^*$$ | $$x^*=0.0917$$（内点）で成り立つ。 |
| (93) | $$\tilde\pi(u)-\lambda n V\ \ (u=\lambda_i(V_1+V_2)=0.3062)$$ | $$0.1531=rV$$ | $$\lambda_2=1$$ の対称解 $$V=\sqrt{3/128}$$ で成り立つ。 |
| (94) | $$n_1=1-\tfrac{1}{16\times0.3062^2};\ \mathrm{AGR}=\tfrac13\ln2$$ | $$n_1=0.3333,\ \mathrm{AGR}=0.2310$$ | $$\gamma=1/2$$ のときの AGR。 |
| (95) | $$1\times0.3333\times0.5+1\times0.3333\times0.5$$ | $$f=0.3333$$ | $$\lambda_2=1$$ で頻度は 1/3。 |
| (96) | $$\frac{1\times0.3333}{1\times0.3333+1\times0.3333}$$ | $$q_1=0.5000$$ | 対称なので半分ずつ。 |
| (97) | $$\frac{2\times1\times1\times0.3333\times0.3333}{0.3333+0.3333}$$ | $$f=0.3333$$ | (95) と一致する。 |
| (98) | $$\lambda_2=1:\ V=0.1531;\ \lambda_2=10^5:\ V_1=0.2500,\ V_2=0.000000000025$$ | $$n_1=0.0000000000,\ n_2=1.000000,\ f=0.000000000100$$ | 極限で $$n_1=0,\ n_2=1,\ f=0$$ は原論文と一致するが、$$V_2$$ は 3/4 でなく 0 に近づく。 |
| (99)① | $$\frac{1\times0.2165/0.2887}{1+1\times0.25}$$ | $$\gamma=0.6$$ | 研究配分の条件が成り立つ。 |
| (99)② | $$-1\times0.25\times\ln0.6$$ | $$\mathrm{AGR}=0.1277$$ | 平均成長率。 |
| (99)③ | $$1\times0.25\times(\ln0.6)^2$$ | $$\mathrm{VGR}=0.0652$$ | 成長率の変動。 |

> 表Aから、基準設例の均衡（$$\hat x=0.75,\ \hat n=0.25$$）はすべての均衡条件を満たし、平均成長率は 0.1277、変動は 0.0652 になる。表の備考に示した差（(13)、(76)、(98)）は原論文の記述と本記事の再計算の違いで、結論に影響しない。

**表B　付録の式の具体的計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (100) | $$\rho=2,\ r=0.5:\ 2/(0.5+2)$$ | $$0.8000$$ | （基準値とは別）到着率2・割引率0.5の例。 |
| (101) | $$\rho=2,\ r=0.5:\ \tfrac{1}{0.5}(1-0.8)\ \text{vs}\ \tfrac{1}{2.5}$$ | $$0.4000=0.4000$$ | （基準値とは別）(100) から導いた形と一致。 |
| (102) | $$\rho'=1,\ \rho''=2:\ 1+2;\ 2/(1+2)$$ | $$\text{Exp}(3),\ 0.6667$$ | （基準値とは別）最初の到着の率と、$$T''$$ が先の確率。 |
| (103) | $$\rho=\lambda\hat n=1\times0.25$$ | $$E=\operatorname{var}=0.2500$$ | 基準値で、1単位時間の到着回数の平均と分散。 |
| (104) | $$F'(1-1/\eta)=0.5774\times0.5;\ \frac{x}{\eta-1}=\frac{0.75}{1}$$ | $$0.2887;\ 0.7500=0.2165/0.2887$$ | 左は (9) の右辺、右は (44) の根拠。 |
| (105) | $$\frac{d\tilde\pi}{dm}(0.2887)\ \text{（数値微分）}\ \text{vs}\ -\tilde x(m)$$ | $$-0.7500\ \text{vs}\ -0.7500$$ | 一致する。 |
| (106) | $$\Phi=1,\ \gamma=0.6,\ c=1:\ 1/0.6-1\ \text{vs}\ 1\times0.4/(0.6\times1)$$ | $$0.6667=0.6667$$ | （基準値の $$\gamma$$ で）一致する。 |
| (107) | $$(\mathcal F'(\hat x))^2=(-2.2)^2\ \text{vs}\ G\circ G\ \text{の数値微分}$$ | $$4.8400\ \text{vs}\ 4.8400$$ | 一致する。 |
| (108) | $$[F'+xF'']/c-w=(0.5774+-0.2887)/1-0.2887$$ | $$0$$ | $$\hat x=0.75$$ で利潤の微分が 0。 |
| (109) | $$2F''+xF'''=2(-0.3849)+0.75\times0.7698$$ | $$-0.1925<0$$ | 限界収入は右下がり。 |
| (110) | $$(0.5774-0.2887)\times0.75\ \text{vs}\ -0.75^2F''$$ | $$0.2165=0.2165$$ | 2つの形が一致する。 |
| (111) | $$0.25\times0.75^{-0.5}$$ | $$c_tw_t=0.2887$$ | (9) の解と一致する。 |
| (112) | $$\alpha x^{\alpha-1}/c\ \text{vs}\ w/\alpha$$ | $$0.5774=0.5774$$ | 一致する。 |
| (113) | $$(0.5774-0.2887)\times0.75\ \text{vs}\ 1\times0.2887\times0.75$$ | $$0.2165=0.2165$$ | 一致する。 |
| (114) | $$0.25(0.5-1)\times0.75^{-1.5}$$ | $$-0.1925$$ | (109) の値と一致する。 |
| (115) | $$0.5\times0.5\times0.75^{0.5}$$ | $$0.2165$$ | (110) と一致する。 |
| (116) | $$\bar n=0.2,\ z=0.05:\ 1\times(0.2+0.05)$$ | $$\text{Exp}(0.25),\ E[T]=4$$ | 研究企業1社の視点。 |
| (117) | $$0.05/(0.2+0.05)$$ | $$0.2000$$ | 自社が先に成功する確率。 |
| (118) | $$T=4:\ e^{-4}[0+0.2\times0.2887]-(1-e^{-4})\times0.2887\times0.05$$ | $$-0.0131$$ | 労働費用が優り、$$T=4$$ での条件付き価値は負。 |
| (119) | $$\frac{1\times0.25\times0+0.05\times0.2887-0.2887\times0.05}{1+0.25}$$ | $$W_0=0$$ | 自由参入と整合。 |
| (120) | $$rW+\lambda(\bar n+z)W=0\ \text{vs}\ 0+0.05\times0.2887-0.2887\times0.05$$ | $$0=0$$ | 両辺が一致。 |
| (121) | $$\lambda zV_1-w_0z=1\times0.05\times0.2887-0.2887\times0.05$$ | $$0$$ | $$w_0=\lambda V_1$$ で等号。 |
| (122) | $$0.2165\times\frac{1}{1+0.25}$$ | $$V_0=0.1732$$ | (24) の値と一致する。 |
| (123) | $$\frac{0.2165/0.6000}{1+1-0.75}$$ | $$0.2887=w_0$$ | (27) と一致する。 |
| (124) | $$c_0w_0=1\times0.2887;\ \tilde x^{-1}(0.75)$$ | $$0.2887=0.2887$$ | 一致する。 |
| (125) | $$\Big[\frac{(0.25/0.25)\times0.75^{0.5}/0.6}{1.25}\Big]^{-2}$$ | $$0.7500$$ | CD の形と一般形が一致する。 |
| (126) | $$\frac{1\times0.75}{1+1-0.75}$$ | $$0.6000$$ | $$\gamma$$ に戻る。 |
| (127) | $$0.75<1;\ 0.5<\frac{1}{1+0.6}$$ | $$\text{成立}$$ | $$\alpha^*=0.625$$。 |
| (128) | $$\frac{0.6\times2}{1+0.6};\ 1-0.75$$ | $$\hat x=0.7500,\ \hat n=0.2500$$ | (35) に戻して $$\gamma=0.6$$。 |
| (129) | $$\frac{-5.1962}{0.6\times1.25}\Big[\frac{-0.75}{-5.1962}+\frac{0.2165}{1.25}\Big]$$ | $$-6.9282\times0.3175=-2.2000$$ | $$\tilde x'(m)=-5.1962$$、$$\tilde\pi'(m)=-0.7500$$。 |
| (130) | $$\tfrac{\tilde\pi}{D}=0.2165/1.25\ \text{vs}\ \gamma m;\ \frac{-0.75+0.6\times0.2887\times(-5.1962)}{0.75}$$ | $$0.1732=0.1732;\ -2.2000$$ | SE の条件が成り立つ。 |
| (131) | $$\frac{0.2887}{0.2165}\big[-0.75+0.6\times0.2887\times(-5.1962)\big]$$ | $$1.3333\times(-1.65)=-2.2000$$ | 一致する。 |
| (132) | $$\eta^x_m=\frac{0.2887\times5.1962}{0.75};\ (2-1)(-0.6\times2-1)$$ | $$\eta^x_m=2,\ -2.2000$$ | 一致する。 |
| (133) | $$\frac{2-1}{1-0.5-0}$$ | $$\eta^x_m=2.0000$$ | (132) の値と一致する。 |
| (134) | $$(2-1)\Big[\frac{0.6(1-2)}{0.5}-1\Big]$$ | $$-2.2000$$ | (37) と一致する。 |
| (135) | $$-\frac{0.5(1-0.5+0.6)}{(1-0.5)^2}$$ | $$-2.2000$$ | $$G$$ の数値微分 -2.2000 と一致する。 |
| (136) | $$\lambda\hat n=0.25;\ 0.25\times0.5108;\ 0.25\times0.5108^2$$ | $$E=0.1277,\ \operatorname{var}=0.0652$$ | ポアソン回数の平均・分散から。 |
| (137) | $$e=\epsilon+0.25\ln0.6:\ 0.5108-0.1277,\ \ 0-0.1277$$ | $$e=0.3831\ \text{or}\ -0.1277$$ | 1回起きた場合と起きなかった場合の撹乱。 |
| (138) | $$-0.25\ln0.6;\ 0.25(\ln0.6)^2$$ | $$0.1277;\ 0.0652$$ | (50)(51) と一致する。 |
| (139) | $$\ln(1/0.6)$$ | $$0.5108$$ | 1回の跳びの高さ。 |
| (140) | $$F'(0.5)=0.7071\ \text{vs}\ 1\times1.0607\times0.4/0.6$$ | $$0.7071=0.7071$$ | 一階条件が成り立つ。 |
| (141) | $$1.0607\times[1+0.5(1-1/0.6)]$$ | $$0.7071=F(0.5)$$ | $$Z_0$$ の分母と一致する。 |
| (142) | $$0.6\times0.6667\ \text{vs}\ 0.4\times F/F'$$ | $$0.4000=0.4000$$ | $$F/F'=1$$。 |
| (143) | $$0.6\times2;\ 0.75+0.45;\ 0.3+0.9$$ | $$1.2=1.2=1.2$$ | 3つの形が一致する。 |
| (144) | $$x^*=0.5;\ \frac{0.4\times(1-0.5)\cdot1}{0.3333}$$ | $$0.6000=\gamma$$ | (55) に戻して $$\gamma$$。 |
| (145) | $$\pi_0e^{0.1\times0.7229\times1};\ \frac{0.2126}{1.2048}$$ | $$\pi(1)=0.2285,\ V=0.1764$$ | 利潤は学習で年率 7.2% 成長する。 |
| (146) | $$1+1\times0.2771-0.1\times0.7229\ \text{vs}\ 2-1.1\times0.7229$$ | $$1.2048=1.2048$$ | 一致する。 |
| (147) | $$\frac{0.7229}{1.2048};\ \frac{0.6\times2}{1+0.66}$$ | $$0.6000;\ \hat x=0.7229$$ | (62) と閉じた形が一致する。 |
| (148) | $$0.1\times0.7229+0.2771\times0.5108\ \text{vs}\ 0.1\times(1-0.2771)-0.2771\ln0.6$$ | $$0.2138=0.2138$$ | 一致する。 |
| (149) | $$A\,g\,x/c=1.1504\times0.1\times0.5882$$ | $$0.0677$$ | $$Z'=-A/c^2$$ から同じ値。 |
| (150) | $$A[\lambda(1/\gamma-1)-g]=1.1504\times0.5667\ \text{vs}\ F'(x^*)$$ | $$0.6519=0.6519$$ | 一致する。 |
| (151) | $$A[1-0.4118\times0.6667-0.0588]\ \text{vs}\ F(x^*)$$ | $$0.7670=0.7670$$ | 一致する。 |
| (152) | $$\frac{0.5\times0.6\times0.3333}{0.5\times0.34};\ (0.1+\ln0.6)(x^*-\hat x)$$ | $$x^*=0.5882;\ 0.0553$$ | $$g=0$$ では 0.5（(144) と同じ）。 |
| (153) | $$\lambda\gamma^\sigma V_1=0.9029\times0.3099\ \text{vs}\ \frac{0.9029\times0.3723}{1+0.2015}$$ | $$0.2798=0.2798$$ | 一致する。 |
| (154) | $$\frac{0.6645\times2}{1+0.6645};\ \frac{0.7985}{1+0.2015}$$ | $$\hat x=0.7985;\ 0.6645$$ | $$\gamma^{0.8}$$ に戻る。 |
| (155) | $$B=\frac{F^{-0.2}F'}{1\times0.5048}\ (x^*=0.6540)$$ | $$B=1.2779$$ | 導出側の係数。 |
| (156) | $$rB-\big[F^{0.8}/0.8+\lambda(N-x)Bq\big]$$ | $$0.0000$$ | 導出の $$x^*$$ では残差 0。 |
| (157) | $$\text{右辺}\ (x^*=0.6540)$$ | $$0.6645=0.6645$$ | 導出式は左辺に一致する。 |
| (158) | $$x^*_{\text{印字}};\ x^*_{\text{導出}}$$ | $$0.9810;\ 0.6540$$ | 差は 0.3270。$$\sigma=0$$ では同じ。 |
| (159) | $$-w_0v_1+\lambda A\gamma^{-1}w_0;\ -w_0v_2-\lambda zA\gamma^{-2}w_0$$ | $$-0.0000;\ 0.0000$$ | 2つの一階条件が成り立つ。 |
| (160) | $$v=\lambda zA/\gamma=1\times1\times0.6000/0.6$$ | $$v=1,\ v_1=1,\ v_2=-1.6667$$ | (82)(83) と一致する。 |
| (161) | $$a_K-b_K/z^2;\ -d_K/\gamma^2+e_K/(1-\gamma)^2$$ | $$0;\ 0.0000$$ | 最小点の条件。 |
| (162) | $$0.6\times(1\times1+0.25)\ \text{vs}\ 0.2165/0.2887$$ | $$0.7500=0.7500$$ | $$K=\lambda A=0.6000$$ も成り立つ。 |
| (163) | $$F'v,\ \Phi\frac{1-\gamma}{\gamma};\ F'v_2,\ -\Phi/\gamma^2\ \ (x^*=0.0917)$$ | $$3.4855=3.4855;\ -15.51=-15.51$$ | 3つの条件が成り立つ。 |
| (164) | $$\frac{0.3409\times2.1105}{1\times(1-0.3409)}$$ | $$a=1.0917$$ | $$K_\gamma+a\approx0$$。 |
| (165) | $$K(\hat z,\hat\gamma)+a\hat\gamma;\ K(z^*,\gamma^*)+a\gamma^*$$ | $$1.2550>1.0917$$ | $$K(\hat z,\hat\gamma)=0.6000<0.7195$$、$$a\hat\gamma=0.6550>a\gamma^*=0.3722$$。 |
| (166) | $$\gamma^*[k^*r/\lambda+(1-1/\gamma^*)N]\ \text{vs}\ (1-\gamma^*)[F/F'-x^*]$$ | $$0.3409\times0.1772=0.0604$$ | 両辺が一致する（0.0604）。 |
| (167) | $$1/(\lambda_1n_1)=1/(1\times0.3333)$$ | $$3.0000$$ | 状態1の区間の平均長。 |
| (168) | $$\frac{(1/2)(3)}{(1/2)(3)+(1/2)(3)}$$ | $$q_1=0.5000$$ | 対称なので半分ずつ。 |
| (169) | $$\frac{2}{1/(1\times0.3333)+1/(1\times0.3333)}$$ | $$f=0.3333$$ | (97) の値と一致する。 |
| (170) | $$\tilde x(0.3062)=\frac{1}{16u^2};\ \tilde\pi(u)=\frac{1}{16u}$$ | $$0.6667;\ 0.2041$$ | $$u=\lambda(V_1+V_2)=0.3062$$。 |
| (171) | $$u_i=1\times(V_1+V_2)=2\times0.1531$$ | $$0.3062$$ | (170) に入れて (98) になる。 |
| (172) | $$V=\sqrt{3/128};\ \lambda_2=10^5:\ V_1$$ | $$0.1531;\ 0.2500$$ | $$\lambda_2$$ が大きいと $$V_1\to1/4$$、$$V_2\to0$$。 |

> 表Bから、付録の各ステップの代入値が本文の式の値と一致し、導出が数値でも成立していることを確認できた。

**表C　比較静学の数値確認（基準設例からの小さな変化）**

| 変化 | 研究量 $$\hat n$$（基準 0.2500） | AGR（基準 0.1277） | 向き（命題） |
|---|---|---|---|
| 利子率 $$r$$：1 → 1.1 | 0.2125 | 0.1086 | 研究・AGR ともに減少（命題3(a)と整合） |
| 到着パラメータ $$\lambda$$：1 → 1.1 | 0.2841 | 0.1596 | 研究・AGR ともに増加（命題3(b)と整合） |
| イノベーションの係数 $$\gamma$$：0.6 → 0.55（拡大） | 0.2903 | 0.1736 | 研究・AGR ともに増加（命題3(c)と整合） |
| 労働量 $$N$$：1 → 1.1 | 0.3125 | 0.1596 | 研究・AGR ともに増加（命題3(d)と整合） |
| 独占力 $$\alpha$$：0.5 → 0.45（上昇） | 0.3415 | 0.1744 | 研究・AGR ともに増加（命題4と整合） |
| 学習 $$g$$：0 → 0.1（(62)） | 0.2771 | 0.2138 | 研究は増加、AGR も増加（1.7節） |
| $$\sigma$$：0 → 0.2（(73)） | 0.2015 | 0.1029 | 研究・AGR ともに減少（1.8節） |

> 表Cの向きはすべて、命題3・4と1.7・1.8節の主張と一致する。

**原論文の印字と本記事の再計算の違い**

- (2.8) の最終辺：$$\pi_t$$ と $$\tilde\pi$$ を分けて書いた（(13)）。値は一致。
- (4.18)：印字では分子の $$\lambda$$ が見えない。(61) と一階条件から導くと $$\lambda$$ が付き、$$\gamma$$ に戻る（(62)、表A）。
- (4.21)：印字では $$Z$$ の引数の指数が判読しにくい。(4.22) の解と整合する $$Z(\gamma c_t(\tau))$$ の形で書いた（表Aの (65) で成立を確認）。
- (5.5)：印字の式には $$F/F'$$ の係数 $$1/(1-\sigma)$$ がない。再導出では付く（$$\sigma=0$$ で一致）。基準設例では $$x^*$$ が印字の式で 0.9810、再導出で 0.6540 と異なる（(76)、(158)）。
- 第7章の極限：原論文は $$\lambda_2=\infty$$ で $$V_2=3/4$$ とするが、(98) の数値解は $$V_2\to0$$。$$n_1=0,\ n_2=1,\ f=0$$ は一致する（(98)）。
- 補題3の証明の式：本記事は $$x/(\eta-1)$$ の形（(44)、$$\hat x/(\eta-1)$$）で書いた。

### A.13 サージェント12の教訓による総合レビュー {#sargent-review}

Sargent の「12の教訓」を、このモデルに当てはめて確認する。

| # | 教訓 | 判定 | 根拠 |
|---|---|---|---|
| L1 | 実行可能性（資源制約を満たすか） | 整合 | 労働の配分が (26) で制約され、計画者の問題も $$x\le N$$ を課す（(52)）。 |
| L2 | トレードオフ（何かを得るには何かを諦める） | 整合 | 研究に労働を回すと製造業の産出が減り、成長と現在の産出の間にトレードオフが生じる（1.5節、1.7節）。 |
| L3 | 私的情報 | 該当なし | 研究の成否や努力に非対称情報はなく、特許の買い手も同じ期待を持つ（A5）。 |
| L4 | 誘因への反応 | 整合 | 研究量は独占レントなどの誘因に反応する（命題3・4）。 |
| L5 | 平等と効率の両立 | 該当なし | 個人が同一で分配の問題がない（1.0 節）。 |
| L6 | 均衡（各主体の最適化と市場の整合） | 整合 | 研究企業・独占者が価格を所与として最適化し、市場が清算する（(21)(9)(29)）。 |
| L7 | 約束の信憑性・契約 | 緊張 | ロイヤルティ等の契約を排除する（A5）。負のロイヤルティで創造的破壊を抑える契約は望まれるが除外される（1.3 節）。 |
| L8 | 政府・制度の誘因 | 緊張 | 特許と反トラスト法の執行を外生的で完全と仮定する（A5）。独占レントの大きさ（$$\alpha$$）がこれに依存する。 |
| L9 | 世代間の問題 | 該当なし | 無限期間の同一個人で、世代間の負担移転がない（1.0 節）。 |
| L10 | 政府支出の最終的な負担 | 該当なし | 政府の予算制約が登場しない。 |
| L11 | ただ乗り | 整合 | 知識のスピルオーバー（異時点間）と lbd の外部性が、市場が過少に投資する理由として組み込まれている（(55)、1.7節）。 |
| L12 | 価格の情報集約 | 該当なし | 資産価格に情報を集約する仕組みはなく、完全予見で均衡が定まる（1.4 節）。 |

整合 5、緊張 2、該当なし 5。緊張の2点（L7, L8）は結論を左右するので、4.2 に暗黙の仮定として記した。

---

### A.14 著者について {#authors}

**Philippe Aghion**

- 1956年パリ生まれ。1987年に Harvard 大学で PhD。Collège de France と INSEAD（パリ）、London School of Economics の教授（ノーベル賞委員会の記載）。論文発表時の所属は M.I.T.（原論文の表紙）。
- 2025年のノーベル経済学賞を Peter Howitt とともに「創造的破壊による持続的成長の理論」で受賞（賞の1/4）。

**Peter Howitt**

- 1946年カナダ生まれ。1973年に Northwestern 大学で PhD。Brown 大学の教授（ノーベル賞委員会の記載）。論文発表時の所属は University of Western Ontario（原論文の表紙）。
- 2025年のノーベル経済学賞を Philippe Aghion とともに受賞（賞の1/4）。

出典：[The Royal Swedish Academy of Sciences, Press release (2025-10-13)](https://www.nobelprize.org/prizes/economic-sciences/2025/press-release/)。ノーベル賞委員会は、Aghion と Howitt の1992年の論文が創造的破壊の数理モデルを構築したと説明している。

{% endraw %}
