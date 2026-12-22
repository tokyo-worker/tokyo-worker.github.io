---
layout: post
title: "Ang, Bekaert & Wei (2008) \"The Term Structure of Real Rates and Expected Inflation\"、Journal of Finance: 数理モデル"
date: 2026-12-02 00:00:00 +0900
categories: [金融経済学, 期間構造]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Andrew Ang, Geert Bekaert, Min Wei"
  year: 2008
  title: "The Term Structure of Real Rates and Expected Inflation"
  source: "Journal of Finance (Vol. 63, No. 2, pp. 797?849) / NBER Working Paper No. 12930"
  tag: "期間構造・債券"
---

{% raw %}
# Ang, Bekaert & Wei (2008) "The Term Structure of Real Rates and Expected Inflation"、Journal of Finance: 数理モデル
### レジーム切り替えと時変リスク価格を持つ実質・名目イールドカーブのノーアービトラージ・モデル

---

## 目次

- [0. 論文の紹介](#sec0)
- [1. 数理モデル](#sec1)
  - 1.0 前提 ／ 1.1 名目利回りの分解 ／ 1.2 状態変数の動学 ／ 1.3 レジーム過程 ／ 1.4 実質短期金利と共分散 ／ 1.5 価格づけカーネル ／ 1.6 債券価格の閉形式解 ／ 1.7 期待インフレとインフレ補償 ／ 1.8 実質期間スプレッド ／ 1.9 インフレリスクプレミアム ／ 1.10 観測方程式と尤度 ／ 1.11 定常モーメント ／ 1.12 主要帰結：名目利回り＝実質利回り＋期待インフレ＋インフレリスクプレミアム
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. 対象外の現象](#sec4)（4.1 主張しないこと／4.2 暗黙の仮定／4.4 今後の課題）
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - A.0 構造図 ／ A.1 使う道具 ／ A.2 共分散の導出 ／ A.3 実質債券価格 ／ A.4 名目債券価格 ／ A.5 期待インフレとインフレ補償 ／ A.6 実質期間スプレッド ／ A.7 インフレリスクプレミアム ／ A.8 観測方程式 ／ A.9 定常モーメント
  - [A.10 共通基準設例と全数式の具体的計算](#examples)
  - [A.11 サージェント12の教訓による総合レビュー](#sargent-review)
  - A.12 著者について

---

## 0. 論文の紹介 {#sec0}

**書誌**：Ang, Andrew, Geert Bekaert, and Min Wei, "The Term Structure of Real Rates and Expected Inflation," *Journal of Finance*, Vol. 63, No. 2 (April 2008), pp. 797–849.（この記事が参照した本文は、NBER Working Paper No. 12930（2007年2月）である。掲載版との細部の差は確認していない。）

**論文リンク**：
- 無料で全文を読める版：[NBER Working Paper 12930（PDF）](https://www.nber.org/papers/w12930.pdf)（NBER が公開するワーキングペーパー版。掲載版そのものではない）
- 公式版：[DOI 10.1111/j.1540-6261.2008.01332.x](https://doi.org/10.1111/j.1540-6261.2008.01332.x)（出版社版。閲覧に契約や所属機関経由のアクセスが必要な場合がある）

**論文の内容**：名目利回りの変動は、実質金利・期待インフレ・インフレリスクプレミアムのどれかの変動に由来するが、米国では実質金利が長期間にわたって観測されない。そこで著者たちは、実質金利とインフレが別々のレジームで切り替わり、リスク価格が時変であっても債券価格が閉形式で得られるノーアービトラージ型の期間構造モデルを作り、名目利回りとインフレのデータから各成分を識別した。無条件の実質イールドカーブは約1.3%でほぼ平坦であり、満期とともに増えるインフレリスクプレミアムが右上がりの名目イールドカーブを説明し、名目利回りの変動の約80%はインフレ関連の成分で説明される、という結論を得た。

**本記事の位置づけ**：この記事は、この論文の背景にある数理モデルについての記事です。対象は、論文本文と付録A〜Gに現れる期間構造モデルの式（状態方程式、価格づけカーネル、債券価格の再帰式、インフレリスクプレミアム、観測方程式と尤度、定常モーメント）であり、推定値と実証結果は、モデルの帰結の確認に必要な範囲でのみ使う。

**読解の手がかり（5C）**：

- **Category**：理論モデル（ノーアービトラージ期間構造モデル）を推定し、実質金利とインフレ補償の成分を測定する、理論と実証の混合型の論文である。
- **Context**：Dai & Singleton のアフィン期間構造モデルと、Hamilton のレジーム切り替えモデルの上に立ち、5章の文献と対応する。
- **Correctness（鍵となる仮定）**：A3（レジーム過程が定数の遷移確率）、A5（γ_t がレジーム不変）、A7（1期のインフレ価格リスク λπ=0）の3つが結論を支え、A7 を外すと実質金利の水準とインフレリスクプレミアムの水準が互いに動く。
- **Contributions**：レジーム切り替えと時変リスク価格を同時に入れても閉形式の債券価格が得られる点と、実質側とインフレ側のレジームを分けて識別した点が新しい。
- **Clarity**：レジームが s_{t+1} に依存する記法、Φ がレジームに依存しない制約、λπ=0 の識別制約の3点でつまずきやすい。

**式番号の対応**（本記事の式番号 → 原論文）：

| 本記事 | 原論文 | 本記事 | 原論文 |
|---|---|---|---|
| (1) | (1) | (32) | (13) |
| (3) | (2) | (33) | 本文（レジームなしの式） |
| (4)(5)(6) | (3) | (34) | (14) |
| (8) | (8) | (35) | (15) |
| (9) | 本文の行列 | (36) | (16) |
| (10)(11) | (A-1)(A-3) | (37) | (17) |
| (12) | (4) | (38) | (18) |
| (13)(14)(15) | 2.2節の共分散式 | (39) | (19) |
| (16) | (5) | (40) | (20) |
| (17)(18) | (6) と本文 | (41)(42) | (D-1)(D-3) |
| (19) | (7) | (43)〜(46) | (D-4) |
| (20)(21) | (9)(10)(B-1) | (47) | (D-5) |
| (22)〜(25) | (B-2)(B-3) | (48) | (D-7) |
| (26)(27) | (11)(12)(C-1) | (49)(50) | (D-8) |
| (28)〜(31) | (C-2)(C-3) | (51)〜(59) | (G-2)〜(G-13) |

（(2) の期待インフレの定義は原論文 (1) の直下の式、(7) の p_{ij} は 2.2節の本文、(60) は本記事による主要式のまとめである。）

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間**

離散時間（四半期）で、投資家が割引債を取引する。債券の満期 n は四半期数で、利回り・インフレはすべて四半期あたりの値（年率にするには4倍）である。

**A1 三因子の状態**

状態は X_t=(q_t, f_t, π_t)' である。q は価格リスクの時変性を担う潜在因子で、レジームを持たない。f はレジームを持つ潜在因子（期間構造の傾き）、π は観測されるインフレ（レジームを持つ）である。

**A2 VAR(1) と、レジーム不変のフィードバック**

状態は VAR(1) に従い、ドリフトとボラティリティだけがレジーム s_{t+1} に依存する。フィードバック行列 Φ は、閉形式解を保つためにレジームに依存させない（依存させると閉形式が失われる）。

**A3 レジームの遷移確率は定数**

レジームはマルコフ連鎖で、ショック ε と独立、遷移確率は定数である。リスク中立測度でも定数である必要があり、レジームのリスク価格は識別されない。外すと閉形式が失われる。

**A4 実質短期金利はアフィン**

r̂_t は状態の線形関数である。δ_π≠0 は貨幣の中立性の否定を意味する。

**A5 リスク価格は γ_t（q 由来）と λ(s)（レジーム由来）**

リスク価格は (γ_t, λ_f(s_{t+1}), λ_π(s_{t+1})) で、γ_t は q の線形関数でレジーム不変である。γ_t をレジーム依存にすると閉形式が失われる。

**A6 名目カーネルは実質カーネルを物価で割ったもの**

M_{t+1}=M̂_{t+1}P_t/P_{t+1} である。

**A7 識別制約**

δ_1=(1,1,δ_π)'、μ_q=0、f の平均を 0 とすること、γ_0=0、Φ_{fq}=0、1期のインフレ価格リスク λ_π=0、δ_0 を名目短期金利の標本平均に合わせることを置く。λ_π は理論上は識別されるが実際には実質金利の水準とインフレリスクプレミアムの水準が逆向きに動くため、0 に置く。外すと、λ_π>0 では実質金利が低く、プレミアムが高くなる。

**A8 ショックは標準正規**

ε_{t+1}~N(0, I_3) で、iid、レジームと独立である。

**A9 観測データ**

1952年第2四半期〜2004年第4四半期の四半期データを使い、名目1期・20期利回りは誤差なし、4期・12期利回りは誤差つきで観測する。

**A10 ケース C のレジーム相関**

f のレジームと π のレジームは相関し、次期の π のレジームは次期の f のレジームと現在の π のレジームに依存する。ケースC を採用する根拠は、独立（ケースA）を p 値 0.033 で棄却したことである。

**正則条件**

Φ の固有値の絶対値は 1 未満（定常）、Σ(s) は対角で正、遷移行列 Π の各行の和は 1、安定確率 π_i が存在する。

### 1.1 名目利回りの分解

**名目利回り＝実質利回り＋インフレ補償**

$$
\underbrace{y^n_t}_{\text{名目利回り}}\qquad=\qquad\underbrace{\hat y^n_t}_{\text{実質利回り}}\qquad+\qquad\underbrace{E_t(\pi_{t+n,n})}_{\text{期待インフレ}}\qquad+\qquad\underbrace{\phi_{t,n}}_{\text{リスクプレミアム}}\tag{1}
$$

> （式の意図・補足）名目利回りを、物価連動債の利回り（実質）、期待インフレ、インフレリスクプレミアムの3成分に分ける。原論文の (1) で、Jensen の不等式の項は無視している。実質利回りは TIPS の利回りに相当し、データが乏しいためモデルから逆算する。

**期待インフレの定義**

$$
\underbrace{E_t(\pi_{t+n,n})}_{\text{n期平均期待インフレ}}\qquad=\qquad\underbrace{\frac{1}{n}}_{\text{平均}}\qquad\underbrace{E_t(\pi_{t+1}+\cdots+\pi_{t+n})}_{\text{n期の期待の和}}\tag{2}
$$

> （式の意図・補足）t から t+n までの 1 期インフレの期待値の単純平均として期待インフレを定義する。式 (1) の第2項である。π_{t+1} は t から t+1 の 1 期間のインフレである。

| 記号・項目 | 意味 |
|---|---|
| $$y^n_t$$ | n 期ゼロクーポン名目債の利回り |
| $$\hat y^n_t$$ | n 期の実質利回り（インフレ連動ゼロクーポン債） |
| $$\phi_{t,n}$$ | インフレリスクプレミアム |
| $$\pi_{t+1}$$ | t から t+1 の 1 期間インフレ |

### 1.2 状態変数の動学

**状態方程式**

$$
\underbrace{X_{t+1}}_{\text{次期の状態}}\qquad=\qquad\underbrace{\mu(s_{t+1})}_{\text{レジーム別ドリフト}}\qquad+\qquad\underbrace{\Phi X_t}_{\text{持ち越し}}\qquad+\qquad\underbrace{\Sigma(s_{t+1})\varepsilon_{t+1}}_{\text{ショック}}\tag{3}
$$

> （式の意図・補足）三因子の動学を、レジームで切り替わるドリフトとボラティリティを持つ VAR(1) として置く。原論文の (2) である。レジームは s_{t+1}（次期）で決まるので、条件付き分散に、レジーム間のドリフトの差による「ジャンプ」の分が入る。

**ドリフトベクトル**

$$
\underbrace{\mu(s_t)}_{\text{ドリフト}}\qquad=\qquad\underbrace{\begin{pmatrix}\mu_q\\\mu_f(s_t)\\\mu_\pi(s_t)\end{pmatrix}}_{\text{f と π だけ切り替わる}}\tag{4}
$$

> （式の意図・補足）q のドリフトは切り替わらず、識別制約 A7 で μ_q=0 とする。原論文の (3) の第1式である。π のドリフトがレジームで変わることで、期待インフレの急な切り替えを表せる。

**フィードバック行列**

$$
\underbrace{\Phi}_{\text{フィードバック}}\qquad=\qquad\underbrace{\begin{pmatrix}\Phi_{qq}&0&0\\\Phi_{fq}&\Phi_{ff}&0\\\Phi_{\pi q}&\Phi_{\pi f}&\Phi_{\pi\pi}\end{pmatrix}}_{\text{下三角、レジーム不変}}\tag{5}
$$

> （式の意図・補足）下三角にして、q・f を潜在因子、π を最後に置く。この順序により、期待インフレは過去のインフレだけでなく q と f にも依存し、インフレの縮約形に移動平均項が入る。原論文の (3) の第2式で、推定では Φ_{fq}=0 とする。

**ボラティリティ行列**

$$
\underbrace{\Sigma(s_t)}_{\text{ボラティリティ}}\qquad=\qquad\underbrace{\mathrm{diag}\big(\sigma_q,\ \sigma_f(s_t),\ \sigma_\pi(s_t)\big)}_{\text{q は不変、f と π は切り替わる}}\tag{6}
$$

> （式の意図・補足）対角にして、因子間の相関は Φ に入れる（Dai & Singleton の識別条件）。原論文の (3) の第3式である。レジームごとの標準偏差の差は、f では有意だが π では有意でない。

| 記号・項目 | 意味 |
|---|---|
| $$X_t=(q_t,f_t,\pi_t)'$$ | 状態ベクトル |
| $$q_t$$ | 時変リスク価格の因子（レジーム不変） |
| $$f_t$$ | レジームを持つ潜在期間構造因子 |
| $$\varepsilon_{t+1}$$ | 標準正規ショック（3次元） |
| $$\mu_f(s),\mu_\pi(s)$$ | f, π のレジーム別ドリフト |
| $$\sigma_q,\sigma_f(s),\sigma_\pi(s)$$ | ショックの標準偏差 |

### 1.3 レジーム過程

**遷移確率の定義**

$$
\underbrace{p_{ij}}_{\text{遷移確率}}\qquad=\qquad\underbrace{\Pr(s_{t+1}=j\mid s_t=i)}_{\text{i から j へ}}\tag{7}
$$

> （式の意図・補足）K 個のレジームをマルコフ連鎖で表す。原論文 2.2節の本文である。Π={p_{ij}} の各行の和は 1 になる。

**f と π のレジームの組み合わせ（ケース C）**

$$
\underbrace{\Pr(s^f_{t+1}=j,\ s^\pi_{t+1}=k\mid s^f_t=m,\ s^\pi_t=n)}_{\text{同時遷移確率}}\qquad=\qquad\underbrace{\Pr(s^\pi_{t+1}=k\mid s^f_{t+1}=j,\ s^\pi_t=n)}_{\text{π の遷移は次期の f に依存}}\qquad\times\qquad\underbrace{\Pr(s^f_{t+1}=j\mid s^f_t=m)}_{\text{f の遷移}}\tag{8}
$$

> （式の意図・補足）f と π のレジームを相関させつつ、パラメータ数を減らす分解である。原論文の (8) で、π のレジームが次期の f のレジームに反応することで、実質金利を上げる政策が低インフレのレジームを呼ぶ状況を表す。p^f=Pr(s^f_{t+1}=1|s^f_t=1)、q^f=Pr(s^f_{t+1}=2|s^f_t=2) と置く。

**ケース C の遷移確率行列**

$$
\underbrace{\Pi}_{\text{遷移確率行列}}\qquad=\qquad\underbrace{\begin{pmatrix}p^fp^{AA}&p^f(1-p^{AA})&(1-p^f)(1-p^{BA})&(1-p^f)p^{BA}\\p^fp^{AB}&p^f(1-p^{AB})&(1-p^f)(1-p^{BB})&(1-p^f)p^{BB}\\(1-q^f)p^{AA}&(1-q^f)(1-p^{AA})&q^f(1-p^{BA})&q^fp^{BA}\\(1-q^f)p^{AB}&(1-q^f)(1-p^{AB})&q^f(1-p^{BB})&q^fp^{BB}\end{pmatrix}}_{\text{行：}s_t\text{、列：}s_{t+1}}\tag{9}
$$

> （式の意図・補足）4つのレジーム s=(s^f,s^π)∈{(1,1),(1,2),(2,1),(2,2)} を 1〜4 と番号づけた遷移行列である。原論文の本文の行列で、記号 p^{“j”,“m”} の j は次期に s^π=s^f=1 なら A、=2 なら B、m は現在の s^π=1 なら A、=2 なら B を表す。独立ケースの帰無仮説は p^{BA}=1−p^{AA} かつ p^{BB}=1−p^{AB} である。

**代替ケース A（独立）とケース B**

$$
\underbrace{\Pr(s^f_{t+1}=j,\ s^\pi_{t+1}=k\mid s^f_t=m,\ s^\pi_t=n)}_{\text{同時遷移確率}}\qquad=\qquad\underbrace{\Pr(s^f_{t+1}=j\mid s^f_t=m)}_{\text{f の遷移}}\qquad\times\qquad\underbrace{\Pr(s^\pi_{t+1}=k\mid s^\pi_t=n)}_{\text{π の遷移}}\tag{10}
$$

> （式の意図・補足）ケースA は f と π のレジームを独立にする最も単純な特殊ケースで、原論文の (A-1) である。ケースC の帰無仮説として使い、尤度比検定で p 値 0.033 で棄却された。

$$
\underbrace{\Pr(s^f_{t+1}=j,\ s^\pi_{t+1}=k\mid s^f_t=m,\ s^\pi_t=n)}_{\text{同時遷移確率}}\qquad=\qquad\underbrace{\Pr(s^f_{t+1}=j\mid s^\pi_{t+1}=k,\ s^f_t=m)}_{\text{f は次期の π に依存}}\qquad\times\qquad\underbrace{\Pr(s^\pi_{t+1}=k\mid s^\pi_t=n)}_{\text{π の遷移}}\tag{11}
$$

> （式の意図・補足）ケースB は、f のレジームが同時点の π のレジームに反応する形で、中央銀行が物価ショックに対して実質金利を動かす状況を表す。原論文の (A-3) である。当てはまりはケースC より悪い。

| 記号・項目 | 意味 |
|---|---|
| $$s_t\in\{1,2,3,4\}$$ | 集約レジーム |
| $$s^f_t,s^\pi_t\in\{1,2\}$$ | f, π のレジーム |
| $$p^f,q^f$$ | f の滞在確率 |
| $$p^{AA},p^{AB},p^{BA},p^{BB}$$ | ケースC の π のレジーム相関を担うパラメータ |


### 1.4 実質短期金利と共分散

**実質短期金利**

$$
\underbrace{\hat r_t}_{\text{実質短期金利}}\qquad=\qquad\underbrace{\delta_0}_{\text{定数}}\qquad+\qquad\underbrace{\delta_1'X_t}_{\text{状態の線形和}}\tag{12}
$$

> （式の意図・補足）実質短期金利を状態のアフィン関数とする。原論文の (4) である。δ_1=0 なら Fama の定数実質金利、δ_f=δ_π=0 なら Hamilton のレジームなしの平均回帰、δ_π≠0 なら貨幣の非中立性を表す。識別制約 A7 で δ_1=(1,1,δ_π)' とする。

**実質金利と非期待インフレの共分散（レジームなし）**

$$
\underbrace{\mathrm{cov}_t(\hat r_{t+1},\pi_{t+1})}_{\text{実質金利と当期インフレ}}\qquad=\qquad\underbrace{\delta_\pi\sigma_\pi^2}_{\text{δπ が決める}}\tag{13}
$$

> （式の意図・補足）δ_π の符号が、実質金利と予期せぬインフレの共分散の符号を決める。原論文 2.2節の式で、導出は A.2 Step 2。

**実質金利と期待インフレの共分散（レジームなし）**

$$
\underbrace{\mathrm{cov}_t(\hat r_{t+1},E_{t+1}\pi_{t+2})}_{\text{実質金利と期待インフレ}}\qquad=\qquad\underbrace{\delta_q\Phi_{\pi q}\sigma_q^2}_{q\text{ の寄与}}\qquad+\qquad\underbrace{\delta_f\Phi_{\pi f}\sigma_f^2}_{f\text{ の寄与}}\qquad+\qquad\underbrace{\delta_\pi\Phi_{\pi\pi}\sigma_\pi^2}_{\pi\text{ の寄与}}\tag{14}
$$

> （式の意図・補足）Mundell–Tobin 効果は負、活動的な Taylor ルールは正を予測するが、この式は符号がパラメータ依存であることを示す。δ_π<0 だけでは Mundell–Tobin 効果は得られない。原論文 2.2節の式で、導出は A.2 Step 3。

**同じ共分散（K=2 レジーム、s_t=i）**

$$
\begin{aligned}
\underbrace{\mathrm{cov}_t(\hat r_{t+1},E_{t+1}\pi_{t+2}\mid s_t=i)}_{\text{レジームあり}}&=\underbrace{\delta_q\Phi_{\pi q}\sigma_q^2}_{q\text{ の寄与}}\\
&\quad+\underbrace{\delta_f\Phi_{\pi f}\Big[\textstyle\sum_jp_{ij}\sigma_f^2(j)+p_{i1}p_{i2}(\mu_f(1)-\mu_f(2))^2\Big]}_{f\text{ の寄与（分散の平均＋ドリフト差）}}\\
&\quad+\underbrace{\delta_\pi\Phi_{\pi\pi}\Big[\textstyle\sum_jp_{ij}\sigma_\pi^2(j)+p_{i1}p_{i2}(\mu_\pi(1)-\mu_\pi(2))^2\Big]}_{\pi\text{ の寄与（同上）}}\\
&\quad+\underbrace{\delta_f\delta_\pi\Phi_{\pi f}\Phi_{\pi\pi}p_{i1}p_{i2}(\mu_\pi(1)-\mu_\pi(2))(\mu_f(1)-\mu_f(2))}_{\text{ドリフト差の交差項}}
\end{aligned}\tag{15}
$$

> （式の意図・補足）レジームが入ると、f と π の項が「レジーム別分散の平均」と「ドリフトの差が生む分散」に分かれ、f と π のドリフト差の交差項が加わる。原論文 2.2節の式をそのまま載せる。導出を試みると交差項の係数と E_{t+1}π_{t+2} のレジーム項が原論文の印字と合わない可能性がある（本記事による補足。A.2 Step 4）。

| 記号・項目 | 意味 |
|---|---|
| $$\delta_0,\delta_1=(\delta_q,\delta_f,\delta_\pi)'$$ | 実質短期金利の係数 |
| $$\mathrm{cov}_t(\cdot,\cdot)$$ | t 時点の条件付き共分散 |
| $$K$$ | レジーム数 |

### 1.5 価格づけカーネル

**実質カーネル（対数）**

$$
\underbrace{\hat m_{t+1}}_{\text{対数実質カーネル}}\qquad=\qquad\underbrace{-\hat r_t}_{\text{割引}}\qquad\underbrace{-\tfrac12\lambda_t(s_{t+1})'\lambda_t(s_{t+1})}_{\text{分散補正}}\qquad\underbrace{-\lambda_t(s_{t+1})'\varepsilon_{t+1}}_{\text{リスク価格×ショック}}\tag{16}
$$

> （式の意図・補足）条件付きで対数正規なカーネルで、λ_t がショックのリスク価格を表す。原論文の (5) である。−λ'λ/2 の項は、債券価格を計算するときに E[exp(−λ'ε)] が与える +λ'λ/2 と打ち消す（A.3 Step 3）。

**リスク価格ベクトル**

$$
\underbrace{\lambda_t(s_{t+1})}_{\text{リスク価格}}\qquad=\qquad\underbrace{\begin{pmatrix}\gamma_t\\\lambda_f(s_{t+1})\\\lambda_\pi(s_{t+1})\end{pmatrix}}_{\text{q・f・π に対応}}\tag{17}
$$

> （式の意図・補足）q のショックのリスク価格が時変の γ_t、f と π のショックのリスク価格がレジーム依存の λ_f, λ_π である。原論文 2.2節の式で、推定では λ_π=0 とし、λ_f は π のレジームだけに依存させる（Wald 検定で f のレジームによる差は棄却されない）。

**時変リスク価格**

$$
\underbrace{\gamma_t}_{\text{q のリスク価格}}\qquad=\qquad\underbrace{\gamma_0}_{\text{定数}}\qquad+\qquad\underbrace{\gamma_1q_t}_{\text{q に比例}}\qquad=\qquad\gamma_0+\gamma_1e_1'X_t\tag{18}
$$

> （式の意図・補足）債券の期待超過収益の時変性を生む。原論文の (6) で、γ_t はレジーム不変にしないと閉形式が失われる。γ_0=0 と置く（A7）。e_i は第 i 成分だけ 1 のベクトルである。

**名目カーネル**

$$
\underbrace{m_{t+1}}_{\text{対数名目カーネル}}\qquad=\qquad\underbrace{\hat m_{t+1}}_{\text{実質カーネル}}\qquad\underbrace{-e_3'X_{t+1}}_{\text{物価上昇}}\tag{19}
$$

> （式の意図・補足）名目カーネルは M_{t+1}=M̂_{t+1}P_t/P_{t+1} で、対数をとると −π_{t+1} が加わる。原論文の (7) である。インフレが高いほど名目債の価値が下がる。

| 記号・項目 | 意味 |
|---|---|
| $$\hat m_{t+1},m_{t+1}$$ | 実質・名目の対数カーネル |
| $$\lambda_t(s_{t+1})$$ | リスク価格ベクトル |
| $$\lambda_f(s),\lambda_\pi(s)$$ | f, π のレジーム別リスク価格 |
| $$\gamma_0,\gamma_1$$ | q のリスク価格の定数・係数 |
| $$e_i$$ | 第 i 成分が 1 の単位ベクトル |

### 1.6 債券価格の閉形式解

**実質債券価格**

$$
\underbrace{\hat P^n_t(i)}_{\text{実質 n 期債価格}}\qquad=\qquad\underbrace{\exp\big(\hat A_n(i)+\hat B_nX_t\big)}_{\text{状態のアフィン関数の指数}}\tag{20}
$$

> （式の意図・補足）レジームで切り替わるのは定数 Â_n(i) だけで、係数 B̂_n は切り替わらない。原論文の (9)(B-1) で、Φ と γ_1 がレジームに依存しないことが理由である。

**実質利回り**

$$
\underbrace{\hat y^n_t(i)}_{\text{実質利回り}}\qquad=\qquad\underbrace{-\frac1n}_{\text{平均化}}\qquad\underbrace{\big(\hat A_n(i)+\hat B_nX_t\big)}_{\text{対数価格}}\tag{21}
$$

> （式の意図・補足）対数価格を満期で割って利回りにする。原論文の (10) で、実質利回りが X_t のアフィン関数になる。

**実質の A の再帰**

$$
\underbrace{\hat A_{n+1}(i)}_{\text{n+1期の定数}}\qquad=\qquad\underbrace{-\big(\delta_0+\hat B_{nq}\sigma_q\gamma_0\big)}_{\text{短期金利と q の価格リスク}}\qquad+\qquad\underbrace{\log\sum_jp_{ij}\exp\Big(\hat A_n(j)+\hat B_n\mu(j)-\hat B_{nx}\Sigma_x(j)\lambda(j)+\tfrac12\hat B_n\Sigma(j)\Sigma(j)'\hat B_n'\Big)}_{\text{次期レジームでの混合}}\tag{22}
$$

> （式の意図・補足）n 期債価格から n+1 期債価格を作る再帰で、原論文の (B-2) の第1式である。ここで B̂_{nx} は B̂_n の f, π の成分、Σ_x(j) は Σ(j) の f, π のブロックである。レジームでの混合が対数和の形で入るのが、レジームなしのアフィン解との違いである。導出は A.3。

**実質の B の再帰**

$$
\underbrace{\hat B_{n+1}}_{\text{n+1期の係数}}\qquad=\qquad\underbrace{-\delta_1'}_{\text{短期金利}}\qquad+\qquad\underbrace{\hat B_n\Phi}_{\text{持ち越し}}\qquad\underbrace{-\hat B_{nq}\sigma_q\gamma_1e_1'}_{\text{q の時変リスク価格}}\tag{23}
$$

> （式の意図・補足）X_t の係数の再帰で、原論文の (B-2) の第2式である。γ_1 が q の係数だけを動かす。

**初期値（実質）**

$$
\underbrace{\hat A_1(i)}_{\text{1期の定数}}\qquad=\qquad\underbrace{-\delta_0}_{\text{定数}}\tag{24}
$$

$$
\underbrace{\hat B_1}_{\text{1期の係数}}\qquad=\qquad\underbrace{-\delta_1'}_{\text{係数}}\tag{25}
$$

> （式の意図・補足）1期債の価格は e^{−r̂_t} なので、定数が −δ_0、係数が −δ_1' になる。原論文の (B-3) である。(22)(23) を n=0（Â_0=0, B̂_0=0）から回しても同じ値になる。

**名目債券価格**

$$
\underbrace{P^n_t(i)}_{\text{名目 n 期債価格}}\qquad=\qquad\underbrace{\exp\big(A_n(i)+B_nX_t\big)}_{\text{アフィン関数の指数}}\tag{26}
$$

$$
\underbrace{y^n_t(i)}_{\text{名目利回り}}\qquad=\qquad\underbrace{-\frac1n}_{\text{平均化}}\qquad\underbrace{\big(A_n(i)+B_nX_t\big)}_{\text{対数価格}}\tag{27}
$$

> （式の意図・補足）名目債も同じ形で、原論文の (11)(12)(C-1) である。実質との差は、状態から π を選ぶ項（e_3）だけである。インフレの上昇は名目債価格を下げる。

**名目の A の再帰**

$$
\underbrace{A_{n+1}(i)}_{\text{n+1期の定数}}\qquad=\qquad\underbrace{-\big(\delta_0+B_{nq}\sigma_q\gamma_0\big)}_{\text{短期金利と q の価格リスク}}\qquad+\qquad\underbrace{\log\sum_jp_{ij}\exp\Big(A_n(j)+(B_n-e_3')\mu(j)-(B_{nx}-e_2')\Sigma_x(j)\lambda(j)+\tfrac12(B_n-e_3')\Sigma(j)\Sigma(j)'(B_n-e_3')'\Big)}_{\text{次期レジームでの混合}}\tag{28}
$$

> （式の意図・補足）(22) の B̂_n を B_n−e_3' に置き換えたものである。原論文の (C-2) の第1式である。ここで e_2 は f, π の2次元ブロックでの π の単位ベクトル、B_{nx} は f, π の成分で、導出は A.4。

**名目の B の再帰**

$$
\underbrace{B_{n+1}}_{\text{n+1期の係数}}\qquad=\qquad\underbrace{-\delta_1'}_{\text{短期金利}}\qquad+\qquad\underbrace{(B_n-e_3')\Phi}_{\text{物価を含む持ち越し}}\qquad\underbrace{-B_{nq}\sigma_q\gamma_1e_1'}_{\text{q の時変リスク価格}}\tag{29}
$$

> （式の意図・補足）原論文の (C-2) の第2式で、(23) の B̂_n を B_n−e_3' に置き換えたものである。

**初期値（名目）**

$$
\underbrace{A_1(i)}_{\text{1期の定数}}\qquad=\qquad\underbrace{-\delta_0}_{\text{定数}}\qquad+\qquad\underbrace{\log\sum_jp_{ij}\exp\Big(-\mu_\pi(j)+\tfrac12\sigma_\pi^2(j)+\sigma_\pi(j)\lambda_\pi(j)\Big)}_{\text{物価の対数混合}}\tag{30}
$$

$$
\underbrace{B_1}_{\text{1期の係数}}\qquad=\qquad\underbrace{-(\delta_1'+e_3'\Phi)}_{\text{短期金利と期待物価}}\tag{31}
$$

> （式の意図・補足）名目1期債では、物価の項が実質1期債に加わる。原論文の (C-3) で、ここでは e_{N_1}'Σ_x(j)λ(j)=σ_π(j)λ_π(j) を使って書いた（λ_π=0 で消える）。(28)(29) を n=0 から回しても同じ値になる。

| 記号・項目 | 意味 |
|---|---|
| $$\hat A_n(i),\hat B_n$$ | 実質債の定数（レジーム別）と係数 |
| $$A_n(i),B_n$$ | 名目債の定数と係数 |
| $$B_{nq}$$ | B_n の q の成分 |
| $$B_{nx},\Sigma_x(j)$$ | f, π の成分と、Σ(j) の f, π のブロック |
| $$\lambda(j)=(\lambda_f(j),\lambda_\pi(j))'$$ | レジーム別リスク価格 |

### 1.7 期待インフレとインフレ補償

**1期先の期待インフレ**

$$
\underbrace{E_t(\pi_{t+1}\mid s_t=i)}_{\text{1期先期待インフレ}}\qquad=\qquad\underbrace{\sum_{j}p_{ij}\mu_\pi(j)}_{\text{レジーム平均ドリフト}}\qquad+\qquad\underbrace{e_3'\Phi X_t}_{\text{線形部分}}\tag{32}
$$

> （式の意図・補足）期待インフレは、レジームが決める非線形のドリフトと、状態の線形部分に分かれる。原論文の (13) である。非線形ドリフトにより、期待インフレの突然の切り替えが表せる。

**1期のインフレ補償（レジームなし）**

$$
\underbrace{\pi^e_{t,1}}_{\text{1期インフレ補償}}\qquad=\qquad\underbrace{\mu_\pi}_{\text{ドリフト}}\qquad\underbrace{-\tfrac12\sigma_\pi^2}_{\text{Jensen項}}\qquad\underbrace{-\sigma_\pi\lambda_\pi}_{\text{リスクプレミアム}}\qquad+\qquad\underbrace{e_3'\Phi X_t}_{\text{線形部分}}\tag{33}
$$

> （式の意図・補足）レジームが 1 つのとき、名目 1 期利回りと実質短期金利の差 π^e_{t,1}=y^1_t−r̂_t は、期待インフレから Jensen 項とリスクプレミアムを引いたものになる。原論文 2.4節の式である。λ_π=0 では 1 期のリスクプレミアムは 0 になる。

**1期のインフレ補償（レジームあり）**

$$
\underbrace{\pi^e_{t,1}(i)}_{\text{1期インフレ補償}}\qquad=\qquad\underbrace{-\log\sum_jp_{ij}\exp\Big(-\mu_\pi(j)+\tfrac12\sigma_\pi^2(j)+\sigma_\pi(j)\lambda_\pi(j)\Big)}_{\text{レジームの対数混合}}\qquad+\qquad\underbrace{e_3'\Phi X_t}_{\text{線形部分}}\tag{34}
$$

> （式の意図・補足）(33) のレジーム版で、原論文の (14) である。定数が「対数和」になるため期待インフレ (32) より小さく、その差は Jensen 項と凸性バイアス（Veronesi–Yared）に由来する。推定では1bp未満である。

| 記号・項目 | 意味 |
|---|---|
| $$\pi^e_{t,n}=y^n_t-\hat y^n_t$$ | n 期のインフレ補償 |
| $$E_t(\pi_{t+1}\mid s_t=i)$$ | 1期先期待インフレ |


### 1.8 実質期間スプレッド

**2期の実質期間スプレッド（レジームなし）**

$$
\underbrace{\hat y^2_t-\hat r_t}_{\text{実質期間スプレッド}}\qquad=\qquad\underbrace{\tfrac12\big(E_t\hat r_{t+1}-\hat r_t\big)}_{\text{期待仮説の項}}\qquad\underbrace{-\tfrac14\mathrm{var}_t(\hat r_{t+1})}_{\text{Jensen項}}\qquad+\qquad\underbrace{\tfrac12\mathrm{cov}_t(\hat m_{t+1},\hat r_{t+1})}_{\text{リスクプレミアム}}\tag{35}
$$

> （式の意図・補足）2期債の利回りと短期金利の差を、期待仮説・Jensen・リスクの3項に分ける。原論文の (15) で、導出は A.6。

**リスクプレミアム項（レジームなし）**

$$
\underbrace{\mathrm{cov}_t(\hat m_{t+1},\hat r_{t+1})}_{\text{カーネルと実質金利}}\qquad=\qquad\underbrace{-\gamma_0\sigma_q}_{\text{q の定数}}\qquad\underbrace{-\lambda_f\sigma_f}_{f\text{ のリスク価格}}\qquad\underbrace{-\gamma_1\sigma_qq_t}_{\text{時変部分}}\tag{36}
$$

> （式の意図・補足）λ_π=0 のもとでの共分散で、原論文の (16) である。時変部分は q_t だけに依存するため、q_t が期間プレミアムの時変性を決める。

**2期の実質期間スプレッド（レジームあり、s_t=i）**

$$
\begin{aligned}
\underbrace{\hat y^2_t(i)-\hat r_t}_{\text{実質期間スプレッド}}&=\underbrace{\tfrac12\big(E_t(\hat r_{t+1}\mid s_t=i)-\hat r_t\big)}_{\text{期待仮説の項}}\ \ \underbrace{-\tfrac12(\gamma_0\sigma_q+\gamma_1\sigma_qq_t)}_{q\text{ のリスク価格}}\\
&\quad\underbrace{-\tfrac12\log\sum_jp_{ij}\exp\Big[-\delta_1'\big(\mu(j)-E[\mu(s_{t+1})\mid s_t=i]\big)+\tfrac12\delta_1'\Sigma(j)\Sigma(j)'\delta_1+\lambda_f(j)\sigma_f(j)\Big]}_{\text{ジャンプ・Jensen・レジームのリスク価格}}
\end{aligned}\tag{37}
$$

> （式の意図・補足）レジームを入れた 2 期のスプレッドで、原論文の (17) である。レジームごとにスプレッドが切り替わるので、平坦・逆ハンプ・右上がり・右下がりが生まれる。−δ_1'(μ(j)−E[μ])はレジーム変化によるドリフトの「ジャンプリスク」を表す。導出は A.6 Step 3。

| 記号・項目 | 意味 |
|---|---|
| $$E[\mu(s_{t+1})\mid s_t=i]$$ | 次期ドリフトの条件付き平均 $$\sum_jp_{ij}\mu(j)$$ |
| $$\mathrm{var}_t,\mathrm{cov}_t$$ | 条件付き分散・共分散 |

### 1.9 インフレリスクプレミアム

**2期のインフレリスクプレミアムの4成分（レジームなし）**

$$
\underbrace{\phi_{t,2}}_{\text{2期のプレミアム}}\ =\ \tfrac12\Big[\underbrace{-\mathrm{cov}_t(\hat r_{t+1},E_{t+1}\pi_{t+2})}_{\text{実質金利×期待インフレ}}\ \underbrace{-\mathrm{cov}_t(\hat r_{t+1},\pi_{t+1})}_{\text{実質金利×当期インフレ}}\ \underbrace{+\mathrm{cov}_t(\hat m_{t+1},E_{t+1}\pi_{t+2})}_{\text{カーネル×期待インフレ}}\ \underbrace{+\mathrm{cov}_t(\hat m_{t+1},\pi_{t+1})}_{\text{カーネル×当期インフレ}}\Big]\tag{38}
$$

> （式の意図・補足）実質金利とインフレの負の相関は正のプレミアムを意味するが、Mundell–Tobin 効果が必ず正のプレミアムを生むわけではない（カーネルの項が上回りうる）。原論文の (18) で、Jensen 項を無視している。導出は A.7 Step 8。

**インフレリスクプレミアム（レジームなし）**

$$
\underbrace{\phi_{t,2}}_{\text{2期のプレミアム}}\qquad=\qquad-\tfrac12\Big[\underbrace{\delta_\pi\sigma_\pi^2(1+\Phi_{\pi\pi})}_{\pi\text{ の項}}\ +\ \underbrace{\Phi_{\pi q}(\sigma_q^2+\gamma_1\sigma_qq_t)}_{q\text{ の項（時変）}}\ +\ \underbrace{\Phi_{\pi f}(\sigma_f^2+\lambda_f\sigma_f)}_{f\text{ の項}}\Big]\tag{39}
$$

> （式の意図・補足）(38) に (13)(14)(36) を代入した式で、原論文の (19) である。実質金利とインフレの相関がない（δ_π=Φ_{πq}=Φ_{πf}=0）なら 0 になる。時変性は q_t だけから生まれ、平均水準は λ_f にも依存する（λ_f は実質金利と期待インフレの相関には効かない）。

**インフレリスクプレミアム（レジームあり、s_t=i）**

$$
\begin{aligned}
\underbrace{\phi_{t,2}(i)}_{\text{2期のプレミアム}}&=-\tfrac12\Big\{\underbrace{\textstyle\sum_jp_{ij}\,a_j\,b_j-\Big(\sum_jp_{ij}a_j\Big)\Big(\sum_jp_{ij}b_j\Big)}_{\text{レジーム間の共分散}}\ +\ \underbrace{\delta_\pi(1+\Phi_{\pi\pi})\textstyle\sum_jp_{ij}\sigma_\pi^2(j)}_{\pi\text{ の項}}\\
&\qquad\quad+\underbrace{\Phi_{\pi q}(\sigma_q^2+\gamma_1\sigma_qq_t)}_{q\text{ の項（時変）}}\ +\ \underbrace{\Phi_{\pi f}\textstyle\sum_jp_{ij}\big(\sigma_f^2(j)+\lambda_f(j)\sigma_f(j)\big)}_{f\text{ の項}}\Big\}
\end{aligned}\tag{40}
$$

> （式の意図・補足）原論文の (20) で、a_j=μ_f(j)+δ_πμ_π(j)+½λ_f(j)²、b_j=(1+Φ_{ππ})μ_π(j)+Σ_kp_{jk}μ_π(k)+Φ_{πf}μ_f(j) と置いた。q の項は (39) と同じで、他の項がレジーム依存・非線形になる。a_j の ½λ_f(j)² は、導出では −λ_f(j)σ_f(j) に近い項として現れる（数値差は0.03bp程度で、本記事による補足。A.7）。

| 記号・項目 | 意味 |
|---|---|
| $$\phi_{t,2}(i)$$ | レジーム i での2期インフレリスクプレミアム |
| $$a_j,b_j$$ | 式(40)の補助量（レジーム j の関数） |

### 1.10 観測方程式と尤度

**観測ベクトル**

$$
\underbrace{Z_t}_{\text{観測ベクトル}}\qquad=\qquad\underbrace{\mathbf A_1(s_t)}_{\text{定数}}\qquad+\qquad\underbrace{\mathbf B_1X_t}_{\text{状態の線形和}}\tag{41}
$$

> （式の意図・補足）誤差なしで観測する名目利回り Y_{1t}（潜在因子と同数）と π_t をまとめたベクトル Z_t=(Y_{1t}',π_t)' が、状態のアフィン関数になる。原論文の (D-1) で、A_1(s_t) は −A_n(s_t)/n を積み、B_1 は −B_n/n と e_3' を積んだ行列である。

**潜在因子の逆算**

$$
\underbrace{X_t}_{\text{状態}}\qquad=\qquad\underbrace{\mathbf B_1^{-1}\big(Z_t-\mathbf A_1(s_t)\big)}_{\text{観測から逆算}}\tag{42}
$$

> （式の意図・補足）B_1 が正則なら、観測から q と f を復元できる。原論文の (D-3) である。

**レジーム切り替え VAR（RS-VAR）**

$$
\underbrace{Z_t}_{\text{観測}}\qquad=\qquad\underbrace{c(s_t,s_{t-1})}_{\text{定数}}\qquad+\qquad\underbrace{\Psi Z_{t-1}}_{\text{自己回帰}}\qquad+\qquad\underbrace{\Omega(s_t)\varepsilon_t}_{\text{ショック}}\tag{43}
$$

> （式の意図・補足）(42) を (41) と (3) に代入して得る。原論文の (D-4) で、複雑な交差方程式制約を持つ RS-VAR になる。導出は A.8。

$$
\underbrace{c(s_t,s_{t-1})}_{\text{定数}}\qquad=\qquad\underbrace{\mathbf A_1(s_t)}_{\text{今期の定数}}\qquad+\qquad\underbrace{\mathbf B_1\mu(s_t)}_{\text{ドリフト}}\qquad-\qquad\underbrace{\mathbf B_1\Phi\mathbf B_1^{-1}\mathbf A_1(s_{t-1})}_{\text{前期の定数の持ち越し}}\tag{44}
$$

$$
\underbrace{\Psi}_{\text{自己回帰行列}}\qquad=\qquad\underbrace{\mathbf B_1\Phi\mathbf B_1^{-1}}_{\text{Φ の基底変換}}\tag{45}
$$

$$
\underbrace{\Omega(s_t)}_{\text{ショック行列}}\qquad=\qquad\underbrace{\mathbf B_1\Sigma(s_t)}_{\text{Σ の基底変換}}\tag{46}
$$

> （式の意図・補足）(43) の係数で、原論文の (D-4) 直下の定義である。Ψ はレジーム不変、c は今期と前期のレジームに依存する。

**誤差つきの利回り**

$$
\underbrace{Y_{2t}}_{\text{誤差つき利回り}}\qquad=\qquad\underbrace{\mathbf A_2(s_t)}_{\text{定数}}\qquad+\qquad\underbrace{\mathbf B_2X_t}_{\text{状態の線形和}}\qquad+\qquad\underbrace{u_t}_{\text{観測誤差}}\tag{47}
$$

> （式の意図・補足）4期・12期利回りは誤差つきで観測し、モデルの過剰識別の検証に使う。原論文の (D-5) で、u_t~N(0,V)（V は対角）、ε と無相関である。

**尤度**

$$
\underbrace{L}_{\text{尤度}}\qquad=\qquad\underbrace{\prod_t\sum_{s^{\ast}_t}}_{\text{レジームを積分消去}}\qquad\underbrace{f(Z_t\mid s^{\ast}_t,I_{t-1})}_{\text{Z の密度}}\qquad\underbrace{f(Y_{2t}\mid Z_t,s^{\ast}_t,I_{t-1})}_{\text{誤差の密度}}\qquad\underbrace{\Pr(s^{\ast}_t\mid I_{t-1})}_{\text{事前確率}}\tag{48}
$$

> （式の意図・補足）$$s^{\ast}_t$$ は $$(s_t,s_{t-1})$$ の組で、Hamilton・Gray のアルゴリズムで評価する。原論文の (D-7) で、標準のアフィンモデルと違い、利回りと誤差の尤度の単純な積にならない。

**フィルタ（事前確率と更新）**

$$
\underbrace{\Pr(s^{\ast}_t=i\mid I_{t-1})}_{\text{事前確率}}\qquad=\qquad\underbrace{\sum_jp^{\ast}_{ji}\Pr(s^{\ast}_{t-1}=j\mid I_{t-1})}_{\text{前期の事後を遷移}}\tag{49}
$$

$$
\underbrace{\Pr(s^{\ast}_t=j\mid I_t)}_{\text{事後確率}}\qquad=\qquad\underbrace{\frac{f(Z_t\mid s^{\ast}_t=j,I_{t-1})\Pr(s^{\ast}_t=j\mid I_{t-1})}{\sum_kf(Z_t\mid s^{\ast}_t=k,I_{t-1})\Pr(s^{\ast}_t=k\mid I_{t-1})}}_{\text{ベイズ更新}}\tag{50}
$$

> （式の意図・補足）原論文の (D-8) で、遷移で事前確率を作り、観測でベイズ更新する。

| 記号・項目 | 意味 |
|---|---|
| $$Z_t=(Y_{1t}',\pi_t)'$$ | 誤差なしで観測する変数 |
| $$Y_{2t}$$ | 誤差つきで観測する利回り |
| $$s^{\ast}_t=(s_t,s_{t-1})$$ | 拡張レジーム |
| $$I_t$$ | t 時点の情報集合 |

### 1.11 定常モーメント

**後ろ向き遷移確率**

$$
\underbrace{b_{ij}}_{\text{後ろ向き確率}}\qquad=\qquad\underbrace{\Pr(s_t=j\mid s_{t+1}=i)}_{\text{時間を戻す}}\qquad=\qquad\underbrace{p_{ji}\frac{\pi_j}{\pi_i}}_{\text{ベイズの定理}}\tag{51}
$$

> （式の意図・補足）E(X_t|s_{t+1}) を作るために、時間を逆にしたマルコフ連鎖を使う。原論文の (G-2) 直下で、π_i は安定確率である。

**条件付き平均**

$$
\underbrace{\mathrm{vec}\big[\tilde E(X_t\mid s_t)\big]}_{\text{各レジームの平均}}\qquad=\qquad\underbrace{(I-B\otimes\Phi)^{-1}}_{\text{線形方程式の解}}\qquad\underbrace{\mathrm{vec}\big[\tilde\mu(s_t)\big]}_{\text{ドリフト}}\tag{52}
$$

> （式の意図・補足）E(X_t|s_t=i) を列に並べた行列 Ẽ について、Ẽ=μ̃+ΦẼB' が成り立つ（G-3）。Timmermann の設定と違い、Φ が μ(s_{t+1}) の外にあるため計算が複雑になる。B={b_{ij}} である。導出は A.9。

**無条件平均**

$$
\underbrace{E(X_t)}_{\text{無条件平均}}\qquad=\qquad\underbrace{(I-\Phi)^{-1}}_{\text{定常解}}\qquad\underbrace{\sum_i\pi_i\mu(i)}_{\text{ドリフトの平均}}\tag{53}
$$

> （式の意図・補足）(3) の両辺の期待値をとる。原論文の (G-10) で、(52) の加重平均と一致する。

**二次モーメント**

$$
\underbrace{G(i)}_{\text{補助行列}}\qquad=\qquad\underbrace{\mu(i)\mu(i)'+\Sigma(i)\Sigma(i)'}_{\text{ドリフトとショック}}\qquad+\qquad\underbrace{\mu(i)E(X_t\mid s_{t+1}{=}i)'\Phi'+\Phi E(X_t\mid s_{t+1}{=}i)\mu(i)'}_{\text{交差項}}\tag{54}
$$

$$
\underbrace{\mathrm{vec}\big[\tilde E(X_tX_t'\mid s_t)\big]}_{\text{二次モーメント}}\qquad=\qquad\underbrace{\big(I_{KN^2}-B\otimes(\Phi\otimes\Phi)\big)^{-1}}_{\text{線形方程式の解}}\qquad\underbrace{\mathrm{vec}[\tilde G]}_{\text{補助行列を積む}}\tag{55}
$$

$$
\underbrace{\mathrm{var}(X_t)}_{\text{無条件分散}}\qquad=\qquad\underbrace{\sum_i\pi_i\big\{\mathrm{var}(X_t\mid s_t{=}i)+E(X_t\mid s_t{=}i)E(X_t\mid s_t{=}i)'\big\}}_{\text{全分散の公式}}\qquad\underbrace{-E(X_t)E(X_t)'}_{\text{平均の二乗}}\tag{56}
$$

> （式の意図・補足）原論文の (G-7)(G-9)(G-11) で、N=3 は状態の次元、G̃ は vec[G(i)] を積んだベクトルである。(55) は E(X_{t+1}X_{t+1}'|s_{t+1}) の再帰から出る。

**利回りの条件付き・無条件モーメント**

$$
\underbrace{E(Y_t\mid s_t)}_{\text{利回りの条件付き平均}}\qquad=\qquad\underbrace{A(s_t)}_{\text{定数}}\qquad+\qquad\underbrace{B\,E(X_t\mid s_t)}_{\text{状態の平均}}\tag{57}
$$

$$
\underbrace{E(Y_t)}_{\text{無条件平均}}\qquad=\qquad\underbrace{\sum_i\pi_iE(Y_t\mid s_t{=}i)}_{\text{加重平均}}\tag{58}
$$

$$
\underbrace{\mathrm{var}(Y_t)}_{\text{無条件分散}}\qquad=\qquad\underbrace{\sum_i\pi_i\big\{B\,\mathrm{var}(X_t\mid s_t{=}i)B'+E(Y_t\mid s_t{=}i)E(Y_t\mid s_t{=}i)'\big\}}_{\text{全分散の公式}}\qquad\underbrace{-E(Y_t)E(Y_t)'}_{\text{平均の二乗}}\tag{59}
$$

> （式の意図・補足）利回りは Y_t=A(s_t)+BX_t の形で、原論文の (G-12)(G-13) である。(58)(59) は、レジーム別の平均・分散を安定確率で混ぜる。

| 記号・項目 | 意味 |
|---|---|
| $$\pi_i$$ | レジーム i の安定確率 |
| $$B=\{b_{ij}\}$$ | 後ろ向き遷移行列（式(52)(55)。式(57)(59)の B は利回りの係数行列で、別の量） |
| $$Y_t=A(s_t)+BX_t$$ | 利回りのベクトル |

### 1.12 主要帰結：名目利回り＝実質利回り＋期待インフレ＋インフレリスクプレミアム

**主要式**

$$
\boxed{\begin{aligned}
\underbrace{y^n_t(i)}_{\text{名目利回り}}&=\underbrace{-\tfrac1n\big(A_n(i)+B_nX_t\big)}_{\text{(26)(27) の再帰}}\\
\underbrace{\hat y^n_t(i)}_{\text{実質利回り}}&=\underbrace{-\tfrac1n\big(\hat A_n(i)+\hat B_nX_t\big)}_{\text{(20)(21) の再帰}}\\
\underbrace{\phi_{t,n}(i)}_{\text{プレミアム}}&=\underbrace{y^n_t(i)-\hat y^n_t(i)-E_t(\pi_{t+n,n})}_{\text{名目から実質と期待インフレを引く}}
\end{aligned}}\tag{60}
$$

> （式の意図・補足）名目と実質の利回りが同じ形のアフィン式で、再帰の定数と係数だけが違う。差からインフレ補償を取り、期待インフレ (2) を引いた残りがインフレリスクプレミアムである。本記事による主要式のまとめで、導出は付録の A.3〜A.7 にある。

**主要式の読み方**

**ひと目で言うと**：名目イールドカーブは、物価連動債の利回り（実質）、期待インフレ、インフレリスクプレミアムの3層でできている。論文の推定では、実質カーブはほぼ平坦で、満期とともに増えるインフレリスクプレミアムが名目カーブの右上がりを説明する。レジームが切り替わると実質カーブの形は変わるが、プレミアムが逆向きに効いて名目カーブは右下がりにならない。

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$-\tfrac1n(A_n(i)+B_nX_t)$$ | 名目利回り | 再帰 (28)〜(31) で決まるアフィン式。物価の項 e_3 が実質との違いで、インフレが上がると下がる側に効く。 |
| $$-\tfrac1n(\hat A_n(i)+\hat B_nX_t)$$ | 実質利回り | 再帰 (22)〜(25) で決まる。q・f・π のレジーム別の定数が、実質カーブの形をレジームごとに変える。 |
| $$y^n-\hat y^n-E_t(\pi_{t+n,n})$$ | インフレリスクプレミアム | 負の価格リスク（λ_f, γ_1）と、π の持続性（Φ_{ππ}, Φ_{πf}）が大きいほど満期とともに増える。式 (39)(40)。 |

**意味**：同じ状態 X_t とレジーム s_t から、実質・名目の利回りと期待インフレが一貫して計算でき、それらの差としてプレミアムが識別される。λ_π=0 の置き方が水準を決める。

**結論へのつながり**：論文の主張1（実質カーブは約1.3%で平坦）、主張4（右上がりのプレミアム）、主張6・7（名目の変動の約80%がインフレ関連）は、この3成分の計算から出る。モデルは実質金利の水準を λ_π=0 の仮定の下でしか主張しない。

**比較静学・特殊ケース**

| 変化・条件 | 結果 | 符号・式 |
|---|---|---|
| δ_π=Φ_{πq}=Φ_{πf}=0（実質金利とインフレが無相関） | 2期のプレミアムが 0 | (39) |
| λ_f を負に大きくする | プレミアムが増える（ただし名目スプレッドを過大にする） | (39) の Φ_{πf}λ_fσ_f の項 |
| Φ_{ππ}, Φ_{πf} を大きくする（インフレの持続性） | 20期プレミアムが大きく増え、実質金利と期待インフレの負相関が正に転じうる | (40) |
| 単一レジーム化（K=1） | 実質・名目の利回りが X_t のアフィン関数になり、(15) 以外の式は (14)(35)(39) に戻る | (14)(35)(39) |
| 実質カーブが右下がりのレジーム（2, 4） | プレミアムが右上がりで打ち消し、名目カーブは右下がりにならない | (37)(40) |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 | 証拠（データ・期間／方法／主要な数値と不確実性） |
|---|---|---|
| 無条件の実質イールドカーブは平坦（約1.3%） | 実質利回りの再帰 (20)〜(25) と安定確率で平均をとる。 | 1952Q2〜2004Q4の四半期データ／最尤推定／20期で1.3%、実質期間スプレッド7bp（標準誤差28bp）。 |
| 一部のレジームで実質カーブが右下がり | レジームごとの定数 Â_n(i) と λ_f(j) の符号反転（(37)）。 | レジーム2・4で20期実質利回り1.59%・1.52%（短期は約2%）／標準誤差0.4〜0.5%。 |
| 右上がりの名目カーブ | 満期とともに増えるインフレリスクプレミアム（(39)(40)）。 | 20期プレミアム無条件1.14%（標準誤差0.36）／名目スプレッドは1.21%でデータの1.00%の1標準誤差内。 |
| 実質金利と実際のインフレの負の相関（弱い） | δ_π<0（(12)(13)）。 | 1期の相関は全レジームで負（−0.34）／標準誤差0.29で有意でない。 |
| 実質金利は景気順応、名目金利は景気順応でない | 期待インフレが景気後退で上がる。 | NBER景気循環／インフレ補償は後退4.73%、拡張3.57%（モデル値）。 |
| 名目金利の変動の約80%はインフレ関連 | 期待インフレとプレミアムが長短の利回りに共通に効く。 | 分散分解／1期で実質0.20、20期で0.20（標準誤差0.09）。 |

## 3. 整理している点 {#sec3}

- 実質金利、期待インフレ、インフレリスクプレミアムを、名目利回りとインフレだけから同時に識別する枠組み（λ_π=0 と閉形式解）を整理している。
- 実質側（f）とインフレ側（π）のレジームを分け、それぞれが実質カーブの形と期待インフレの切り替えに別々に効くことを整理している。
- 時変リスク価格 q が、債券の期待超過収益とインフレリスクプレミアムの時変性を生む経路を整理している。

## 4. 対象外の現象 {#sec4}

### 4.1 論文が主張しないこと

- 実質金利の水準の絶対的な確定（水準は λ_π=0 の仮定に依存する）。
- 遷移確率がマクロ変数に依存する場合や、フィードバック Φ がレジームで変わる場合（閉形式が失われるため対象外）。
- レジームの経済的な原因の厳密な識別（Taylor ルールとの整合は解釈にとどまる）。
- 期待仮説からの乖離と Fisher 仮説の乖離の関係（今後の課題）。

### 4.2 結論を支えている暗黙の仮定

| 暗黙の仮定 | 外すと何が変わるか | 原論文は検討しているか |
|---|---|---|
| 1期のインフレリスクプレミアム λ_π=0（A7） | 実質金利の水準とインフレリスクプレミアムの水準が逆向きに動き、水準が識別されない | 部分的に（λ_π≠0 のモデルは実質金利が低く、当てはまりが悪いと述べる） |
| レジーム遷移確率が定数（A3） | レジームのリスク価格が識別でき、プレミアムの形が変わる可能性 | 論文は閉形式を保つ制約として挙げる（Dai-Singleton-Yang との比較） |
| 平均回帰（Φ）がレジームで不変（A2） | 閉形式が失われ、数値計算が必要になる | 限界として挙げている |
| 実質金利が状態のアフィン関数（A4）（本記事による補足） | 非線形の実質金利を入れると、実質カーブの形が変わる | 検討していない |

### 4.4 未解決の問い・今後の課題

- 期待仮説からの乖離と Fisher 仮説からの乖離を結びつける（原論文が挙げる課題）。
- 景気循環と金融政策の変化が、レジーム切り替えの原因になっているかの詳細な検討（原論文が挙げる課題）。
- 実質金利を直接観測できる TIPS 利回りを入れた識別（本記事による補足）。

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Dai, Q., & Singleton, K. J. (2000). Specification analysis of affine term structure models. *Journal of Finance*, 55(5), 1943–1978.
  - **位置づけ**: アフィン期間構造モデルの識別条件を整理した金字塔的論文で、本モデルの識別（Σ の対角化、Φ の下三角）の基礎。
- **[前提]** Hamilton, J. D. (1989). A new approach to the economic analysis of nonstationary time series and the business cycle. *Econometrica*, 57(2), 357–384.
  - **位置づけ**: レジーム切り替えモデルとその尤度の評価法で、本モデルの推定の道具。
- **[前提]** Campbell, J. Y., & Viceira, L. M. (2001). Who should buy long-term bonds? *American Economic Review*, 91(1), 99–127.
  - **位置づけ**: レジームなしの実質・名目期間構造モデルで、論文が比較するモデル Iw に近い。
- **[対抗]** Bansal, R., & Zhou, H. (2002). Term structure of interest rates with regime shifts. *Journal of Finance*, 57(5), 1997–2043.
  - **位置づけ**: レジームで平均回帰が切り替わる名目の期間構造モデル（近似解）で、本モデルが閉形式を優先して外した仮定を持つ。
- **[実証]** Roll, R. (2004). Empirical TIPS. *Financial Analysts Journal*, 60(1), 31–53.
  - **位置づけ**: TIPS データで、名目カーブのほうが実質カーブより急で、プレミアムが満期とともに増える点を確認した研究。
- **[後続]** Ang, A., Bekaert, G., & Wei, M. (2007). Do macro variables, asset markets, or surveys forecast inflation better? *Journal of Monetary Economics*, 54(4), 1163–1212.
  - **位置づけ**: 同じ著者がインフレ予測の観点から、レジーム切り替えモデルとサーベイを比較した後続研究。
- **[後続]** Chernov, M., & Mueller, P. (2012). The term structure of inflation expectations. *Journal of Financial Economics*, 106(2), 367–394.
  - **位置づけ**: サーベイを加えて、名目カーブに隠れた因子を推定し、インフレリスクプレミアムの推定がモデルに依存することを示した研究。

---


## 付録：導出手順 {#appendix}

### A.0 構造図

```
状態 X_t=(q,f,π) と レジーム s_t ── (3)〜(11)
   │
   ├─ 実質短期金利 r̂_t (12) ── 共分散 (13)(14)(15) ── A.2
   │
   ├─ カーネル m̂ (16)(17)(18) ── 名目 m (19)
   │        │
   │        ├─ 実質債券 (20)〜(25) ── A.3 ─┐
   │        └─ 名目債券 (26)〜(31) ── A.4 ─┤
   │                                      ├─ 期待インフレ・補償 (32)〜(34) ── A.5
   │                                      ├─ 実質期間スプレッド (35)〜(37) ── A.6
   │                                      └─ インフレリスクプレミアム (38)〜(40) ── A.7
   │
   ├─ 観測方程式・尤度 (41)〜(50) ── A.8
   └─ 定常モーメント (51)〜(59) ── A.9
                  ↓
        主要式 (60) ── 数値確認 A.10
```

### A.1 使う道具

数値例は、[A.10 の表B](#examples) にある。

**T1 ガウス型モーメント母関数**

$$
\underbrace{E\big[\exp(a'\varepsilon)\big]}_{\text{指数の期待値}}\qquad=\qquad\underbrace{\exp\big(\tfrac12a'a\big)}_{\text{分散の半分}}\tag{61}
$$

> （式の意図・補足）ε~N(0,I) のとき a'ε は平均0・分散 a'a の正規変数なので、指数の期待値が閉形式になる。A.3・A.4 の Step 3 で、カーネルと債券価格の積の期待値に使う。

**T2 レジームでの混合**

$$
\underbrace{E\big[g\mid s_t=i\big]}_{\text{条件付き期待値}}\qquad=\qquad\underbrace{\sum_jp_{ij}}_{\text{次期レジームの確率}}\qquad\underbrace{E\big[g\mid s_{t+1}=j\big]}_{\text{レジーム j での期待値}}\tag{62}
$$

> （式の意図・補足）全確率の法則で、s_{t+1} の確率で重み付ける。債券価格の再帰が「対数和」の形になる理由である。

**T3 アフィン形の係数比較**

$$
\underbrace{c_0+c_1'X_t=0\ \ \forall X_t}_{\text{すべての状態で成り立つ}}\qquad\Longrightarrow\qquad\underbrace{c_0=0,\ c_1=0}_{\text{定数と係数が別々に0}}\tag{63}
$$

> （式の意図・補足）アフィン形の恒等式から、定数項と X_t の係数を別々に比べられる。再帰 (22)(23) の導出で、帰納法の仮定のもとで使う。

**T4 累積量展開**

$$
\underbrace{\log\sum_jp_j\,e^{a_j}}_{\text{対数和}}\qquad\approx\qquad\underbrace{\sum_jp_ja_j}_{\text{平均}}\qquad+\qquad\underbrace{\tfrac12\Big[\sum_jp_ja_j^2-\Big(\sum_jp_ja_j\Big)^2\Big]}_{\text{分散の半分}}\tag{64}
$$

> （式の意図・補足）a_j が小さいとき、3次以上の累積量を無視した近似である。A.7 で、レジームの対数和を共分散の形にする。

**T5 時間反転**

$$
\underbrace{\pi_ib_{ij}}_{\text{逆向きの流れ}}\qquad=\qquad\underbrace{\pi_jp_{ji}}_{\text{順向きの流れ}}\tag{65}
$$

> （式の意図・補足）定常分布のもとで、レジーム j から i への流れを、順向き・逆向きで数えた式である。(51) の定義そのもので、A.9 で使う。

**T6 vec とクロネッカー積**

$$
\underbrace{\mathrm{vec}(AXB)}_{\text{行列積の vec}}\qquad=\qquad\underbrace{(B'\otimes A)\,\mathrm{vec}(X)}_{\text{クロネッカー積}}\tag{66}
$$

> （式の意図・補足）行列方程式 Ẽ=μ̃+ΦẼB' を線形方程式 (52) に直すときに使う。

**T7 ガウス型共分散**

$$
\underbrace{\mathrm{cov}(a'\varepsilon,b'\varepsilon)}_{\text{共分散}}\qquad=\qquad\underbrace{a'b}_{\text{内積}}\tag{67}
$$

> （式の意図・補足）ε~N(0,I) のとき、同じショックに載る2つの線形結合の共分散は係数の内積になる。A.2 で使う。

### A.2 共分散の導出

数値例は、[A.10 の表B](#examples) にある。

**Step 1　非期待部分の分解**〔使う仮定：A2, A8〕

$$
\underbrace{\hat r_{t+1}-E_t\hat r_{t+1}}_{\text{非期待部分}}\qquad=\qquad\underbrace{\delta_1'\big(\mu(s_{t+1})-E[\mu(s_{t+1})\mid s_t]\big)}_{\text{レジーム変化}}\qquad+\qquad\underbrace{\delta_1'\Sigma(s_{t+1})\varepsilon_{t+1}}_{\text{ショック}}\tag{68}
$$

> （式の意図・補足）(12) と (3) から出る式で、レジームなしでは第1項が消える。以降の共分散は、この式と、同様の π_{t+1}、E_{t+1}π_{t+2} の式の積の期待値である。

**Step 2　式 (13) の導出**〔使う仮定：A8〕

$$
\underbrace{\mathrm{cov}_t(\hat r_{t+1},\pi_{t+1})}_{\text{共分散}}\qquad=\qquad\underbrace{\delta_1'\Sigma\Sigma'e_3}_{\text{T7 を適用}}\qquad=\qquad\underbrace{\delta_\pi\sigma_\pi^2}_{\Sigma\text{ が対角}}\tag{69}
$$

> （式の意図・補足）π_{t+1} の非期待部分は e_3'Σε で、T7 を使うと (13) になる。Σ が対角なので、π 成分だけが残る。

**Step 3　式 (14) の導出**〔使う仮定：A2, A8〕

$$
\underbrace{\mathrm{cov}_t(\hat r_{t+1},E_{t+1}\pi_{t+2})}_{\text{共分散}}\qquad=\qquad\underbrace{\delta_1'\Sigma\Sigma'\Phi'e_3}_{E_{t+1}\pi_{t+2}=e_3'\Phi X_{t+1}\text{ を使う}}\qquad=\qquad\underbrace{\sum_m\delta_m\Phi_{\pi m}\sigma_m^2}_{\text{成分ごとの和}}\tag{70}
$$

> （式の意図・補足）レジームなしでは E_{t+1}π_{t+2}=e_3'ΦX_{t+1}+定数なので、その非期待部分は e_3'ΦΣε である。T7 により (14) になる。

**Step 4　レジームあり（K=2）の分解**〔使う仮定：A3〕

$$
\underbrace{\mathrm{cov}_t(\hat r_{t+1},E_{t+1}\pi_{t+2}\mid i)}_{\text{共分散}}\qquad=\qquad\underbrace{\sum_jp_{ij}\,\delta_1'\Sigma(j)\Sigma(j)'\Phi'e_3}_{\text{レジーム内}}\qquad+\qquad\underbrace{p_{i1}p_{i2}\,\Delta_r\,\Delta_w}_{\text{レジーム間}}\tag{71}
$$

> （式の意図・補足）全共分散の公式で、レジーム内（(14) の分散を平均）とレジーム間（2点分布の共分散 p_{i1}p_{i2}Δ_rΔ_w）に分ける。ここで Δ_r=δ_1'(μ(1)−μ(2))、Δ_w=e_3'Φ(μ(1)−μ(2))+Σ_k(p_{1k}−p_{2k})μ_π(k) である。展開すると、交差項の係数は δ_fΦ_{ππ}+δ_πΦ_{πf} になり、Σ_k(p_{1k}−p_{2k})μ_π(k) の項が加わる（本記事による補足で、原論文の (15) の印字との差は仮設の例で約0.5%）。

**確認**

p_{i1}p_{i2}→0（一方のレジームに留まる）とすると (15)→(14) に戻る。

### A.3 実質債券価格

数値例は、[A.10 の表B](#examples) にある。

**Step 1　1期債（原論文の (B-4)）**〔使う仮定：A5, A8〕

$$
\underbrace{\hat P^1_t(i)}_{\text{1期債価格}}\qquad=\qquad\underbrace{\sum_jp_{ij}E_t\big[\exp(\hat m_{t+1})\mid s_{t+1}=j\big]}_{\text{T2}}\qquad=\qquad\underbrace{\exp(-\delta_0-\delta_1'X_t)}_{\text{T1 で}\lambda\text{ の項が消える}}\tag{72}
$$

> （式の意図・補足）(16) の指数を T1 で評価すると、−λ'λ/2 と +λ'λ/2 が打ち消し、e^{−r̂_t} が残る。これが (24)(25) の初期値で、レジーム別の確率の和 Σp_{ij}=1 を使う。

**Step 2　n+1 期債の条件付き期待値（(B-5)）**〔使う仮定：A2, A3〕

$$
\underbrace{\hat P^{n+1}_t(i)}_{n+1\text{期債価格}}\qquad=\qquad\underbrace{\sum_jp_{ij}E_t\Big[\exp\big(\hat m_{t+1}+\hat A_n(j)+\hat B_nX_{t+1}\big)\Big]}_{\text{帰納法の仮定 (20) を使う}}\tag{73}
$$

> （式の意図・補足）P̂^{n+1}_t=E_t[M̂_{t+1}P̂^n_{t+1}] に、n 期債が (20) の形だという帰納法の仮定を入れる。次の Step で X_{t+1} に (3) を代入する。

**Step 3　ε の期待値（(B-6)）**〔使う仮定：A8〕

$$
\underbrace{\hat P^{n+1}_t(i)}_{\text{n+1期債価格}}\ =\ \underbrace{e^{-\delta_0+(\hat B_n\Phi-\delta_1')X_t}}_{X_t\text{ に依存する部分}}\ \underbrace{\sum_jp_{ij}\exp\Big(\hat A_n(j)+\hat B_n\mu(j)-\hat B_n\Sigma(j)\lambda_t(j)+\tfrac12\hat B_n\Sigma(j)\Sigma(j)'\hat B_n'\Big)}_{\text{レジームの混合}}\tag{74}
$$

> （式の意図・補足）T1 で ε を消すと、指数に ½(B̂_nΣ(j)−λ_t(j)')(B̂_nΣ(j)−λ_t(j)')' が出て、−½λ'λ と打ち消す。Step 2 からこの式への変形で、リスク価格の項 −B̂_nΣ(j)λ_t(j) が残る。

**Step 4　q と (f, π) の分離（(B-7)）と再帰**〔使う仮定：A5〕

$$
\underbrace{\hat B_n\Sigma(j)\lambda_t(j)}_{\text{リスク価格の項}}\qquad=\qquad\underbrace{\hat B_{nq}\sigma_q(\gamma_0+\gamma_1e_1'X_t)}_{q\text{ の項}}\qquad+\qquad\underbrace{\hat B_{nx}\Sigma_x(j)\lambda(j)}_{f,\pi\text{ の項}}\tag{75}
$$

> （式の意図・補足）λ_t(j) の第1成分が γ_t で、第2・3成分が λ(j) である。γ_t が X_t に依存するため、−B̂_{nq}σ_qγ_1e_1' が B̂_{n+1} に入り（(23)）、定数部分が (22) になる。X_t の係数と定数を T3 で別々に比べて、再帰が完成する。

**確認**

n=1→2 の再帰値を、4レジーム×3次元の数値積分で直接求めた2期債価格と比べる（表B）。さらに20期まで反復した無条件の実質利回りを、原論文の値と比べる。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | δ_0, δ_1, Φ, μ(j), Σ(j), λ(j), γ_0, γ_1, Π |
| 使う道具 | T1, T2, T3 |

### A.4 名目債券価格

数値例は、[A.10 の表B](#examples) にある。

**Step 1　1期債（(C-4)）**〔使う仮定：A6〕

$$
\underbrace{P^1_t(i)}_{\text{名目1期債}}\qquad=\qquad\underbrace{\sum_jp_{ij}E_t\big[\exp(\hat m_{t+1}-e_3'X_{t+1})\big]}_{\text{(19) から}}\qquad=\qquad\underbrace{\exp\big(A_1(i)+B_1X_t\big)}_{(30)(31)}\tag{76}
$$

> （式の意図・補足）実質1期債と同じ計算に、−e_3'X_{t+1} の項が入る。−e_3'(μ(j)+ΦX_t+Σ(j)ε) の ε の部分が T1 に加わり、−e_3'ΦX_t が B_1 に、−μ_π(j)+σ_π²(j)/2+σ_π(j)λ_π(j) が A_1(i) の対数和に入る。

**Step 2　n 期債の一般式**〔使う仮定：A2, A3, A6〕

$$
\underbrace{P^{n+1}_t(i)}_{n+1\text{期債}}\qquad=\qquad\underbrace{\sum_jp_{ij}E_t\Big[\exp\big(\hat m_{t+1}-e_3'X_{t+1}+A_n(j)+B_nX_{t+1}\big)\Big]}_{\text{実質の Step 2 で}\ \hat B_n\to B_n-e_3'}\tag{77}
$$

> （式の意図・補足）名目カーネルでは X_{t+1} の係数が B_n−e_3' になるだけで、実質の導出 (73)〜(75) がそのまま使える。結果が (28)(29) で、n=0（A_0=0, B_0=0）から回すと (30)(31) に一致する。

**確認**

n=1→2 の名目2期債を数値積分と比べる（表B）。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | A.3 の入力と e_3 |
| 使う道具 | T1, T2, T3 |


### A.5 期待インフレとインフレ補償

数値例は、[A.10 の表B](#examples) にある。

**Step 1　1期先の期待インフレ（式(32)）**〔使う仮定：A2, A3〕

$$
\underbrace{E_t(\pi_{t+1}\mid s_t=i)}_{\text{期待インフレ}}\qquad=\qquad\underbrace{e_3'\sum_jp_{ij}\mu(j)}_{T2\text{ でドリフトを混合}}\qquad+\qquad\underbrace{e_3'\Phi X_t}_{\varepsilon\text{ の期待値は0}}\tag{78}
$$

> （式の意図・補足）(3) の期待値をレジーム確率で重み付ける。e_3'μ(j)=μ_π(j) なので (32) になる。

**Step 2　y¹−r̂ から (34) へ**〔使う仮定：A7〕

$$
\underbrace{y^1_t(i)-\hat r_t}_{\text{インフレ補償}}\qquad=\qquad\underbrace{-\big(A_1(i)+B_1X_t\big)}_{(27)}\qquad\underbrace{-\big(\delta_0+\delta_1'X_t\big)}_{(12)}\qquad=\qquad\underbrace{-\log\sum_jp_{ij}e^{(\cdots)}+e_3'\Phi X_t}_{(30)(31)\text{ を代入}}\tag{79}
$$

> （式の意図・補足）(27)(30)(31) を (12) と引くと δ_0 と δ_1'X_t が消え、(34) になる。

**Step 3　レジームなし（式(33)）**〔使う仮定：A7〕

$$
\underbrace{\pi^e_{t,1}}_{\text{インフレ補償}}\qquad=\qquad\underbrace{\mu_\pi-\tfrac12\sigma_\pi^2-\sigma_\pi\lambda_\pi}_{K=1\text{ の対数和}}\qquad+\qquad\underbrace{e_3'\Phi X_t}_{\text{線形部分}}\tag{80}
$$

> （式の意図・補足）K=1 では対数和の log と exp が打ち消し、(34) が (33) になる。

**Step 4　期待インフレとの差（Jensen 項と凸性バイアス）**〔使う仮定：A7〕

$$
\underbrace{E_t\pi_{t+1}-\pi^e_{t,1}(i)}_{\text{差}}\qquad\approx\qquad\underbrace{\tfrac12\sum_jp_{ij}\sigma_\pi^2(j)}_{\text{Jensen 項}}\qquad+\qquad\underbrace{\tfrac12\mathrm{var}_{p_i}\big(\mu_\pi(j)\big)}_{\text{凸性バイアス}}\tag{81}
$$

> （式の意図・補足）(32) と (34) の差を、T4 を (34) の対数和に使って評価した式で、λ_π=0 を使う。推定では1bp未満で、Veronesi–Yared の「凸性バイアス」はこの第2項である。

### A.6 実質期間スプレッド

数値例は、[A.10 の表B](#examples) にある。

**Step 1　2期債の係数（(22)(23) を n=1 に適用）**〔使う仮定：A5, A7〕

$$
\underbrace{\hat A_2(i)}_{\text{定数}}\ =\ \underbrace{-2\delta_0+\gamma_0\sigma_q}_{\text{短期金利と }q}\ +\ \underbrace{\log\sum_jp_{ij}\exp\Big(-\delta_1'\mu(j)+\lambda_f(j)\sigma_f(j)+\tfrac12\delta_1'\Sigma(j)\Sigma(j)'\delta_1\Big)}_{\text{レジームの混合}}\tag{82}
$$

> （式の意図・補足）Â_1=−δ_0, B̂_1=−δ_1' を (22) に入れた。λ_π=0 で δ_πσ_πλ_π の項が消える。B̂_2=−δ_1'−δ_1'Φ+σ_qγ_1e_1' である。

**Step 2　2期の実質利回り**

$$
\underbrace{\hat y^2_t(i)}_{\text{実質2期利回り}}\qquad=\qquad\underbrace{-\tfrac12\big(\hat A_2(i)+\hat B_2X_t\big)}_{(21)}\qquad=\qquad\underbrace{\delta_0+\tfrac12\delta_1'(I+\Phi)X_t-\tfrac12\sigma_q\gamma_1q_t-\tfrac12\gamma_0\sigma_q}_{X_t\text{ の項と定数}}\ \underbrace{-\tfrac12\log\sum_j(\cdots)}_{\text{混合}}\tag{83}
$$

> （式の意図・補足）(82) と B̂_2 を (21) に代入する。次の Step で r̂_t を引く。

**Step 3　r̂_t を引く（式(37)）**〔使う仮定：A7〕

$$
\underbrace{\hat y^2_t(i)-\hat r_t}_{\text{スプレッド}}\qquad=\qquad\underbrace{\tfrac12\big(E_t(\hat r_{t+1}\mid i)-\hat r_t\big)}_{\delta_1'(\Phi-I)X_t\text{ と }\delta_1'E\mu}\qquad\underbrace{-\tfrac12(\gamma_0\sigma_q+\gamma_1\sigma_qq_t)}_{q\text{ の項}}\qquad\underbrace{-\tfrac12\log\sum_j(\cdots)^{\ast}}_{E\mu\text{ を括り出した混合}}\tag{84}
$$

> （式の意図・補足）r̂_t=δ_0+δ_1'X_t を引くと δ_0 が消え、E_t(r̂_{t+1}|i)−r̂_t=δ_1'E[μ(s_{t+1})|i]+δ_1'(Φ−I)X_t を作るために −½δ_1'E[μ|i] を対数和の中に入れる。これが (37) で、対数和の中が −δ_1'(μ(j)−E[μ])+½δ_1'ΣΣ'δ_1+λ_f(j)σ_f(j) になる。

**Step 4　K=1 での特殊化（式(35)(36)）**〔使う仮定：A7〕

$$
\underbrace{\hat y^2_t-\hat r_t}_{\text{スプレッド}}\qquad=\qquad\underbrace{\tfrac12(E_t\hat r_{t+1}-\hat r_t)}_{\text{期待仮説}}\qquad\underbrace{-\tfrac14\delta_1'\Sigma\Sigma'\delta_1}_{\text{Jensen 項}}\qquad\underbrace{-\tfrac12(\gamma_0\sigma_q+\gamma_1\sigma_qq_t+\lambda_f\sigma_f)}_{\tfrac12\mathrm{cov}_t(\hat m,\hat r)}\tag{85}
$$

> （式の意図・補足）K=1 では対数和が消え、var_t(r̂_{t+1})=δ_1'ΣΣ'δ_1 で (35) になり、最後の項が (36) の共分散の半分である。

**確認**

(84) の3項の和が、(21) から直接作った ŷ²−r̂ と一致することを数値で確かめる（表B）。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | A.3 の Â_2, B̂_2 と (12) |
| 使う道具 | T1, T2 |

### A.7 インフレリスクプレミアム

数値例は、[A.10 の表B](#examples) にある。以下で c=δ_1+Φ'e_3+e_3、ℓ_j=log Σ_kp_{jk}exp(−μ_π(k)+σ_π²(k)/2) と置く。

**Step 1　名目2期債の係数（(28)(29) を n=1 に適用）**〔使う仮定：A6, A7〕

$$
\underbrace{A_2(i)}_{\text{定数}}\ =\ \underbrace{-2\delta_0+(1+\Phi_{\pi q})\sigma_q\gamma_0}_{\text{短期金利と }q}\ +\ \underbrace{\log\sum_jp_{ij}\exp\Big(\ell_j-c'\mu(j)+(1+\Phi_{\pi f})\sigma_f(j)\lambda_f(j)+\tfrac12c'\Sigma(j)\Sigma(j)'c\Big)}_{\Lambda_N\text{（名目の混合）}}\tag{86}
$$

> （式の意図・補足）A_1(j)=−δ_0+ℓ_j と B_1−e_3'=−c' を (28) に入れた。B_2=−δ_1'−c'Φ+(1+Φ_{πq})σ_qγ_1e_1' である。

**Step 2　名目と実質の差**

$$
\underbrace{y^2_t-\hat y^2_t}_{\text{インフレ補償}}\ =\ \underbrace{-\tfrac12\Phi_{\pi q}\sigma_q(\gamma_0+\gamma_1q_t)}_{q\text{ の項}}\ \underbrace{-\tfrac12(\Lambda_N-\Lambda_R)}_{\text{レジームの混合の差}}\ +\ \underbrace{\tfrac12e_3'(\Phi^2+\Phi)X_t}_{X_t\text{ の項}}\tag{87}
$$

> （式の意図・補足）(86) と (82) の差である。Λ_R は (82) の対数和で、c−δ_1=Φ'e_3+e_3 を使うと X_t の項が e_3'(Φ²+Φ)X_t/2 になる。

**Step 3　2期の期待インフレ（式(2)）**〔使う仮定：A2, A3〕

$$
\underbrace{E_t(\pi_{t+2,2})}_{\text{期待インフレ}}\ =\ \tfrac12\Big[\underbrace{e_3'\bar\mu_i+e_3'(P^2\mu)_i}_{\text{ドリフトの混合}}\ +\ \underbrace{e_3'\Phi\bar\mu_i}_{\text{持ち越し}}\ +\ \underbrace{e_3'(\Phi+\Phi^2)X_t}_{X_t\text{ の項}}\Big]\tag{88}
$$

> （式の意図・補足）μ̄_i=Σ_jp_{ij}μ(j)、(P²μ)_i=Σ_jp_{ij}Σ_kp_{jk}μ(k) で、E_tX_{t+2}=(P²μ)_i+Φ(μ̄_i+ΦX_t) による。

**Step 4　厳密な式（X_t の項が相殺）**

$$
\underbrace{\phi_{t,2}(i)}_{\text{プレミアム}}\ =\ \underbrace{-\tfrac12\Phi_{\pi q}\sigma_q(\gamma_0+\gamma_1q_t)}_{q\text{ の項}}\ \underbrace{-\tfrac12(\Lambda_N-\Lambda_R)}_{\text{混合の差}}\ \underbrace{-\tfrac12\big[e_3'\bar\mu_i+e_3'(P^2\mu)_i+e_3'\Phi\bar\mu_i\big]}_{\text{期待インフレのドリフト部分}}\tag{89}
$$

> （式の意図・補足）(87) から (88) を引くと、X_t の項が相殺し、q の項だけが残る。この式は項をまったく落としておらず、(22)(28) の再帰と同じ値になる。

**Step 5　累積量展開（T4）で共分散の形にする**〔使う仮定：A3〕

$$
\underbrace{-\tfrac12(\Lambda_N-\Lambda_R)-\tfrac12[\cdots]}_{(89)\text{ の残り}}\ =\ \underbrace{-\tfrac12\mathrm{Cov}_{p_i}(a,b)}_{\text{共分散項}}\ \underbrace{-\tfrac12\big[\delta_\pi(1+\Phi_{\pi\pi})\textstyle\sum_jp_{ij}\sigma_\pi^2+\Phi_{\pi f}\sum_jp_{ij}(\sigma_f^2+\lambda_f\sigma_f)+\Phi_{\pi q}\sigma_q^2\big]}_{\text{(40) の項}}\ +\ \underbrace{J_i}_{\text{Jensen・凸性項}}\tag{90}
$$

> （式の意図・補足）T4 を Λ_N と Λ_R に使うと、1次の項は (e_3'μ̄_i などの項と) 打ち消し、2次の項から共分散と、c と δ_1 の差が作る (40) の各項が出る。J_i には ½(c_m−δ_m)² σ_m² の形の Jensen 項、ℓ_j の ½σ_π² と凸性、レジーム分散の項が入る。a_j は導出では μ_f(j)+δ_πμ_π(j)−λ_f(j)σ_f(j) に近く、原論文の ½λ_f(j)² と違うが、共分散への寄与は小さい（本記事による補足）。

**Step 6　Jensen・凸性項を落とす（式(40)）**

$$
\underbrace{\phi_{t,2}(i)}_{\text{(40)}}\ \approx\ \underbrace{-\tfrac12\{\cdots\}}_{(90)\text{ から }J_i\text{ を落とす}}\tag{91}
$$

> （式の意図・補足）原論文は Jensen の項を無視する。落とした J_i が 1bp 未満であることを、数値で確かめる（表B）。

**Step 7　レジームなしの厳密式（K=1）**〔使う仮定：A7〕

$$
\underbrace{\phi_{t,2}}_{\text{厳密値}}\ =\ \underbrace{(39)}_{\text{原論文の式}}\ \underbrace{-\tfrac14\big[\sigma_\pi^2+\Phi_{\pi q}^2\sigma_q^2+\Phi_{\pi f}^2\sigma_f^2+(1+\Phi_{\pi\pi})^2\sigma_\pi^2\big]}_{\text{Jensen 項}}\tag{92}
$$

> （式の意図・補足）K=1 では対数和の記号が消え、(89) の残りが (39) と Jensen 項に正確に分かれる。落とした項が σ² の 2 次で小さい理由を示す。

**Step 8　共分散の形（式(38)）**

$$
\underbrace{\phi_{t,2}}_{\text{プレミアム}}\ =\ \tfrac12\Big[\underbrace{\mathrm{cov}_t(m_{t+1},y^1_{t+1})}_{\text{名目}}-\underbrace{\mathrm{cov}_t(\hat m_{t+1},\hat r_{t+1})}_{\text{実質}}\Big]-\underbrace{\tfrac14\big[\mathrm{var}_t(y^1_{t+1})-\mathrm{var}_t(\hat r_{t+1})\big]}_{\text{Jensen 項の差}}\\tag{93}
$$

> （式の意図・補足）(35) を名目カーネル m と名目 1 期利回り y¹ に当てはめ、実質の (35) との差をとる。y¹_{t+1}=r̂_{t+1}+E_{t+1}π_{t+2}+定数 を使い、共分散を展開すると (38) の4成分が現れる（分散の差の −½cov(r̂,Eπ) が (38) の第1項、−cov(π,r̂) が第2項、カーネルの項が第3・第4項）。

**確認**

(38) の4成分の和が (39) と一致することを数値で確かめる（表B）。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | A.3・A.4 の係数、(2)、(12)、(16) |
| 使う道具 | T1, T2, T4 |

### A.8 観測方程式

数値例は、[A.10 の表B](#examples) にある。

**Step 1　代入**〔使う仮定：A9〕

$$
\underbrace{Z_t}_{\text{観測}}\ =\ \underbrace{\mathbf A_1(s_t)}_{\text{定数}}\ +\ \underbrace{\mathbf B_1\big(\mu(s_t)+\Phi X_{t-1}+\Sigma(s_t)\varepsilon_t\big)}_{(41)\text{ に (3) を代入}}\ ,\qquad X_{t-1}=\mathbf B_1^{-1}(Z_{t-1}-\mathbf A_1(s_{t-1}))\tag{94}
$$

> （式の意図・補足）(41) に (3) を入れ、X_{t−1} に (42) を入れる。B_1 が正則（誤差なしの利回りの数が潜在因子の数と同じ）であることを使う。

**Step 2　係数の読み取り**

$$
\underbrace{Z_t}_{\text{観測}}\ =\ \underbrace{\mathbf A_1(s_t)+\mathbf B_1\mu(s_t)-\mathbf B_1\Phi\mathbf B_1^{-1}\mathbf A_1(s_{t-1})}_{c(s_t,s_{t-1})}\ +\ \underbrace{\mathbf B_1\Phi\mathbf B_1^{-1}Z_{t-1}}_{\Psi Z_{t-1}}\ +\ \underbrace{\mathbf B_1\Sigma(s_t)\varepsilon_t}_{\Omega(s_t)\varepsilon_t}\tag{95}
$$

> （式の意図・補足）(94) を整理すると (43)〜(46) の c, Ψ, Ω が読み取れる。c が前期のレジームにも依存するので、尤度では $$s^{\ast}_t=(s_t,s_{t-1})$$ を状態にする。

**確認**

X_{t+1} から直接作った Z_{t+1} と (43) の値が一致することを数値で確かめる（表B）。

### A.9 定常モーメント

数値例は、[A.10 の表B](#examples) にある。

**Step 1　後ろ向き確率（T5）**

$$
\underbrace{E(X_{t+1}\mid s_{t+1}=i)}_{\text{条件付き平均}}\ =\ \underbrace{\mu(i)}_{\text{ドリフト}}\ +\ \underbrace{\Phi\sum_jE(X_t\mid s_t=j)\,b_{ij}}_{\text{(51) で重み付け}}\tag{96}
$$

> （式の意図・補足）(3) の両辺の期待値を s_{t+1}=i のもとでとる。E(X_t|s_{t+1}=i) にベイズの定理 (51) を使う。定常性で左辺は E(X_t|s_t=i) に等しい。

**Step 2　線形方程式（T6）**

$$
\underbrace{\tilde E}_{\text{平均を並べた行列}}\ =\ \underbrace{\tilde\mu}_{\text{ドリフトの行列}}\ +\ \underbrace{\Phi\tilde EB'}_{\text{持ち越し}}\ \ \Longrightarrow\ \ \mathrm{vec}[\tilde E]=(I-B\otimes\Phi)^{-1}\mathrm{vec}[\tilde\mu]\tag{97}
$$

> （式の意図・補足）(96) を列ごとに並べ、T6 で vec をとると (52) になる。(I−B⊗Φ) が正則であることが、Φ の固有値が 1 未満であることから従う。

**Step 3　無条件平均と二次モーメント**

$$
\underbrace{E(X_{t+1}X_{t+1}'\mid s_{t+1}=i)}_{\text{二次モーメント}}\ =\ \underbrace{G(i)}_{(54)}\ +\ \underbrace{\sum_jb_{ij}\Phi E(X_tX_t'\mid s_t=j)\Phi'}_{\text{持ち越し}}\tag{98}
$$

> （式の意図・補足）(3) の外積の期待値をとり、T6 で (55) にする。無条件平均 (53) は (3) の両辺の期待値から、(56) は全分散の公式から出る。

**確認**

(53) と (52) の加重平均が一致し、(56) の標準偏差が原論文の表4と近いことを、表B で確かめる。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | Φ, μ(i), Σ(i), Π（安定確率 π_i） |
| 使う道具 | T2, T5, T6 |


### A.10 共通基準設例と全数式の具体的計算 {#examples}

以下の基準設例値を用いて、全数式の具体的計算を行う。パラメータは原論文の表3（ベンチマーク・モデル IV_C）の推定値で、数値は四半期あたりの値（年率は4倍、％表示は400倍）で計算し、Python で求めた。状態 X_t と ε は本記事による仮設である。

| 記号・項目 | 意味 | 基準設例値 |
|---|---|---|
| $$\delta_0,\ \delta_1$$ | 実質短期金利の係数（入力） | $$\delta_0=0.008,\ \delta_1=(1,1,-0.488)'$$ |
| $$\Phi$$ | フィードバック行列（入力） | $$\Phi_{qq}=0.975,\ \Phi_{ff}=0.762,\ \Phi_{\pi q}=0.618,\ \Phi_{\pi f}=0.954,\ \Phi_{\pi\pi}=0.538$$ |
| $$\mu_f(s^f),\ \mu_\pi(s^\pi)$$ | ドリフト（入力） | $$\mu_f=(-0.0001,\ 0.00034),\ \mu_\pi=(0.00473,\ 0.00248)$$ |
| $$\sigma_q,\ \sigma_f(s^f),\ \sigma_\pi(s^\pi)$$ | ボラティリティ（入力） | $$\sigma_q=0.00094,\ \sigma_f=(0.00078,\ 0.00175),\ \sigma_\pi=(0.00498,\ 0.00573)$$ |
| $$\gamma_0,\ \gamma_1,\ \lambda_f(s^\pi),\ \lambda_\pi$$ | リスク価格（入力） | $$\gamma_0=0,\ \gamma_1=-17.1,\ \lambda_f=(-0.613,\ 0.504),\ \lambda_\pi=0$$ |
| $$p^f,\ q^f,\ p^{AA},\ p^{AB},\ p^{BB}$$ | 遷移確率のパラメータ（入力） | $$0.930,\ 0.772,\ 1.000,\ 0.135,\ 0.735$$ |
| $$p^{BA}$$ | 遷移確率のパラメータ（本記事が表3の行列から逆算） | $$p^{BA}\approx0.0714$$ |
| $$s_t,\ X_t$$ | 基準状態（仮設） | $$s_t=1,\ X_t=(0.0010,\ -0.0002,\ 0.0100)'$$ |
| $$\varepsilon_{t+1}$$ | 仮設のショック | $$\varepsilon_{t+1}=(0.5,\ -0.5,\ 1.0)'$$ |
| $$\pi_i$$ | 安定確率（結果） | $$(0.727,\ 0.038,\ 0.197,\ 0.038)$$ |
| $$\hat r_t,\ y^{20}_t,\ \hat y^{20}_t,\ \phi_{t,20}$$ | 基準状態の結果（年率） | $$1.57\%,\ 7.14\%,\ 1.48\%,\ 1.33\%$$ |

（原論文の表3には、p^{AB} が2度印字され、2度目は 0.865=1−p^{AB} と読める。p^{BA} は、第1行の (1−p^f)(1−p^{BA})=0.065 から 0.0714 と逆算した。原論文の表5・6・8との比較では、係数の丸め（δ_0=0.008 など）のため、実質短期金利で約0.03、20期プレミアムで約0.08〜0.09の差が出る。）

**表A：本文の式の計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) 名目利回りの分解 | $$y^{20}=\hat y^{20}+E_t(\pi_{t+20,20})+\phi_{t,20}=1.48+4.34+1.33$$ | $$y^{20}=7.14\%$$ | 3成分の和が名目利回り 7.14% に一致し、φ（残差）が 1.33% の正で、名目が実質と期待インフレの和を上回る形になった。 |
| (2) 期待インフレ率の定義 | $$\tfrac12(E_t\pi_{t+1}+E_t\pi_{t+2})=\tfrac12(4.21+4.30)\%$$ | $$E_t(\pi_{t+2,2})=4.26\%$$ | 2期先までの平均が 4.26% となり、各期の期待値の単純平均という定義どおりに計算できた。 |
| (3) 状態変数の動学 | $$X_{t+1}=\mu(1)+\Phi X_t+\Sigma(1)\varepsilon_{t+1}$$ | $$X_{t+1}=(0.001445,\ -0.000642,\ 0.015517)'$$ | 仮設の ε=(0.5,−0.5,1.0) のもとで π が 0.0100 から 0.015517 に動き、ドリフト・持続・ショックの3要素の和として次期の状態が決まった。 |
| (4) ドリフトベクトル | $$\mu(1)=(0,\ \mu_f(1),\ \mu_\pi(1))'=(0,\ -0.0001,\ 0.00473)'$$ | $$\mu(1)=(0,-0.0001,0.00473)'$$ | π のドリフトが 0.00473（年率 1.89%）と、高インフレ側のレジーム1の値になっている。 |
| (5) フィードバック行列 Φ | $$\Phi X_t=(0.000975,\ -0.000152,\ 0.005807)'$$ | $$(\Phi X_t)_\pi=0.005807$$ | π の次期への持ち越しが π 自身・q・f の寄与の和 0.005807 で、Φ の第3行が三因子すべてに依存する形になっている。 |
| (6) 共分散行列 Σ(s) | $$\Sigma(1)=\mathrm{diag}(0.00094,\ 0.00078,\ 0.00498)$$ | $$\Sigma(1)\Sigma(1)'=\mathrm{diag}(8.84\times10^{-7},\ 6.08\times10^{-7},\ 2.48\times10^{-5})$$ | π のショック分散が q・f より1〜2桁大きく、インフレが最も変動の大きい因子であるという位置づけが数値に出た。 |
| (7) 遷移確率の定義 | $$\sum_j p_{1j}=0.930+0+0.065+0.005$$ | $$1.000$$ | 第1行の和が 1 になり、p_{ij} が確率分布を成す条件を満たした。 |
| (8) ケースCの条件付き遷移確率 | $$\Pr(s^f_{t+1}=2,s^\pi_{t+1}=2\mid 2,1)=p^{BA}q^f=0.0714\times0.772$$ | $$0.0551$$ | 積の形で計算した 0.0551 が、(9) の行列の (3,4) 成分（原論文の印字 0.056）とほぼ一致した。 |
| (9) 遷移確率行列 Π | $$\max_{ij}\lvert\Pi_{ij}-\Pi^{\text{printed}}_{ij}\rvert=0.0009,\ \ \textstyle\sum_j\Pi_{1j}=1$$ | $$\pi=(0.727,0.038,0.197,0.038)$$ | 再構成した行列は印字値と最大 0.001 以内で一致し、安定確率も原論文の (0.725, 0.039, 0.197, 0.038) とほぼ同じになった。 |
| (10) ケースA（独立レジーム） | — | 対象外 | 原論文が p^π, q^π の推定値を示さないため計算できない。 |
| (11) ケースB | — | 対象外 | 原論文がケースBの推定値を示さないため計算できない。 |
| (12) 実質短期金利 | $$\hat r_t=0.008+0.0010-0.0002-0.488\times0.0100$$ | $$\hat r_t=0.00392\ (1.57\%/年)$$ | π が 0.01 のとき δππ=−0.00488 が実質金利を押し下げ、負の δπ の効果が出た。 |
| (13) 共分散（実質金利と非期待インフレ） | $$\delta_\pi\sigma_\pi^2=-0.488\times0.00498^2$$ | $$-1.21\times10^{-5}$$ | 共分散が負で、δπ<0 が実質金利と予期せぬインフレの負の関係を生むという式の意図どおり。 |
| (14) 共分散（実質金利と期待インフレ、レジームなし） | $$5.46\times10^{-7}+5.80\times10^{-7}-6.51\times10^{-6}$$ | $$-5.38\times10^{-6}$$ | δπΦππσπ² の負の項が正の2項を上回り合計が負になった（符号がパラメータ依存という注意の例）。 |
| (15) 共分散（K=2レジーム） | — | 対象外 | K=2 の推定値が原論文にない。仮設の2レジームでの検算は表Bの A.2 Step 4 にある。 |
| (16) 実質カーネル | $$\hat m_{t+1}=-0.00392-\tfrac12(0.376061)-(0.29795)$$ | $$\hat m_{t+1}=-0.48990$$ | 価格リスク項 λ'ε=0.2979 が f の負の価格リスクで主に決まり、カーネルの対数値が下がる向きに働いた。 |
| (17) 価格リスクベクトル | $$\lambda_t(1)=(\gamma_t,\ \lambda_f(1),\ 0)'$$ | $$(-0.0171,\ -0.613,\ 0)'$$ | q の価格リスクが γ_t=−0.0171、f が −0.613 で、π の価格リスクは 0 に置かれている（識別制約）。 |
| (18) γ_t | $$\gamma_t=0+(-17.1)(0.0010)$$ | $$-0.0171$$ | q が高いほど γ_t が負に大きくなる（γ1<0）という符号どおり。 |
| (19) 名目カーネル | $$m_{t+1}=-0.48990-0.015517$$ | $$m_{t+1}=-0.50542$$ | インフレ π_{t+1} が高いほど名目カーネルが下がり、物価上昇が名目の価値を減らす向きに働いた。 |
| (20) 実質債券価格（n=20） | $$\exp(-0.07697+0.00297)$$ | $$\hat P^{20}_t=0.92867$$ | 価格が 1 未満で、割引債として自然な水準になった。 |
| (21) 実質利回り（n=20） | $$-\tfrac1{20}(-0.07697+0.00297)\times400$$ | $$\hat y^{20}_t=1.48\%$$ | 20四半期の実質利回りが 1.5% 前後で、論文が報告する平坦な実質曲線（約1.3%）と同じ水準になった。 |
| (22) 実質 A の再帰（n=1→2） | $$\hat A_2(1)=-0.008+\log\sum_jp_{1j}e^{(\cdots)_j}$$ | $$\hat A_2(1)=-0.014134$$ | 再帰が Â_1=−0.008 から Â_2 を与え、直接計算した2期債価格と一致した（表Bの A.3）。 |
| (23) 実質 B の再帰（n=1→2） | $$\hat B_2=-\delta_1'+\hat B_1\Phi-\hat B_{1q}\sigma_q\gamma_1e_1'$$ | $$\hat B_2=(-1.6895,\ -1.2964,\ 0.7505)$$ | B̂_2 の第1成分 -1.689 が q 項を含み、q の上昇が実質利回りを引き上げる（−B̂/n>0）向きになった。 |
| (24) Â_1 | $$\hat A_1(i)=-\delta_0$$ | $$-0.008$$ | 全レジームで同じ値 −0.008 になり、1期債では A が切片のみで決まる。 |
| (25) B̂_1 | $$\hat B_1=-\delta_1'$$ | $$(-1,\ -1,\ 0.488)$$ | 1期債の係数が −δ1' そのもので、実質短期金利に一致する。 |
| (26) 名目債券価格（n=20） | $$\exp(-0.32690-0.03023)$$ | $$P^{20}_t=0.69968$$ | 名目価格が実質価格 0.9287 より低く、インフレ補償が名目債の価格を下げる。 |
| (27) 名目利回り（n=20） | $$-\tfrac1{20}(-0.32690-0.03023)\times400$$ | $$y^{20}_t=7.14\%$$ | 名目利回り 7.14% が実質 1.48% を上回り、差が正のインフレ補償になった。 |
| (28) 名目 A の再帰（n=1→2） | $$A_2(1)=-0.008+\log\sum_jp_{1j}e^{(\cdots)_j}$$ | $$A_2(1)=-0.026490$$ | 直接計算した名目2期債価格と一致した（表Bの A.4）。 |
| (29) 名目 B の再帰（n=1→2） | $$B_2=-\delta_1'+(B_1-e_3')\Phi-B_{1q}\sigma_q\gamma_1e_1'$$ | $$B_2=(-3.2525,\ -3.4906,\ -0.0769)$$ | π の係数が小さな負値で、インフレ上昇が名目債価格を下げる向きが残った。 |
| (30) A_1(i) | $$-0.008+\log\sum_jp_{1j}e^{-\mu_\pi(j)+\sigma_\pi^2(j)/2}$$ | $$A_1(1)=-0.012706$$ | 実質の −0.008 より低く、インフレ補償が1期債価格を下げた。 |
| (31) B_1 | $$B_1=-(\delta_1'+e_3'\Phi)$$ | $$(-1.618,\ -1.954,\ -0.050)$$ | 実質の B̂_1 に −e3'Φ が加わり、q・f の係数が拡大した。 |
| (32) 1期先の期待インフレ | $$\sum_jp_{1j}\mu_\pi(j)+e_3'\Phi X_t=(0.00472)+(0.00581)$$ | $$E_t(\pi_{t+1}\mid 1)=0.01053\ (4.21\%)$$ | レジーム平均ドリフトと線形部分の和で、年率 4.2% の期待インフレになった。 |
| (33) 1期インフレ補償（レジームなし） | $$\mu_\pi-\tfrac12\sigma_\pi^2+e_3'\Phi X_t=0.00473-0.00001+0.00581$$ | $$\pi^e_{t,1}=0.01052$$ | レジーム1に固定すると 4.21% で、(34) の 4.21% より少し高く、レジーム混合が下げる分が見える。 |
| (34) 1期インフレ補償（レジームあり） | $$-\log\sum_jp_{1j}e^{-\mu_\pi(j)+\sigma_\pi^2(j)/2}+e_3'\Phi X_t$$ | $$\pi^e_{t,1}(1)=0.01051$$ | y^1−r̂=0.01051 と一致し、凸性バイアスと Jensen 項で期待インフレ 0.01053 をやや下回った。 |
| (35) 実質期間スプレッド（レジームなし） | $$\tfrac12(E_t\hat r_{t+1}-\hat r_t)-\tfrac14\mathrm{var}_t+\tfrac12\mathrm{cov}_t$$ | $$7.548\times10^{-5}$$ | EH項・Jensen項・リスク項の和が、1レジーム化したモデルの直接計算値と一致した。 |
| (36) リスクプレミアム項（レジームなし） | $$-\gamma_0\sigma_q-\lambda_f\sigma_f-\gamma_1\sigma_qq_t=0.613\times0.00078+16.07\times0.0010\times0.001$$ | $$\mathrm{cov}_t(\hat m,\hat r)=4.942\times10^{-4}$$ | f の価格リスク −0.613 が正の共分散の主因で、q は小さな寄与にとどまった。 |
| (37) 実質期間スプレッド（レジームあり） | $$\tfrac12(E\hat r-\hat r)-\tfrac12(\gamma_0\sigma_q+\gamma_1\sigma_qq_t)-\tfrac12\log\sum_j(\cdots)$$ | $$\hat y^2-\hat r=0.0001095$$ | 式の3項の和が (21) から直接計算した値 0.0001095 と一致した。 |
| (38) インフレリスクプレミアムの4成分（レジームなし） | $$\tfrac12[(5.38\times10^{-6})+(1.21\times10^{-5})+(4.66\times10^{-4})+0]$$ | $$\phi_{t,2}=9.67\text{ bp}$$ | 4成分の和が (39) の値と一致し、実質金利とインフレの負相関による項と、カーネルの共分散項（f の価格リスク）が主因になった。 |
| (39) インフレリスクプレミアム（レジームなし） | $$-\tfrac12[\delta_\pi\sigma_\pi^2(1+\Phi_{\pi\pi})+\Phi_{\pi q}(\sigma_q^2+\gamma_1\sigma_qq_t)+\Phi_{\pi f}(\sigma_f^2+\lambda_f\sigma_f)]$$ | $$9.67\text{ bp}$$ | 厳密な再帰の値 8.83 bp との差 0.84 bp が、式が無視する Jensen 項の見積り 0.84 bp と一致した。 |
| (40) インフレリスクプレミアム（レジームあり） | $$-\tfrac12\{\text{共分散項}+\delta_\pi(1+\Phi_{\pi\pi})\textstyle\sum_jp_{1j}\sigma_\pi^2(j)+\Phi_{\pi q}(\sigma_q^2+\gamma_1\sigma_qq_t)+\Phi_{\pi f}\sum_jp_{1j}(\sigma_f^2(j)+\lambda_f(j)\sigma_f(j))\}$$ | $$10.25\text{ bp}$$ | 再帰から求めた厳密値 9.43 bp との差が 0.82 bp で、原論文が無視する Jensen・凸性項の大きさ（1bp未満）と整合した。 |
| (41) 観測ベクトル Z_t | $$Z_t=A_1(1)+B_1X_t$$ | $$(y^1,y^{20},\pi)=(5.77\%,\ 7.14\%,\ 4.00\%)$$ | 名目1期・20期利回りとインフレが状態の線形関数として出て、yield 曲線が右上がり（5.77%→7.14%）になった。 |
| (42) 潜在因子の逆算 | $$X_t=B_1^{-1}(Z_t-A_1(s_t))$$ | $$X_t=(0.0010,\ -0.0002,\ 0.0100)'$$ | Z_t から元の仮設状態 (0.0010, −0.0002, 0.0100) が復元でき、q と f が観測から逆算できるという式の意図どおり。 |
| (43) RS-VAR 表現 | $$c+\Psi Z_t+\Omega\varepsilon$$ | $$Z_{t+1}=(0.014565,\ 0.018383,\ 0.015517)'$$ | X から直接作った Z_{t+1}=(0.014565,0.018383,0.015517) と一致した。 |
| (44) 定数項 c | $$c(1,1)=A_1(1)+B_1\mu(1)-B_1\Phi B_1^{-1}A_1(1)$$ | $$c=(-0.001080,\ 0.000098,\ 0.000489)'$$ | π の行の定数が μπ(1) に近い値 0.00049 で、基準レジームの定数項が小さくなっている。 |
| (45) Ψ | $$\Psi=B_1\Phi B_1^{-1}$$ | $$\Psi_{\pi\pi}=0.5128$$ | π の自己回帰係数が Φππ=0.538 でなく 0.513 になり、他の観測値との相関を含む形に変わっている。 |
| (46) Ω(s) | $$\Omega(1)=B_1\Sigma(1)$$ | $$\Omega_{\pi\pi}=0.00498$$ | π のショック標準偏差が σπ(1)=0.00498 のまま残った。 |
| (47) 誤差つき利回り | $$Y_{2t}=A_2(1)+B_2X_t+u_t,\ u_t=0\ (仮設)$$ | $$(y^4,y^{12})=(6.28\%,\ 6.95\%)$$ | 4期・12期の利回りが 1期 5.77% と 20期 7.14% の間に順序よく並び、曲線の整合性（過剰識別）が数値で見られる。 |
| (48) 尤度 | — | 対象外 | 観測データ（CRSP 利回りと CPI）が必要なため、計算しない。 |
| (49) 事前確率の更新 | $$\sum_j\pi_jp_{j1}$$ | $$0.7267=\pi_1$$ | 安定確率を事前に置くと次期の確率が π_1=0.7267 に戻り、定常分布の性質が確認できた。 |
| (50) 事後確率（s_{t-1}=1 既知の仮設） | $$\dfrac{f(Z_t\mid j)\,p_{1j}}{\sum_kf(Z_t\mid k)\,p_{1k}}$$ | $$(0.962,\ 0.000,\ 0.037,\ 0.000)$$ | 観測 Z_{t+1} を見ると、レジーム1の確率が事前 0.930 から 0.962 に上がり、観測がレジーム判定を更新した。 |
| (51) 後ろ向き遷移確率 | $$b_{11}=p_{11}\pi_1/\pi_1$$ | $$b_{11}=0.9300,\ \sum_jb_{1j}=1.0000$$ | 行和が 1 になり、時間反転した遷移確率として正しく規格化された。 |
| (52) 条件付き平均 | $$(I-B\otimes\Phi)^{-1}\mathrm{vec}[\tilde\mu]$$ | $$E(X\mid s=1)=(0.0000,\ -0.000223,\ 0.00994)'$$ | レジーム1の π の平均が 0.00994（年率 3.98%）で、レジーム2 の 0.00620 より高く、高インフレ・低インフレの区別が出た。 |
| (53) 無条件平均 E(X) | $$(I-\Phi)^{-1}\sum_i\pi_i\mu(i)$$ | $$E(\pi)=0.00989\ (3.96\%)$$ | 年率 3.96% で、原論文の期待インフレ（無条件 3.94%）にほぼ一致し、(52) の加重平均とも一致した。 |
| (54) G(i) | $$G(1)=\mu\mu'+\Sigma\Sigma'+\mu E(X_t\mid s_{t+1}{=}1)'\Phi'+\Phi E(\cdot)\mu'$$ | $$G(1)_{\pi\pi}=9.644\times10^{-5}$$ | ショック分散 σπ²=2.48×10⁻⁵ にドリフトとレジーム平均の項が加わり、9.64×10⁻⁵ になった。 |
| (55) 条件付き二次モーメント | $$(I-B\otimes(\Phi\otimes\Phi))^{-1}\mathrm{vec}[\tilde G]$$ | $$E(\pi^2\mid s=1)=1.722\times10^{-4}$$ | 二次モーメントが E(π)²=9.9×10⁻⁵ より大きく、分散が正であることを示す。 |
| (56) 無条件分散 var(X) | $$\sum_i\pi_iE(XX'\mid i)-E(X)E(X)'$$ | $$(\mathrm{sd}_q,\mathrm{sd}_f,\mathrm{sd}_\pi)=(1.69,\ 0.70,\ 3.51)\%$$ | 原論文の表4（1.70, 0.68, 3.50）に近い値になり、π が最も変動する因子という点が再現した。 |
| (57) 利回りの条件付き平均 | $$E(y^{20}\mid s=1)=-(A_{20}(1)+B_{20}E(X\mid 1))/20$$ | $$6.52\%$$ | レジーム1の名目20期利回りが 6.5% で、レジーム2（5.5%）より高く、高インフレ側のほうが高金利になった。 |
| (58) 利回りの無条件平均 | $$\sum_i\pi_iE(y^{20}\mid i)$$ | $$6.53\%$$ | 安定確率による加重平均が 6.53% になり、各レジームの値の間に収まった。 |
| (59) 利回りの無条件分散 | $$\sum_i\pi_i\{B\mathrm{var}(X\mid i)B'+E(Y\mid i)^2\}-E(Y)^2$$ | $$\mathrm{sd}(\hat r)=1.47\%,\ \mathrm{sd}(\hat y^{20})=0.55\%$$ | 実質短期金利と20期実質利回りの標準偏差が 1.46% と 0.55% で、原論文の表6（1.46%, 0.55%）とほぼ一致し、短期は変動が大きく長期は滑らかという帰結を再現した。 |
| (60) 主要式（再掲） | $$y^{20}=7.14,\ \hat y^{20}=1.48,\ \phi_{t,20}=1.33$$ | $$\phi_{t,20}=1.33\%$$ | 基準状態では長期の φ が約 1.3% の正で、名目曲線の上向き勾配をインフレリスクプレミアムが担うという主張と同じ向き。 |

**表B：付録の道具と導出の式の計算**

| 対象 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| T1 ガウス型モーメント母関数（道具の単独例，基準値とは別） | $$a=(0.3,-0.2,0.5)',\ \ e^{a'a/2}=e^{0.19}$$ | $$1.209250\ (数値積分 1.209250)$$ | 数値積分と閉形式が小数6桁で一致し、E[exp(a'ε)]=exp(a'a/2) が成り立った。 |
| T2 レジーム混合（全確率の法則） | $$\sum_jp_{1j}\mu_\pi(j)=0.93(0.00473)+0.065(0.00473)+0.005(0.00248)$$ | $$0.004719$$ | 混合平均が 0.00473 と 0.00248 の間に収まり、レジームを確率で重み付けする操作が数値で確認できた。 |
| T3 アフィン形の係数比較 | $$\log\hat P^2_{direct}\ vs\ \hat A_2(1)+\hat B_2X_t$$ | $$-0.0080589772\ vs\ -0.0080589772$$ | 直接計算の対数価格と、係数を比較して得た再帰の値が10桁一致した（係数比較で十分という道具の意図どおり）。 |
| T4 累積量展開（道具の単独例，基準値とは別） | $$\log\sum_jp_{1j}e^{a_j},\ a=(0.02,-0.01,0.03,0)$$ | $$\text{厳密}=0.0205541,\ \text{2次近似}=0.0205541,\ \text{差}=1.9e-09$$ | 2次近似の誤差が 10⁻⁹ 台と小さく、3次以上の累積量を無視する近似が妥当な大きさだった。 |
| T5 時間反転（後ろ向き確率） | $$\pi_ib_{ij}=\pi_jp_{ji}\ (i=1,j=3)$$ | $$0.044880=0.044880$$ | 両辺が一致し、後ろ向き確率の定義が前向き確率と整合する。 |
| T6 vec とクロネッカー積（道具の単独例，基準値とは別） | $$\mathrm{vec}(AXB)\ vs\ (B'\otimes A)\mathrm{vec}(X)$$ | $$[3.7, -1.75, 1.6, 0.8]\ =\ [3.7, -1.75, 1.6, 0.8]$$ | 2×2 の例で両者が一致した。 |
| T7 ガウス型共分散（道具の単独例，基準値とは別） | $$\mathrm{cov}(a'\varepsilon,b'\varepsilon)=a'b,\ a=(0.3,-0.2,0.5),b=(1,2,-1)$$ | $$a'b=-0.60\ (数値積分 -0.60)$$ | 数値積分と a'b が一致し、共通ショックの内積が共分散になる。 |
| A.2 Step 1（非期待部分） | $$\delta'\Sigma(1)\varepsilon=0.00094(0.5)-0.00078(0.5)-0.488(0.00498)(1.0)$$ | $$-0.002350$$ | 仮設の ε のもとで実質金利の予期せぬ変動が負になり、π ショックが −δπ 方向に効く構造が出た。 |
| A.2 Step 2（式(13)） | $$\text{数値積分}:\ E[(\delta'\Sigma\varepsilon)(e_3'\Sigma\varepsilon)]$$ | $$-1.21\times10^{-5}\ (式(13)=-1.21\times10^{-5})$$ | 数値積分と δπσπ² が一致した。 |
| A.2 Step 3（式(14)） | $$E[(\delta'\Sigma\varepsilon)(e_3'\Phi\Sigma\varepsilon)]$$ | $$-5.38\times10^{-6}\ (式(14)=-5.38\times10^{-6})$$ | 数値積分と3項の和が一致した。 |
| A.2 Step 4（式(15)，仮設の2レジーム：P=[[0.9,0.1],[0.2,0.8]]） | $$\text{全期待値}\ /\ \text{本記事の導出式}\ /\ \text{原論文の式}$$ | $$-5.69\times10^{-6}\ /\ -5.69\times10^{-6}\ /\ -5.44\times10^{-6}$$ | 本記事の導出式は全期待値と一致し、原論文の印字式は約 0.5% ずれた（交差項と E_{t+1}π_{t+2} のレジーム項の扱い。本記事による補足）。 |
| A.2 確認 | $$p_{i1}p_{i2}\to0\ とすると(15)\to(14)$$ | $$-5.38\times10^{-6}$$ | レジーム間の項が消え、式(14)に戻る。 |
| A.3 Step 1（1期債） | $$\hat P^1=\exp(-0.008-\delta_1'X_t)$$ | $$0.996088=e^{-0.00392}$$ | 1期債の価格が e^{-r̂} で、1期の割引率が実質短期金利に一致した。 |
| A.3 Step 2（2期債の条件付き期待値） | $$\sum_jp_{1j}E[\exp(\hat m+\log\hat P^1_{t+1}(j))]\ (数値積分)$$ | $$0.9919734093$$ | 4レジーム×3次元の数値積分で2期債価格を直接求めた。 |
| A.3 Step 3（ε の期待値を T1 で評価） | $$\log\sum_jp_{1j}\exp[\cdots]-\delta_0-\delta_1'X+\hat B_1\Phi X-\hat B_{1q}\sigma_q\gamma_1q$$ | $$-0.0080589772$$ | T1 で ε を消した式が直接計算の対数と一致した。 |
| A.3 Step 4（X_t 項と定数項の分離） | $$\hat B_2=-\delta_1'+\hat B_1\Phi-\hat B_{1q}\sigma_q\gamma_1e_1'$$ | $$(-1.6895,-1.2964,0.7505)$$ | X_t の係数が (22)(23) の再帰として分離でき、q の係数に価格リスク γ1 が入る。 |
| A.3 確認（20期への反復） | $$\textstyle\sum_i\pi_iE(\hat y^{20}\mid i)$$ | $$1.35\%\ (原論文 1.32\%)$$ | 20期まで反復した無条件の実質利回りが原論文の 1.32% に 0.03 の差で一致した（係数の丸めの影響）。 |
| A.4 Step 1（A_1, B_1） | $$A_1(1)=-\delta_0+\log\sum_jp_{1j}e^{-\mu_\pi(j)+\sigma_\pi^2(j)/2}$$ | $$-0.012706=\text{再帰}\ -0.012706$$ | 直接の式と n=0 からの再帰が一致した。 |
| A.4 Step 2（B_n を B_n−e_3' に置換） | $$P^2_{direct}\ (数値積分)\ vs\ \exp(A_2+B_2X_t)$$ | $$0.9706268518\ vs\ 0.9706268518$$ | 名目2期債も直接計算と式が一致した。 |
| A.4 確認（名目期間スプレッド） | $$\textstyle\sum_i\pi_i(y^{20}-y^1)$$ | $$1.30\%\ (原論文 1.21\%)$$ | 名目の無条件スプレッドが正で、原論文の 1.21% と 0.09 の差だった。 |
| A.5 Step 1（式(32)） | $$\sum_jp_{1j}\mu_\pi(j)+e_3'\Phi X_t$$ | $$0.01053$$ | 期待インフレは線形部分とレジーム平均の和。 |
| A.5 Step 2（y^1−r̂） | $$-(A_1+B_1X_t)-\hat r_t$$ | $$0.01051\ (式(34)=0.01051)$$ | (27)(30)(31)(12) から作った値と (34) が一致した。 |
| A.5 Step 3（K=1） | $$\mu_\pi-\sigma_\pi^2/2+e_3'\Phi X_t$$ | $$0.01052$$ | レジーム固定の簡略式が (34) に近い値を出す。 |
| A.5 Step 4（凸性バイアスと Jensen 項） | $$E_t\pi_{t+1}-\pi^e_{t,1}$$ | $$0.50\text{ bp}$$ | 差が 1bp 未満で、原論文の「1bp 未満」と一致した。 |
| A.6 Step 1（Â_2, B̂_2） | $$\hat A_2(1),\ \hat B_2$$ | $$-0.014134,\ (-1.6895,-1.2964,0.7505)$$ | A.3 の再帰結果を再掲した。 |
| A.6 Step 2（ŷ²） | $$-\tfrac12(\hat A_2+\hat B_2X_t)$$ | $$0.0040295$$ | 2期の実質利回りが短期より大きい。 |
| A.6 Step 3（式(37)） | $$\hat y^2-\hat r_t$$ | $$0.0001095\ (式(37)の和と一致)$$ | 差の式 (37) の3項の和と直接の差が一致した。 |
| A.6 Step 4（式(35)） | $$K=1\ に固定$$ | $$7.548\times10^{-5}$$ | 1レジーム化したとき、(35) の右辺と直接計算が一致した。 |
| A.6 確認 | $$\text{EH項},\ \text{リスク項}$$ | $$-1.52\times10^{-4},\ 8.04\times10^{-6}$$ | EH項が主で、q のリスク項は小さい。 |
| A.7 Step 1（名目 A_2, B_2） | $$A_2(1),\ B_2$$ | $$-0.026490,\ (-3.2525,-3.4906,-0.0769)$$ | 名目の係数を再掲した。 |
| A.7 Step 2（y²−ŷ²） | $$-\tfrac12[(A_2-\hat A_2)+(B_2-\hat B_2)X_t]$$ | $$0.0108771$$ | 名目と実質の差が正。 |
| A.7 Step 3（X_t の項の相殺） | $$\tfrac12e_3'(\Phi^2+\Phi)X_t\ \text{と}\ E_t\pi\ \text{の}X_t\text{項}$$ | $$0.0046943=\ 0.0046943$$ | X_t の項が期待インフレの項と相殺し、q の項だけが残った。 |
| A.7 Step 4（Λ_N, Λ_R を含む厳密式） | $$\phi_{t,2}=-\tfrac12\Phi_{\pi q}\sigma_q\gamma_1q_t-\tfrac12(\Lambda_N-\Lambda_R)-\tfrac12[\cdots]$$ | $$9.43\text{ bp}$$ | 再帰の直接計算と一致。 |
| A.7 Step 5（2次の累積量展開） | $$T4\ を\ \Lambda_N,\Lambda_R\ に適用$$ | $$9.42550\text{ bp}$$ | 2次近似が厳密値 9.42549 と 0.00001bp 差で一致した。 |
| A.7 Step 6（Jensen・凸性項を落とす） | $$\text{(40)}$$ | $$10.25\text{ bp}$$ | 落とした項で 0.82 bp ずれ、1bp 未満だった。 |
| A.7 Step 7（K=1 の厳密式） | $$(39)+\text{Jensen}=-\tfrac14[\sigma_\pi^2+\Phi_{\pi q}^2\sigma_q^2+\Phi_{\pi f}^2\sigma_f^2+(1+\Phi_{\pi\pi})^2\sigma_\pi^2]$$ | $$9.67+(-0.84)=8.83\text{ bp}$$ | 厳密な再帰の値 8.83bp と一致した。 |
| A.7 Step 8・確認（式(38)） | $$(18)\ の4成分の和\ vs\ (39)$$ | $$9.67\ vs\ 9.67\text{ bp}$$ | 一致した。 |
| A.8 Step 1（逆算） | $$X_t=B_1^{-1}(Z_t-A_1)$$ | $$(0.0010,-0.0002,0.0100)$$ | 元の状態が復元。 |
| A.8 Step 2（代入） | $$Z_{t+1}=c+\Psi Z_t+\Omega\varepsilon$$ | $$(0.014565,0.018383,0.015517)$$ | Z の直接計算と一致。 |
| A.8 確認 | $$\max\lvert Z_{t+1}^{direct}-Z_{t+1}^{(43)}\rvert$$ | $$0.0e+00$$ | 差は丸め誤差のみ。 |
| A.9 Step 1（後ろ向き確率） | $$\sum_jb_{1j}$$ | $$1.0000$$ | 行和が 1。 |
| A.9 Step 2（固定点） | $$\max\lvert E(X\mid s)-[\mu+\Phi E(X\mid s)B']\rvert$$ | $$1.7e-18$$ | (G-3) の固定点条件を満たす。 |
| A.9 Step 3（無条件平均） | $$(I-\Phi)^{-1}\sum_i\pi_i\mu(i)\ vs\ \sum_i\pi_iE(X\mid i)$$ | $$0.009895=0.009895$$ | 2通りの計算が一致。 |
| A.9 Step 4（二次モーメント） | $$\mathrm{sd}(X)\times400$$ | $$(1.69,0.70,3.51)\ (原論文 1.70, 0.68, 3.50)$$ | 原論文に近い値。 |
| A.9 確認 | $$\mathrm{sd}(\hat y^{20})\times400$$ | $$0.55\%\ (原論文 0.55\%)$$ | 一致。 |

> 設例の読み方：表A・表Bの両辺が一致した式は、(35)(37)(21)(27)、(34) と y¹−r̂、(43)、A.3・A.4 の2期債の価格（数値積分との一致）、(38) と (39)、(52) と (53) の加重平均、T1〜T7 の単独例である。ε と状態 X_t は仮設で、(10)(11)(15)(48) は対象外または仮設の2レジームで検算した。(39)(40) は原論文が無視する Jensen 項の分だけ厳密値と異なる。

### A.11 サージェント12の教訓による総合レビュー {#sargent-review}

（本記事による評価。原論文の主張ではない）

| 教訓 | 判定 | 論文での現れ方（根拠） | 確認すべき点 |
|---|---|---|---|
| L1 実行可能性 | 整合 | カーネルから価格を導き、裁定がない（(16)(20)） | 価格が正のカーネルで支えられるか |
| L2 トレードオフ | 整合 | リスクの負担にプレミアムが対応（(36)(39)） | プレミアムの大きさは λ_f 依存 |
| L3 私的情報 | 該当なし | 代表的な価格づけ（モデルの範囲外） | — |
| L4 誘因への反応 | 緊張 | 政策への反応がレジームの縮約形（A3, (8)） | 行動反応が構造化されていない |
| L5 平等と効率 | 該当なし | 分配を扱わない | — |
| L6 均衡 | 整合 | 脚注3で代表的個人の経済で支えられる（(16)） | 習慣形成を持つ効用の仮定 |
| L7 約束の信憑性 | 緊張 | Volcker 後の信認をレジームの解釈で述べる（A3）（本記事による補足） | レジームが外生で、信認の内生性がない |
| L8 政府・有権者の誘因 | 該当なし | 政府の予算制約を置かない | — |
| L9 世代間の費用移転 | 該当なし | 世代を扱わない | — |
| L10 政府支出の最終負担 | 該当なし | 財政を扱わない | — |
| L11 ただ乗り | 該当なし | 公共財を扱わない | — |
| L12 価格の情報集約 | 整合 | 利回りとインフレから成分を識別（(1)(34)） | 時変プレミアムは q 経由（(36)） |

**総合評価**：整合 4件／緊張 2件／該当なし 6件（合計12件）。結論に最も効くのは L7 と L4 で、レジームが外生であり、政策の信認や行動反応を内生化していないため、レジームの解釈（Taylor ルール）の部分は縮約形にとどまる（4.2 の遷移確率の行に対応）。L12 は、λ_π=0 の仮定のもとで利回りから成分を識別する結論の前提として効く。

### A.12 著者について

**Andrew Ang（アンドリュー・アン）**
- **アカデミックな経歴**: Macquarie University で BEc（Hons）、Stanford University で統計学の修士と財務の博士（1999年）。1999年から Columbia Business School に在籍し、Ann F. Kaplan Professor of Business と財務・経済学部門の長を務めた。その後 BlackRock でファクター投資の部門を率いた。
- **主要な研究分野**: 資産価格、債券・期間構造、資産配分、ファクター投資。
- **評判・学術的貢献**: Harry Markowitz Award（2021年）、Bernstein Fabozzi/Jacobs Levy Award（2020年）、Q-Group の Roger F. Murray Prize の2等（2002・2011・2014年）などを受けた。

**Geert Bekaert（ヘールト・ベカート）**
- **アカデミックな経歴**: Ghent 大学で学び、Northwestern University で博士号（指導教員 Robert J. Hodrick）。Stanford GSB の助教授・准教授（1992〜2000年）を経て、Columbia Business School の教授。Leon G. Cooperman Professor を2019年まで務めた。
- **主要な研究分野**: 国際金融、新興市場、実証資産価格、資産配分。
- **評判・学術的貢献**: NBER の Research Associate、CEPR の Research Fellow。William F. Sharpe Award（2012年、JFQA）を受け、Journal of Banking & Finance の編集長を務めた。Hodrick との教科書 *International Financial Management* がある。

**Min Wei（ミン・ウェイ）**
- **アカデミックな経歴**: 米連邦準備制度理事会（Federal Reserve Board）の金融政策局（Division of Monetary Affairs）に所属し、Senior Associate Director。学位の取得先は今回の調査では確認できなかった。
- **主要な研究分野**: 期間構造、インフレ期待、FRB のバランスシートと長期金利。
- **評判・学術的貢献**: 本論文のほか、同じ著者との Journal of Monetary Economics 論文（2007年）や、FRB の資産保有が長期金利に与える影響に関する研究（*International Journal of Central Banking* 掲載）がある。

---

**© 2007 Andrew Ang, Geert Bekaert, and Min Wei.** 原論文（NBER Working Paper 12930）の著作権は著者にある。本記事は原論文の数理モデルについての解説である。
{% endraw %}
