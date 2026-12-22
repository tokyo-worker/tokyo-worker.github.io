---
layout: post
title: "Kaplan, Nikolakoudis & Violante (2026) \"Price Level and Inflation Dynamics in Heterogeneous Agent Economies\"、Econometrica: 数理モデル"
date: 2026-12-04 00:00:00 +0900
categories: [マクロ経済学, 物価水準の財政理論]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Greg Kaplan, Georgios Nikolakoudis, Giovanni L. Violante"
  year: 2026
  title: "Price Level and Inflation Dynamics in Heterogeneous Agent Economies"
  source: "Econometrica (forthcoming, 2026) / NBER Working Paper No. 31433"
  tag: "財政の持続可能性・公債評価"
---

{% raw %}
# Kaplan, Nikolakoudis & Violante (2026) "Price Level and Inflation Dynamics in Heterogeneous Agent Economies"、Econometrica: 数理モデル
### 異質的家計・不完備市場の下で、恒常的な財政赤字と物価水準・インフレがどう決まるか

---

## 目次

- [0. 論文の紹介](#sec0)
- [1. 数理モデル](#sec1)
  - 1.0 前提 ／ 1.1 家計の問題 ／ 1.2 政府・均衡と物価水準の決定 ／ 1.3 ベンチマーク：効用に債券を入れた経済（BIU）／ 1.4 BIU経済における恒常的赤字 ／ 1.5 異質的家計経済の定常均衡 ／ 1.6 異質的家計経済の動学 ／ 1.7 数値分析用の拡張（借入・長期債）／ 1.8 主要帰結：赤字には上限があり、定常状態は2つ、物価水準は一意に決まらない
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. 対象外の現象](#sec4)（4.1 主張しないこと／4.2 暗黙の仮定／4.4 今後の課題）
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - [A.10 共通基準設例と全数式の具体的計算](#examples)
  - [A.11 サージェント12の教訓による総合レビュー](#sargent-review)

---

## 0. 論文の紹介 {#sec0}

**書誌**：Greg Kaplan, Georgios Nikolakoudis & Giovanni L. Violante, "Price Level and Inflation Dynamics in Heterogeneous Agent Economies," *Econometrica*, 掲載予定（forthcoming, 2026）。本記事が依拠したのは、添付の2026年8月29日付原稿（初版2023年4月、NBER Working Paper 31433 は2023年7月版）。巻号・ページは確認できなかった。

**論文リンク**：
- 無料で全文を読める版：[NBER Working Paper 31433（2023年7月版のPDF）](https://nber.org/system/files/working_papers/w31433/w31433.pdf)。NBER公式の公開版だが、本記事が依拠する2026年原稿とは版が異なり、内容（特に付録）に差がありうる。
- 公式版：掲載予定の確認ページ（[Violante氏の業績ページ](https://violante.economics.princeton.edu/publications/price-level-and-inflation-dynamics-heterogeneous-agent-economies)）。DOIは確認できなかった。

**論文の内容**：価格が伸縮的で、名目政府債を家計が保有し、家計が固有の所得リスクを自己保険する（Bewley型）経済で、物価水準とインフレの決まり方を分析する。代表的個人経済では不可能な恒常的な基礎的赤字（$$r\lt g$$）が、赤字が大きすぎなければ均衡として存在し、その上限は税・移転制度が再分配的なほど低いことを示す。一定の赤字の下では定常状態が通常2つあり、物価水準は一意に決まらないが、財政ルールや長期インフレ期待の固定で一意性を回復できる。校正した米国経済で、ヘリコプターマネーや恒常的赤字拡大に対する物価水準の跳ねが、再分配と予備的貯蓄により代表的個人より大きいことを示す。

**本記事の位置づけ**：この記事は、この論文の背景にある数理モデルについての記事です。家計の問題、政府予算制約、均衡の定義、BIU経済（解析可能なベンチマーク）、定常均衡と局所動学、数値分析で使う拡張（借入・長期債）までの式と仮定を扱い、校正・数値実験の結果は主要な帰結の確認に必要な数値に限る。なお、付録の拡張（内生労働供給・拡散過程、他の財政ルールD.2〜D.4、指数連動債）は対象外とした。

**読解の手がかり（5C）**：

- **Category**：理論モデル（質的結果）に数値実験を添えた、物価水準の財政理論（FTPL）の異質的家計への拡張。
- **Context**：Leeper (1991) 以来の財政理論と、Bewley (1986)・Aiyagari (1994) 型の不完備市場モデル、Achdou et al. (2022) の連続時間手法の上に立つ（5章）。
- **Correctness（鍵となる仮定）**：A6（時間不変の基礎的収支を置く非リカード的な財政）、A8（家計の資産需要 $$a(r)$$ が連続・微分可能・狭義増加）、A9（局所安定性判定で分布からの反作用を無視する近似）。A6 を外すと物価水準の決定根拠が、A8 を外すと定常状態の数と安定性が、A9 を外すと鞍点安定性の議論が変わる。
- **Contributions**：Bewley経済で、恒常的赤字・$$r\lt g$$ の下での最大赤字、定常状態の複数性、再分配と予備的貯蓄による物価水準の増幅を示した点。
- **Clarity**：実質利子率 $$r$$ が成長調整済み（$$i-\pi-g$$）である点、資産分布を「シェア」と「実質債務水準」に分けて状態変数にする点、BIU経済の $$a(r)$$ と $$a_{\text{BIU}}(r)$$ の違い。

**式番号の対応**（本記事 → 原論文。「A-」は原論文付録）：

| 本記事 | 原論文 | 本記事 | 原論文 | 本記事 | 原論文 |
|---|---|---|---|---|---|
| 1 | (1) | 11 | (8) | 31 | (22) |
| 2 | (2) | 13 | (9) | 32 | (23) |
| 3 | (3) | 14 | (10) | 33 | (24) |
| 4 | (4) | 15 | (11) | 38 | (25) |
| 5, 6 | (5) | 16 | (12) | 40 | (26) |
| 8 | (6) | 17 | (13) | 41 | (27) |
| 9 | (7) | 18 | (14) | 46 | (28) |
| 19 | (15) | 20 | (16) | 47 | (29) |
| 21 | (17) | 22 | (18) | 48, 49 | (30), (31) |
| 23 | (19) | 24 | (21) | 50, 51 | (32), (33) |
| 52 | (34) | 53 | (35) | 54 | (F1) |
| 55 | (F2) | 56 | (F3) | 57 | (F4) |
| 58 | (F6) | | | | |

上表にない式は、本記事で補った定義・恒等式・付録の導出（原論文の付録式 (A5)〜(E36) などに対応。各Stepに記す）。

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間**

連続時間 $$t\ge 0$$。家計の連続体 $$j\in[0,1]$$、財政当局、金融当局。実物は禀賦経済（産出 $$y_t$$ は外生）で、物価は伸縮的。

**A1 個人リスクのみ（大数の法則）**

禀賦シェア $$z_{jt}>0$$ は家計間で独立で、集計の不確実性はない。外すと集計リスクが入り、均衡は定常でも決定論的でもなくなる。

**A2 外生成長とポアソン所得過程**

産出は一定率 $$g\ge 0$$ で成長し、$$z_{jt}$$ は $$N_z$$ 状態のポアソン過程（切替強度 $$\lambda_{z,z'}$$）。拡散過程への置換は原論文付録H（対象外）。

**A3 名目債のみ・借入不可（基本モデル）**

家計は名目短期債のみを持ち、$$A_{jt}\ge 0$$。借入は1.7で緩める。政府は借りられるが貸せない：$$B_t\ge 0$$。

**A4 選好と完全予見**

CRRA、$$\gamma>0$$、$$\tilde\rho>0$$、成長調整済み割引率 $$\rho>0$$。家計は集計変数の経路を所与として最適化（完全予見）。

**A5 価格伸縮・初期ジャンプ**

$$P_t$$ は $$t>0$$ で連続微分可能、$$P_0$$ は跳びうる。ここで物価水準の決定が問題になる。

**A6 時間不変の財政（非リカード的）**

税・移転関数 $$\tau^{\ast}$$ と政府支出比率 $$x^{\ast}$$ が一定で、基礎的収支比率 $$s^{\ast}$$ も一定。「債務の増え方が家計の横断性条件を破る」ことで物価水準を一意にする能動的ルール（Leeper の呼称）。$$\tau(z)\lt z$$。

**A7 金融政策は名目利子率の設定**

$$i_t=i^{\ast}$$（ペッグ）が基本。名目利子率の経路はインフレ経路を決めるが実質変数を変えない。

**A8 定常資産需要の正則性**

定常分布が一意に存在し、$$a(r)$$ が連続・微分可能・狭義増加で $$\lim_{r\to\rho}a(r)=\infty$$。十分条件は $$\gamma\le1$$ と借入制約 $$a\ge0$$（Achdou et al.）。外すと定常状態の数が変わる。

**A9 局所動学の近似（本記事の整理）**

安定性判定では、ヤコビ行列の左下要素（実質債務の動きの、資産シェア分布への依存）を無視する。原論文の明示的な近似（数値的に確認と述べる）。

**A10 BIU経済の正則条件**

$$\xi$$ は2回微分可能、狭義増加・狭義凹、$$a$$ が大きいとき $$|\xi(a)|\le Ca^{\epsilon}$$（$$C>0,\ \epsilon\in(0,1)$$）、$$\xi'(0)>\rho$$ かつ有限。

### 1.1 家計の問題

**禀賦シェアの規格化**

$$
\underbrace{\int_{j\in[0,1]}z_{jt}\,dj}_{\text{シェア総和}}\qquad=\qquad\underbrace{1}_{\text{全産出}}\tag{1}
$$

> （式の意図・補足）個人シェアの総和が産出全体に一致するという規格化で、A1 の大数の法則の内容そのもの。原論文の (1)。以降の集計式（税収、市場清算）の基準になる。

**家計の目的関数**

$$
\underbrace{\mathbb{E}_0\int_0^{\infty}e^{-\tilde\rho t}\frac{\tilde c_{jt}^{1-\gamma}}{1-\gamma}dt}_{\text{期待割引効用}}\tag{2}
$$

> （式の意図・補足）家計が最大化する、CRRA効用の期待割引和。原論文の (2)。$$\gamma=1$$ のときは対数効用 $$\log c$$ の極限。期待は固有の所得過程 $$z_{jt}$$ についてとる。

**名目予算制約**

$$
\underbrace{dA_{jt}}_{\text{名目資産の変化}}\qquad=\qquad\underbrace{\bigl[i_tA_{jt}}_{\text{利子収入}}\qquad+\qquad\underbrace{(z_{jt}-\tau_t(z_{jt}))P_ty_t}_{\text{税引後所得}}\qquad-\qquad\underbrace{P_t\tilde c_{jt}\bigr]dt}_{\text{消費支出}}\tag{3}
$$

> （式の意図・補足）名目債（価値尺度）の蓄積式。原論文の (3)。税・移転関数 $$\tau_t(z)$$ は禀賦シェア $$z$$ の関数にして、非線形でも均衡成長経路と整合させる。$$\tau_t(z)\lt z$$ は税引後所得が正であることを保証する。

**インフレ率の定義**

$$
\underbrace{\frac{dP_t}{P_t}}_{\text{物価上昇率}}\qquad=\qquad\underbrace{\pi_t\,dt}_{\text{インフレ}}\tag{4}
$$

> （式の意図・補足）$$t>0$$ で $$P_t$$ が連続微分可能な完全予見解を考えるための定義。原論文の (4)。$$P_0$$ の水準は制約されず、予期しないショックで跳びうる。

**実質資産の定義（トレンド除去）**

$$
\underbrace{a_{jt}}_{\text{実質資産}}\qquad=\qquad\underbrace{\frac{A_{jt}}{P_te^{gt}}}_{\text{名目/物価・成長}}\tag{5}
$$

> （式の意図・補足）$$y_0=1$$ と基準化したうえで、名目資産を物価と成長トレンドで割る。原論文の (5) の前半。均衡で定常状態を持てる変数に直す。

**実質消費の定義（トレンド除去）**

$$
\underbrace{c_{jt}}_{\text{実質消費}}\qquad=\qquad\underbrace{\frac{\tilde c_{jt}}{e^{gt}}}_{\text{成長除去}}\tag{6}
$$

> （式の意図・補足）消費フローを成長トレンドで割る。原論文の (5) の後半。

**成長調整済み実質利子率**

$$
\underbrace{r_t}_{\text{実質利子率}}\qquad=\qquad\underbrace{i_t}_{\text{名目利子率}}\qquad-\qquad\underbrace{\pi_t}_{\text{インフレ}}\qquad-\qquad\underbrace{g}_{\text{成長率}}\tag{7}
$$

> （式の意図・補足）本文中の定義。$$r_t\lt0$$ は「国債の実質収益率が成長率を下回る」（$$r\lt g$$）という条件に当たり、本モデルの恒常的赤字はこの領域で成立する。以降「実質利子率」はこの $$r_t$$ を指す。

**トレンド除去した実質予算制約**

$$
\underbrace{da_{jt}}_{\text{実質資産の変化}}\qquad=\qquad\underbrace{\bigl[r_ta_{jt}}_{\text{利子収入}}\qquad+\qquad\underbrace{z_{jt}-\tau_t(z_{jt})}_{\text{税引後所得}}\qquad-\qquad\underbrace{c_{jt}\bigr]dt}_{\text{消費}}\tag{8}
$$

> （式の意図・補足）式 (3) に (5)、(6)、(4)、(7) を代入して得る（付録A.5 Step 1）。原論文の (6)。$$t=0$$ では $$a_{j0}=A_{j0}/P_0$$ で、$$P_0$$ が内生のため初期実質資産も内生。

**資産シェア**

$$
\underbrace{\int_{j\in[0,1]}\omega_{jt}\,dj}_{\text{シェア総和}}\qquad=\qquad\underbrace{1}_{\text{全資産}}\qquad\text{ただし}\ \omega_{jt}=\frac{A_{jt}}{A_t}=\frac{a_{jt}}{a_t}\tag{9}
$$

> （式の意図・補足）家計 $$j$$ の総資産に占めるシェア。原論文の (7)。物価水準の跳びは $$a_{jt}$$ を全家計で同じ比率だけ動かし、シェア $$\omega_{jt}$$ は動かさない。この性質が1.6の状態空間分割の根拠になる。

**割引率の調整**

$$
\underbrace{\rho}_{\text{調整割引率}}\qquad=\qquad\underbrace{\tilde\rho}_{\text{元の割引率}}\qquad-\qquad\underbrace{(1-\gamma)g}_{\text{成長補正}}\qquad\gt\qquad0\tag{10}
$$

> （式の意図・補足）トレンド除去後のHJB方程式 (11) で使う割引率。原論文は式番号なしで定義。$$\gamma=1$$ なら $$\rho=\tilde\rho$$。A4 の $$\rho>0$$ を明示する式。

**HJB方程式**

$$
\underbrace{\rho v_t(a,z)-\partial_tv_t(a,z)}_{\text{割引価値の変化}}\qquad=\qquad\underbrace{\max_{c\ge0}\frac{c^{1-\gamma}}{1-\gamma}}_{\text{消費の効用}}\qquad+\qquad\underbrace{\partial_av_t(a,z)\bigl[r_ta+z-\tau_t(z)-c\bigr]}_{\text{貯蓄の価値}}\qquad+\qquad\underbrace{\sum_{z'\ne z}\lambda_{z,z'}\bigl[v_t(a,z')-v_t(a,z)\bigr]}_{\text{所得ジャンプ}}\tag{11}
$$

> （式の意図・補足）家計の問題を再帰形（Achdou et al. 2022）で書いたもの。原論文の (8)。右辺は消費の効用、貯蓄による価値変化、所得状態の切替による価値変化の3項。借入制約は次の境界条件で課す。

**借入制約の境界条件**

$$
\underbrace{\partial_av_t(0,z)}_{\text{資産ゼロの限界価値}}\qquad\ge\qquad\underbrace{(z-\tau_t(z))^{-\gamma}}_{\text{所得消費の限界効用}}\tag{12}
$$

> （式の意図・補足）$$a\ge0$$ が拘束するとき、家計は税引後所得をすべて消費するので、資産の限界価値は所得消費の限界効用以上になる。原論文の本文中の条件（式番号なし）。

**消費関数**

$$
\underbrace{c_t(a,z)}_{\text{最適消費}}\qquad=\qquad\underbrace{\bigl[\partial_av_t(a,z)\bigr]^{-1/\gamma}}_{\text{限界効用の逆関数}}\tag{13}
$$

> （式の意図・補足）HJB (11) の消費に関する1階条件 $$c^{-\gamma}=\partial_av$$ を解いたもの。原論文の (9)。

**貯蓄関数**

$$
\underbrace{\varsigma_t(a,z)}_{\text{貯蓄}}\qquad=\qquad\underbrace{r_ta}_{\text{利子収入}}\qquad+\qquad\underbrace{z-\tau_t(z)}_{\text{税引後所得}}\qquad-\qquad\underbrace{c_t(a,z)}_{\text{消費}}\tag{14}
$$

> （式の意図・補足）最適消費の下での実質資産の増加率。原論文の (10)。次のKFE (16) の移流項を作る。

**横断性（有界性）条件**

$$
\underbrace{\lim_{T\to\infty}\mathbb{E}_0\bigl[e^{-\rho T}v_T(a_{jT},z_{jT})\bigr]}_{\text{遠い将来の割引価値}}\qquad=\qquad\underbrace{0}_{\text{消える}}\tag{15}
$$

> （式の意図・補足）HJB (11) の解が逐次形の問題の解になるための条件（Pham 2009 の定理3.5.3）。原論文の (11)。この条件を破る資産経路が、後述の「爆発的均衡の排除」で使われる。

**分布の運動方程式（KFE）**

$$
\underbrace{\partial_tg_t(a,z)}_{\text{分布の変化}}\qquad=\qquad\underbrace{-\partial_a\bigl[g_t(a,z)\varsigma_t(a,z)\bigr]}_{\text{貯蓄による移動}}\qquad-\qquad\underbrace{g_t(a,z)\sum_{z'\ne z}\lambda_{z,z'}}_{\text{流出}}\qquad+\qquad\underbrace{\sum_{z'\ne z}\lambda_{z',z}g_t(a,z')}_{\text{流入}}\tag{16}
$$

> （式の意図・補足）資産・所得状態の同時分布 $$g_t(a,z)$$ の変化。原論文の (12)。貯蓄関数 (14) による資産の移動と、所得状態の切替による流出入の和。初期分布が与えられる後ろ向きの式。

**資産シェア分布との関係**

$$
\underbrace{f_t(\omega,z)}_{\text{シェア分布}}\qquad=\qquad\underbrace{a_t\,g_t(\omega a_t,z)}_{\text{水準分布の変換}}\tag{17}
$$

> （式の意図・補足）集計実質資産 $$a_t$$ の経路を所与として、水準分布 $$g_t$$ とシェア分布 $$f_t$$ を結ぶ変換。原論文の (13)。$$f_0$$ が初期条件として与えられ、$$a_0$$ は均衡で決まる。

| 記号・項目 | 意味 |
|---|---|
| $$z_{jt}$$ | 家計 $$j$$ の禀賦シェア（$$N_z$$ 状態のポアソン過程） |
| $$A_{jt},\ a_{jt}$$ | 名目資産、トレンド除去した実質資産 |
| $$\tilde c_{jt},\ c_{jt}$$ | 実質消費フロー、トレンド除去した実質消費 |
| $$P_t,\ \pi_t$$ | 産出の債券価格（物価水準）、インフレ率 |
| $$i_t,\ r_t$$ | 名目利子率、成長調整済み実質利子率 |
| $$\tau_t(z)$$ | 税・移転関数（負なら移転） |
| $$\gamma,\ \tilde\rho,\ \rho$$ | 相対的危険回避度（異時点代替の逆数）、割引率、調整割引率 |
| $$v_t,\ g_t,\ f_t$$ | 価値関数、水準分布、シェア分布 |
| $$\omega_{jt},\ a_t$$ | 資産シェア、集計実質資産 |

### 1.2 政府・均衡と物価水準の決定

**名目政府予算制約**

$$
\underbrace{dB_t}_{\text{名目債の変化}}\qquad=\qquad\underbrace{\bigl[i_tB_t}_{\text{利払い}}\qquad-\qquad\underbrace{(T_t-x_t)P_ty_t\bigr]dt}_{\text{基礎的黒字}}\tag{18}
$$

> （式の意図・補足）政府債務の蓄積式で、後ろ向き（初期 $$B_0>0$$ は所与）。原論文の (14)。$$x_t\in[0,1)$$ は産出に占める（無駄な）政府支出比率で、家計の予算制約には入らない。

**純税収比率**

$$
\underbrace{T_t}_{\text{純税収比率}}\qquad=\qquad\underbrace{\int_{j\in[0,1]}\tau_t(z_{jt})\,dj}_{\text{税・移転の平均}}\tag{19}
$$

> （式の意図・補足）家計に課される税・移転関数の集計。原論文の (15)。移転が大きいほど（$$\tau$$ が負の領域）$$T_t$$ は小さくなる。

**基礎的黒字比率**

$$
\underbrace{s_t}_{\text{基礎的黒字}}\qquad=\qquad\underbrace{T_t}_{\text{純税収}}\qquad-\qquad\underbrace{x_t}_{\text{政府支出}}\tag{20}
$$

> （式の意図・補足）原論文の (16)。$$s_t\lt0$$ が基礎的赤字で、このモデルの中心的な場合。

**実質政府債務の定義**

$$
\underbrace{b_t}_{\text{債務産出比率}}\qquad=\qquad\underbrace{\frac{B_t}{P_te^{gt}}}_{\text{名目債/物価・成長}}\tag{21}
$$

> （式の意図・補足）原論文の (17)。$$t=0$$ では $$b_0=B_0/P_0$$ で、$$B_0$$ が所与なので $$b_0$$ はジャンプ変数（$$P_0$$ が決まれば決まる）。

**実質政府予算制約**

$$
\underbrace{db_t}_{\text{実質債務の変化}}\qquad=\qquad\underbrace{\bigl[r_tb_t}_{\text{実質利払い}}\qquad-\qquad\underbrace{s_t\bigr]dt}_{\text{基礎的黒字}}\tag{22}
$$

> （式の意図・補足）式 (18) に (21)、(7) を代入して得る（付録A.5 Step 2）。原論文の (18)。実質利払いが基礎的黒字を上回る間は実質債務が増える。

**一般的な財政ルール**

$$
\underbrace{s_t}_{\text{基礎的黒字}}\qquad=\qquad\underbrace{s(b_t,r_t)}_{\text{債務と金利への反応}}\tag{23}
$$

> （式の意図・補足）基本の定数ルール $$s_t=s^{\ast}$$ を、債務・実質金利・利払いに反応する形に広げたもの。原論文の (19)。赤字下の物価水準の決定に重要な役割を持つ（1.4）。

**金融政策ルール（遅れ付きテイラー型）**

$$
\underbrace{di_t}_{\text{名目金利の変化}}\qquad=\qquad\underbrace{-\theta_m\bigl[i_t-\bar\imath-\phi_m(\pi_t-\bar\pi)\bigr]dt}_{\text{目標への調整}}\tag{24}
$$

> （式の意図・補足）基本はペッグ $$i_t=i^{\ast}$$ だが、より一般の規則も扱える。原論文の (21)。$$\theta_m$$ は調整速度、$$\phi_m$$ はインフレへの反応係数。

**初期物価水準の決定**

$$
\underbrace{P_0}_{\text{初期物価水準}}\qquad=\qquad\underbrace{\frac{B_0}{b_0}}_{\text{名目債/実質債務}}\tag{25}
$$

> （式の意図・補足）実質均衡が $$b_0$$ を一意に決めれば、所与の名目債 $$B_0$$ から $$P_0$$ が決まる。原論文の2.3節の式（番号なし）。実質均衡が一意なら物価水準も一意。

**インフレ経路の決定**

$$
\underbrace{\pi_t}_{\text{インフレ}}\qquad=\qquad\underbrace{i_t}_{\text{名目利子率}}\qquad-\qquad\underbrace{r_t}_{\text{実質利子率}}\qquad-\qquad\underbrace{g}_{\text{成長率}}\tag{26}
$$

> （式の意図・補足）定義 (7) を $$\pi$$ について解いたもの。同じ実質金利経路でも名目金利の設定が違えばインフレ経路が変わる。実質変数は名目金利に依存しない。

**テイラー型ルール下のインフレ**

$$
\underbrace{d\pi_t}_{\text{インフレの変化}}\qquad=\qquad\underbrace{-\theta_m\bigl[\pi_t-\phi_m(\pi_t-\bar\pi)+r_t+(g-\bar\imath)\bigr]dt}_{\text{ルールによる調整}}\qquad-\qquad\underbrace{dr_t}_{\text{実質金利の変化}}\tag{27}
$$

> （式の意図・補足）($$\pi_t=i_t-r_t-g$$) を微分し、ルール (24) を代入して得る。原論文は2.3節の式（番号なし）として示す。初期値は $$\pi_0=i_0-r_0-g$$ で、後ろ向きに決まる $$i_0$$ から出発して前向きの解を選ぶ。

**資産市場の清算**

$$
\underbrace{a_t}_{\text{家計の実質資産}}\qquad=\qquad\underbrace{b_t}_{\text{実質政府債務}}\tag{28}
$$

> （式の意図・補足）定義1の条件6。債券市場が清算すればワルラス法則で財市場も清算する。ここで $$a_t=\sum_z\int a\,g_t(a,z)\,da$$（定義1の条件4）。

**財市場の清算（ワルラス法則の帰結）**

$$
\underbrace{\int_{j\in[0,1]}c_{jt}\,dj}_{\text{総消費}}\qquad=\qquad\underbrace{1-x^{\ast}}_{\text{政府支出を除く産出}}\tag{29}
$$

> （式の意図・補足）原論文は定義1の直後に文で述べる。禀賦経済では総消費が産出から政府支出を引いたものに固定される。これが後述の実質金利汎関数（式 (46)）で「消費の総和が一定」という制約を与える。

| 記号・項目 | 意味 |
|---|---|
| $$B_t,\ b_t$$ | 名目政府債務、実質（トレンド除去）政府債務 |
| $$T_t,\ x_t,\ s_t$$ | 純税収比率、政府支出比率、基礎的黒字比率 |
| $$s^{\ast},\ \tau^{\ast},\ x^{\ast}$$ | 時間不変の基礎的黒字・税関数・支出比率 |
| $$i^{\ast},\ \bar\imath,\ \bar\pi$$ | 名目利子率のペッグ水準、ルールの目標名目利子率・目標インフレ |
| $$\theta_m,\ \phi_m$$ | ルールの調整速度、インフレ反応係数 |
| $$P_0,\ B_0$$ | 初期物価水準、所与の初期名目債務 |

### 1.3 ベンチマーク：効用に債券を入れた経済（BIU）

**設定**：禀賦は一定シェア $$\bar z=1$$（個人リスクなし）、$$x_t=0$$、$$y_t=1$$（成長なし）。家計は消費と実質資産から効用を得る。

**BIU家計の目的関数**

$$
\underbrace{\int_0^{\infty}e^{-\rho t}\Bigl[\frac{c_t^{1-\gamma}}{1-\gamma}+\xi(a_t)\Bigr]dt}_{\text{消費と資産保有の効用}}\tag{30}
$$

> （式の意図・補足）債券の「便宜収益」$$\xi(a)$$ で、異質的家計経済の右上がりの定常資産需要を縮約形で表す。A10 の正則条件を置く。代表的個人経済は $$\xi\equiv0$$ の特殊ケース。

**オイラー方程式**

$$
\underbrace{r_t}_{\text{実質利子率}}\qquad=\qquad\underbrace{\rho}_{\text{割引率}}\qquad-\qquad\underbrace{\xi'(a_t)}_{\text{便宜収益}}\tag{31}
$$

> （式の意図・補足）市場清算 $$c_t=1$$ の下で、消費の異時点間条件に資産の限界効用が加わったもの。原論文の (22)。実質金利は割引率より便宜収益の分だけ低く、$$\xi''\lt0$$ のため資産が希少なほど便宜収益が大きい。これが資産需要 $$a_{\text{BIU}}(r)$$ を表す曲線で、均衡は常にこの曲線上にある。

**横断性条件**

$$
\underbrace{\lim_{T\to\infty}e^{-\rho T}a_T}_{\text{割引資産残高}}\qquad=\qquad\underbrace{0}_{\text{残らない}}\tag{32}
$$

> （式の意図・補足）BIU家計の最適性の必要十分条件の一つ。原論文の (23)。後述のように、債務が割引率に近い率で増える経路はこれを破るため均衡から除かれる。

**資産供給曲線（定常）**

$$
\underbrace{b(r)}_{\text{債務供給}}\qquad=\qquad\underbrace{\frac{s^{\ast}}{r}}_{\text{黒字÷実質金利}}\tag{33}
$$

> （式の意図・補足）式 (22) で $$db_t=0$$ としたもの（定常債務）。原論文の (24)。黒字（$$s^{\ast}>0$$）なら $$r$$ について減少、赤字（$$s^{\ast}<0$$）なら $$r<0$$ の領域で右上がりの双曲線になる。需要曲線との交点が定常均衡。

**命題1（黒字下の一意性）**：$$s^{\ast}>0$$ のとき実質均衡は一意で、次が成り立つ。

$$
\underbrace{P_0}_{\text{初期物価}}\qquad=\qquad\underbrace{\frac{B_0}{b^{\ast}}}_{\text{名目債/定常実質債務}}\tag{34}
$$

> （式の意図・補足）命題1の前半。$$b^{\ast}$$ は需要曲線と供給曲線の唯一の交点（付録A.3で証明）。式 (25) の $$b_0$$ が $$b^{\ast}$$ になる特別な場合。

$$
\underbrace{\pi_t}_{\text{インフレ}}\qquad=\qquad\underbrace{i^{\ast}}_{\text{名目利子率}}\qquad-\qquad\underbrace{r^{\ast}}_{\text{定常実質金利}}\tag{35}
$$

> （式の意図・補足）命題1の後半（$$g=0$$ なので式 (26) と同じ）。インフレは一定で、名目金利の設定と定常実質金利で決まる。

**基礎的黒字の恒久的低下（$$\Delta_s\in(0,1)$$）**

$$
\underbrace{P_0'}_{\text{新しい物価}}\qquad=\qquad\underbrace{\frac{P_0}{\Delta_s}}_{\text{物価の1回の跳び}}\tag{36}
$$

> （式の意図・補足）代表的個人経済では $$r=\rho$$ で実質債務は $$\Delta_sb_0$$ に下がる。名目債は所与なので物価が $$1/\Delta_s$$ 倍に跳ぶ（以降インフレ変化なし）。BIU経済では実質金利と実質債務が新しい定常状態に跳び、名目金利が動かなければインフレは恒久的に高くなる。

**ヘリコプターマネー（名目債を $$\Delta_B$$ だけ追加発行）**

$$
\underbrace{P_0'}_{\text{新しい物価}}\qquad=\qquad\underbrace{(1+\Delta_B)P_0}_{\text{名目債と同率で上昇}}\tag{37}
$$

> （式の意図・補足）BIU経済では一回限りの名目債発行は実質変数を変えず、物価だけが名目債の増加率と同じ率で跳ぶ。異質的家計経済ではこの中立性が成り立たず移行動学が生じる（1.6）。

| 記号・項目 | 意味 |
|---|---|
| $$\xi(a)$$ | 資産保有の便宜収益（効用） |
| $$a_{\text{BIU}}(r)$$ | $$r=\rho-\xi'(a)$$ から決まるBIUの資産需要曲線 |
| $$b(r)$$ | 定常の実質債務供給曲線 |
| $$\Delta_s,\ \Delta_B$$ | 黒字の縮小倍率、名目債の追加発行率 |
| $$r^{\ast},\ b^{\ast}$$ | 定常均衡の実質金利・実質債務 |

### 1.4 BIU経済における恒常的赤字

**定常点近傍の線形化**

$$
\underbrace{\dot b}_{\text{債務の変化}}\qquad=\qquad\underbrace{r(b)b-s^{\ast}}_{\text{実質利払い−黒字}}\qquad\approx\qquad\underbrace{\bigl[r'(b^{\ast})b^{\ast}+r^{\ast}\bigr](b-b^{\ast})}_{\text{定常点の安定性}}\tag{38}
$$

> （式の意図・補足）$$r(b)=\rho-\xi'(b)$$ を需要側の逆関数として、実質債務の動学 (22) を定常点 $$b^{\ast}$$ で線形化。原論文の (25)（付録A.4）。係数が正なら不安定、負なら安定。$$s^{\ast}>0$$ では常に正。赤字では上の定常状態（$$r_H^{\ast}$$）が不安定、下の定常状態（$$r_L^{\ast}$$）が安定。

**命題2**：(1) 定常状態が存在しなければ実質均衡は存在しない。(2) 異なる2つの定常状態があれば、$$b_0\in(0,b_H^{\ast}]$$ で指数付けられる連続体の実質均衡がある（付録A.4）。

**最大赤字の接点条件**

$$
\underbrace{\frac{a_{\text{BIU}}'(r)\,r}{a_{\text{BIU}}(r)}}_{\text{需要の金利弾力性}}\qquad=\qquad\underbrace{-1}_{\text{接点}}\tag{39}
$$

> （式の意図・補足）赤字が大きくなると供給曲線 $$b(r)$$ が右下にずれ、需要曲線と接する点が最大赤字。接点で2つの曲線の傾きが等しいことから導かれる（本文の記述、付録A.4 Step 3）。異質的家計経済ではこの弾力性が予備的貯蓄の強さで決まる。

**実質金利反応ルール**

$$
\underbrace{s_t}_{\text{基礎的黒字}}\qquad=\qquad\underbrace{s^{\ast}}_{\text{基準黒字}}\qquad+\qquad\underbrace{\phi_r(r_t-r^{\ast})}_{\text{金利下落時に赤字縮小}}\qquad(\phi_r\lt0)\tag{40}
$$

> （式の意図・補足）実質金利が定常値より下がると赤字を縮め、低い方の安定な定常状態を消して大域的な一意性を得る財政ルールの例。原論文の (26)。$$s^{\ast}=r^{\ast}b^{\ast}$$ で、$$(b^{\ast},r^{\ast})$$ は上の定常状態に選ぶ。

**債務のヌルクライン**

$$
\underbrace{r(b)}_{\text{債務不変の金利}}\qquad=\qquad\underbrace{\frac{(b^{\ast}-\phi_r)\,r^{\ast}}{b-\phi_r}}_{\text{ルール下の双曲線}}\tag{41}
$$

> （式の意図・補足）ルール (40) を (22) に入れて $$db_t=0$$ と置いた債務不変の曲線。原論文の (27)（付録A.8）。固定黒字の場合の双曲線がずれ、下の交点を消せる。

| 記号・項目 | 意味 |
|---|---|
| $$r(b)$$ | 需要側の逆関数 $$\rho-\xi'(b)$$ |
| $$b_H^{\ast},\ b_L^{\ast}$$ | 高債務（低インフレ）、低債務（高インフレ）の定常債務 |
| $$\phi_r$$ | 実質金利への黒字反応係数（負） |

### 1.5 異質的家計経済の定常均衡

**定常資産需要**

$$
\underbrace{a(r)}_{\text{家計の資産需要}}\qquad=\qquad\underbrace{\sum_{z\in Z}\int_{a\in\mathbb R_+}a\,g(a,z;r)\,da}_{\text{定常分布の平均資産}}\tag{42}
$$

> （式の意図・補足）定常金利 $$r$$ と税・移転関数 $$\tau^{\ast}$$ の下での唯一の定常分布 $$g(a,z;r)$$ から、集計実質資産を $$r$$ の関数として定義する。A8 により連続・微分可能・狭義増加で、$$r\to\rho$$ で発散。

**需要がゼロになる金利**

$$
\underbrace{a(r)}_{\text{家計の資産需要}}\qquad=\qquad\underbrace{0}_{\text{誰も貯蓄しない}}\qquad\text{for all}\ r\le\underline r\tag{43}
$$

> （式の意図・補足）十分低い金利では誰も債券を持たない（付録E.1の証明）。赤字の下で定常状態が複数存在しうる理由で、低い方の交点（$$r_L^{\ast}$$）を作る。

**定常均衡の条件**

$$
\underbrace{a(r^{\ast})}_{\text{資産需要}}\qquad=\qquad\underbrace{b(r^{\ast})}_{\text{債務供給}}\qquad=\qquad\underbrace{\frac{s^{\ast}}{r^{\ast}}}_{\text{黒字÷金利}}\tag{44}
$$

> （式の意図・補足）市場清算 (28) と定常債務 (33) を合わせたもの。黒字なら一意、赤字なら（赤字が最大値以下で）数値実験で常に2つ、上限を超えると0。2つの定常状態はパレート順序（高債務・高金利が全家計の厚生を高める、付録A.9）。

### 1.6 異質的家計経済の動学

**状態変数の分割と消費関数**

$$
\underbrace{c_t(a,z)}_{\text{最適消費}}\qquad=\qquad\underbrace{c(\omega,z,\Omega_t)}_{\text{シェアと集計状態の関数}}\qquad\text{ただし}\ \Omega_t=\{f_t(\omega,z),\ b_t\}\tag{45}
$$

> （式の意図・補足）$$f_t$$ は後ろ向きで跳べず、$$b_t$$ は $$P_0$$ の選択で跳べるジャンプ変数。物価水準の跳びは相対的な資産保有を変えない、という整理に基づく。

**実質金利の汎関数**

$$
\underbrace{\frac1\gamma C_t^u(r_t-\rho)}_{\text{異時点間代替}}\qquad+\qquad\underbrace{\frac{\gamma+1}2C_t^u\tilde{\mathbb E}_t^u\Bigl[\sum_{z'}\lambda_{z_jz'}\Bigl(\frac{c(\omega_j,z',\Omega_t)}{c_{jt}}-1\Bigr)^2\Bigr]}_{\text{慎重さの予備的貯蓄}}\qquad+\qquad\underbrace{C_t^c\tilde{\mathbb E}_t^c\Bigl[\sum_{z'}\lambda_{z_jz'}\Bigl(\frac{c(\omega_j,z',\Omega_t)}{c_{jt}}-1\Bigr)\Bigr]}_{\text{借入制約の予備的貯蓄}}\qquad\approx\qquad\underbrace{0}_{\text{均衡で相殺}}\tag{46}
$$

> （式の意図・補足）個人の期待消費成長を非拘束・拘束の家計で集計し、禀賦経済の総消費が一定 (29) であることを使って得る。原論文の (28)（付録A.5）。$$\approx$$ は2次近似による。均衡では、負の異時点間代替動機と2つの予備的貯蓄動機が相殺するように金利が決まる。

**実質金利の時間不変汎関数**

$$
\underbrace{r_t}_{\text{実質金利}}\qquad=\qquad\underbrace{r[\Omega_t]}_{\text{集計状態の関数}}\tag{47}
$$

> （式の意図・補足）マルコフ均衡に限れば、式 (46) は常に成り立つ時間不変の写像に書ける。原論文の (29)。以降の動学は $$\Omega_t$$ の運動法則で閉じる。

**シェア分布の運動方程式**

$$
\underbrace{\partial_tf_t(\omega,z)}_{\text{シェア分布の変化}}\qquad=\qquad\underbrace{-\partial_\omega\Bigl[f_t(\omega,z)\frac{z-\tau^{\ast}(z)-c(\omega,z,\Omega_t)+s^{\ast}\omega}{b_t}\Bigr]}_{\text{シェアの移動}}\qquad-\qquad\underbrace{f_t(\omega,z)\sum_{z'\ne z}\lambda_{zz'}}_{\text{流出}}\qquad+\qquad\underbrace{\sum_{z'\ne z}\lambda_{z'z}f_t(\omega,z')}_{\text{流入}}\tag{48}
$$

> （式の意図・補足）($$a_{jt}$$ と $$b_t$$ の運動) を合わせたシェア $$\omega_{jt}$$ のKFE（付録A.6）。原論文の (30)。移流項の分母 $$b_t$$ が、債務が大きいほどシェアが動きにくいことを表す。

**実質債務の運動方程式**

$$
\underbrace{\frac{db_t}{dt}}_{\text{債務の変化}}\qquad=\qquad\underbrace{r[\Omega_t]\,b_t}_{\text{実質利払い}}\qquad-\qquad\underbrace{s^{\ast}}_{\text{基礎的黒字}}\tag{49}
$$

> （式の意図・補足）式 (22) に (47) を代入。原論文の (31)。1次元のジャンプ成分 $$b_t$$ と無限次元の後ろ向き成分 $$f_t$$ の系なので、局所的な物価水準の決定は鞍点安定性で判定する。

**離散化したシェア分布**

$$
\underbrace{\frac{d\mathbf f}{dt}}_{\text{分布ベクトルの変化}}\qquad=\qquad\underbrace{\mathbf A_\omega^{T}[\mathbf f_t,b_t]\mathbf f_t}_{\text{シェア移動}}\qquad+\qquad\underbrace{\mathbf A_z^{T}\mathbf f_t}_{\text{所得切替}}\tag{50}
$$

> （式の意図・補足）$$N=N_\omega\times N_z$$ の格子で、風上差分を使った近似。原論文の (32)。$$\mathbf A_\omega$$ は式 (48) の移流の随伴で3重対角、$$\mathbf A_z$$ は所得の遷移率行列（$$b_t$$ に依存しない）。

$$
\underbrace{\frac{db}{dt}}_{\text{債務の変化}}\qquad=\qquad\underbrace{r[\mathbf f_t,b_t]\,b_t}_{\text{実質利払い}}\qquad-\qquad\underbrace{s^{\ast}}_{\text{基礎的黒字}}\tag{51}
$$

> （式の意図・補足）離散化した系の債務の式。原論文の (33)。式 (50) と合わせて $$N+1$$ 本の常微分方程式になる。

**定常点まわりの線形化（ヤコビ行列）**

$$
\underbrace{\begin{pmatrix}\dot{\mathbf f}\\\dot b\end{pmatrix}}_{\text{状態の変化}}\qquad\approx\qquad\underbrace{\begin{pmatrix}\mathbf A_\omega^{\ast T}+\mathbf A_z^{T}&\nabla_b\mathbf A_\omega^{T}[\mathbf f^{\ast},b^{\ast}]\mathbf f^{\ast}\\ \mathbf 0&b^{\ast}\partial_br[\mathbf f^{\ast},b^{\ast}]+r^{\ast}\end{pmatrix}}_{\text{上三角ブロック}}\underbrace{\begin{pmatrix}\mathbf f_t-\mathbf f^{\ast}\\ b_t-b^{\ast}\end{pmatrix}}_{\text{定常点からの乖離}}\tag{52}
$$

> （式の意図・補足）A9 により左下ブロック（債務の動きの分布依存）を零とした近似ヤコビ行列。原論文の (34)。左上は既約な遷移率行列で零固有値が1つ、残りは負の実部を持ち、符号が決まるのは右下のスカラーだけ。

**債務の局所動学**

$$
\underbrace{\frac{db_t}{dt}}_{\text{債務の変化}}\qquad\approx\qquad\underbrace{b^{\ast}\Bigl[\bigl(\partial_ra(r^{\ast})\bigr)^{-1}-\bigl(\partial_rb(r^{\ast})\bigr)^{-1}\Bigr]}_{\text{需要・供給曲線の傾き}}\underbrace{(b_t-b^{\ast})}_{\text{乖離}}\tag{53}
$$

> （式の意図・補足）式 (52) の右下のスカラーを、$$-r^{\ast}/b^{\ast}=(\partial_rb)^{-1}$$ を使って曲線の傾きで書き直したもの。原論文の (35)（括弧の取り方は (34) と整合する形で記す。付録A.4で導出）。係数が正なら不安定（黒字下は常に、赤字下は上の定常状態）、負なら安定（赤字下の下の定常状態）。

| 記号・項目 | 意味 |
|---|---|
| $$a(r)$$ | 家計の定常資産需要（平均資産） |
| $$\underline r$$ | 資産需要がゼロとなる金利の上限 |
| $$\Omega_t$$ | 集計状態 $$\{f_t,\ b_t\}$$ |
| $$C_t^u,\ C_t^c$$ | 非拘束・拘束家計の総消費 |
| $$\tilde{\mathbb E}_t^u,\ \tilde{\mathbb E}_t^c$$ | 消費で重み付けした非拘束・拘束家計の平均 |
| $$\mathbf f,\ \mathbf A_\omega,\ \mathbf A_z$$ | 離散化した分布、移流・遷移の行列 |
| $$r[\cdot]$$ | 集計状態から実質金利を決める汎関数 |

### 1.7 数値分析用の拡張（借入・長期債）

**借入限度（実質）**

$$
\underbrace{\frac{A_{jt}}{P_t}}_{\text{実質資産}}\qquad\ge\qquad\underbrace{\tilde a_t}_{\text{借入限度}}\qquad\text{ただし}\ \tilde a_t=y_0e^{gt}\underline a,\ \underline a\lt0\tag{54}
$$

> （式の意図・補足）借入限度を成長トレンドと同じ率で伸ばして均衡成長と整合させる（付録F.1。原論文の (F1)）。これにより $$a_{jt}\ge\underline a$$ となり、物価水準の上昇が債務者に正の富効果を与える（Doepke & Schneider 流）。借入には実質金利に上乗せの費用 $$\vartheta\ge0$$ がかかる。

**境界条件（借入あり）**

$$
\underbrace{\partial_av_t(\underline a,z)}_{\text{借入限度での限界価値}}\qquad\ge\qquad\underbrace{\bigl(z-\tau_t(z)+(r_t+\vartheta)\underline a\bigr)^{-\gamma}}_{\text{借入費用込みの限界効用}}\tag{55}
$$

> （式の意図・補足）式 (12) の借入版（原論文の (F2)）。借入の楔 $$\vartheta$$ は産出の一部を失わせ（較正で定常産出の約0.3%）、総消費は産出よりわずかに小さくなる。

**長期債を含む政府予算制約**

$$
\underbrace{dB_t^s+q_tdB_t^l}_{\text{債務の変化}}\qquad=\qquad\underbrace{\bigl[i_tB_t^s}_{\text{短期債利払い}}\qquad+\qquad\underbrace{(\chi-\delta q_t)B_t^l}_{\text{クーポン−減耗}}\qquad-\qquad\underbrace{P_ts_ty_t\bigr]dt}_{\text{基礎的黒字}}\tag{56}
$$

> （式の意図・補足）短期債 $$B^s$$ と、減耗率 $$\delta$$・クーポン $$\chi$$ の長期債 $$B^l$$（価格 $$q_t$$）を発行する政府の予算制約（原論文の (F3)）。右辺は名目赤字で、赤字なら新規発行で賄う。

**長期債を含む家計の予算制約**

$$
\underbrace{dA_{jt}^s+q_tdA_{jt}^l}_{\text{名目資産の変化}}\qquad=\qquad\underbrace{\bigl[i_tA_{jt}^s}_{\text{短期債利子}}\qquad+\qquad\underbrace{(\chi-\delta q_t)A_{jt}^l}_{\text{長期債収入}}\qquad+\qquad\underbrace{(z_{jt}-\tau_t(z_{jt}))P_ty_t}_{\text{税引後所得}}\qquad-\qquad\underbrace{P_t\tilde c_{jt}\bigr]dt}_{\text{消費}}\tag{57}
$$

> （式の意図・補足）式 (3) の2資産版（原論文の (F4)）。$$A_{jt}=A_{jt}^s+q_tA_{jt}^l$$、$$B_t=B_t^s+q_tB_t^l$$ と定義すれば、実質化した予算制約は式 (8)、(22) のままになる（命題3）。

**短期債と長期債の裁定**

$$
\underbrace{\frac{\dot q_t}{q_t}}_{\text{値上がり益}}\qquad+\qquad\underbrace{\frac{\chi-\delta q_t}{q_t}}_{\text{クーポン利回り}}\qquad=\qquad\underbrace{i_t}_{\text{短期名目金利}}\tag{58}
$$

> （式の意図・補足）命題3の価格式（原論文の (F6)、付録A.7で導出）。確実性の下で家計は短期債と長期債を無差別にするので、満期構成は実質変数に影響しない。名目金利が予期せず動くときだけ $$q_t$$ の跳びを通じてインフレ動学に効く。

| 記号・項目 | 意味 |
|---|---|
| $$\underline a,\ \vartheta$$ | 実質借入限度（負）、借入金利の楔 |
| $$B^s_t,\ B^l_t,\ q_t$$ | 短期債、長期債、長期債の価格 |
| $$\delta,\ \chi$$ | 長期債の減耗率、クーポン |

### 1.8 主要帰結：赤字には上限があり、定常状態は2つ、物価水準は一意に決まらない

**主要式**

$$
\boxed{\begin{aligned}\underbrace{a(r^{\ast})}_{\text{資産需要}}&=\underbrace{\frac{s^{\ast}}{r^{\ast}}}_{\text{債務供給}}\\\underbrace{\frac{a'(r)\,r}{a(r)}}_{\text{需要の金利弾力性}}&=\underbrace{-1}_{\text{最大赤字の接点}}\\\underbrace{P_0}_{\text{初期物価}}&=\underbrace{\frac{B_0}{b_0}}_{\text{名目債/実質債務}}\\\underbrace{\pi_t}_{\text{インフレ}}&=\underbrace{i_t}_{\text{名目金利}}\qquad-\qquad\underbrace{r_t}_{\text{実質金利}}\qquad-\qquad\underbrace{g}_{\text{成長率}}\\\underbrace{\dot b_t}_{\text{債務の変化}}&\approx\underbrace{b^{\ast}\Bigl[a'(r^{\ast})^{-1}-b'(r^{\ast})^{-1}\Bigr]}_{\text{傾きの差}}\underbrace{(b_t-b^{\ast})}_{\text{乖離}}\end{aligned}}\tag{59}
$$

**主要式の読み方**

**ひと目で言うと**：家計の貯蓄需要曲線と、政府債務を維持する供給曲線の交点が定常均衡で、赤字が大きすぎなければ2つ存在する。2つの交点のうち高債務の方は鞍点安定で物価水準が決まるが、低債務の方は安定で物価水準が不定になる。赤字の上限は、需要曲線が供給曲線に接する点で決まり、予備的貯蓄を弱める制度（累進的な税・移転、信用緩和）ほど上限が下がる。

**① 定常均衡と最大赤字**

$$
\underbrace{a(r^{\ast})}_{\text{資産需要}}\qquad=\qquad\underbrace{\frac{s^{\ast}}{r^{\ast}}}_{\text{債務供給}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$a(r^{\ast})$$ | 定常資産需要 | 右上がり（A8）。予備的貯蓄が強いほど右へずれる（式 (44)）。 |
| $$s^{\ast}/r^{\ast}$$ | 債務供給 | 赤字なら $$r^{\ast}\lt0$$ で右上がりの双曲線（式 (33)）。赤字が増えると右下へずれる。 |

**意味**：家計が $$r^{\ast}$$ で保有したい資産量と、その金利で利払いが赤字を賄える債務量が一致する点。**結論へのつながり**：交点が存在する間だけ債務に価値があり、接点を超えると均衡は消える（式 (39)）。移転を増やすと需要が左へ、減税なら右へずれ、最大赤字は前者で下がり後者で上がる。

**② 物価水準とインフレ**

$$
\underbrace{P_0}_{\text{初期物価}}\qquad=\qquad\underbrace{\frac{B_0}{b_0}}_{\text{名目債/実質債務}}\qquad\qquad\underbrace{\pi_t}_{\text{インフレ}}\qquad=\qquad\underbrace{i_t-r_t-g}_{\text{名目金利−実質金利−成長}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$b_0$$ | 初期の実質債務（ジャンプ変数） | 実質均衡が決める。2つ目の定常状態に向かう経路が連続体あるため、一意でない（式 (53)）。 |
| $$r_t$$ | 実質金利 | 赤字では負。恒常赤字の拡大は $$r^{\ast}$$ を下げ、名目金利が動かなければインフレを恒久的に上げる。 |

**意味**：実質均衡で決まる $$b_0$$ と $$r_t$$ に、所与の名目債 $$B_0$$ と名目金利 $$i_t$$ を当てはめて物価とインフレが決まる。**結論へのつながり**：長期インフレ期待を高債務の定常状態に固定するか、財政ルール（式 (40)）を置けば物価水準が一意になる。

**③ 局所安定性**

$$
\underbrace{\dot b_t}_{\text{債務の変化}}\qquad\approx\qquad\underbrace{b^{\ast}\Bigl[a'(r^{\ast})^{-1}-b'(r^{\ast})^{-1}\Bigr](b_t-b^{\ast})}_{\text{係数の符号が安定性}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$a'(r^{\ast})^{-1}$$ | 需要曲線の逆傾き | 常に正。 |
| $$b'(r^{\ast})^{-1}$$ | 供給曲線の逆傾き | 黒字なら負（係数は正）、赤字なら正（需要の傾きと比べて符号が決まる）。 |

**意味**：需要曲線が供給曲線を下から切る点（高債務）は不安定で、上から切る点（低債務）は安定。**結論へのつながり**：高債務の定常状態だけが鞍点安定で、初期の実質債務 $$b_0$$ が一意に決まる。低債務の定常状態へは連続体の経路があり、物価水準が決まらない（式 (44)）。

**主要式のつながり**

```
 税・移転 τ*, 支出 x*  -->  s* (式20)  -->  b(r)=s*/r (式33)
 所得リスク・借入 -->  a(r) (式42)  --+
                                          +--> a(r*)=b(r*) (式44) --> 定常状態2つ / 最大赤字(式39)
 b_0 (ジャンプ) --> P0=B0/b_0 (式25) --> π=i-r-g (式26)
 局所動学 (式53): 高債務=鞍点 → 物価一意 / 低債務=安定 → 不定
```

**比較静学（原論文の記述）**

| 変化 | 結果 | 符号・式 |
|---|---|---|
| 赤字拡大（政府支出） | $$a(r)$$ は不変。$$b(r)$$ が右下へ | $$r^{\ast}\downarrow,\ b^{\ast}\downarrow$$（式 (44)） |
| 赤字拡大（移転増） | $$a(r)$$ も左へ。最大赤字は低い | $$r^{\ast}$$ はさらに低下（式 (39)） |
| 赤字拡大（比例税の減税） | 所得の変動が大きくなり $$a(r)$$ は右へ | 最大赤字は高い |
| 名目金利が不変で $$r^{\ast}\downarrow$$ | インフレが恒久的に上がる | $$\pi=i^{\ast}-r^{\ast}-g$$（式 (26)） |
| ヘリコプターマネー | RA：物価は債務の増加率だけ跳ぶ／HA：それより大きく跳ぶ | 式 (37) は BIU の場合 |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 | 証拠（数値実験の主な値） |
|---|---|---|
| 米国の恒常的な基礎的赤字と $$r\lt g$$ | 資産需要が右上がりのため、赤字下でも債務が価値を持つ定常状態がある（式 (44)） | 較正：赤字2.0%、債務/GDP 1.03、実質金利0.1%（成長調整後は $$s^{\ast}/b^{\ast}=-1.94\%$$）。校正モデル、2014〜19年の米国データ |
| 財政余地の上限 | 需要曲線の接点（式 (39)）。移転の拡大で最大赤字が下がり、減税では上がる | 最大赤字：移転4.17%、政府消費4.34%、減税4.61%（基準赤字2.0%に対し）。数値実験、不確実性の評価なし |
| ヘリコプターマネー後の物価の跳び | 富の再分配（高MPC家計へ）が消費・実質金利・利払いを高め、跳びを大きくする | 14%発行で初期の物価が約19%、代表的個人より約30%大きい。ターゲットを絞ると短期インフレがさらに高い |
| 恒常的赤字拡大とインフレ | 赤字が大きいほど $$r^{\ast}$$ が低く、名目金利が一定ならインフレが恒久的に高い | 赤字2.0→2.5%で長期実質金利が0.7〜0.8%ポイント低下。移転での拡大は減税より低下が大きく、物価の跳びも約30%大きい |
| 長期停滞（実質金利の低下） | 恒久的な赤字拡大で $$r^{\ast}$$ が下がる（代表的個人では中立） | 上記と同じ数値実験 |

## 3. 整理している点 {#sec3}

- **赤字と債務の価値の関係**：赤字が大きすぎなければ定常状態が存在し、その上限が資産需要曲線の形（予備的貯蓄）で決まる。
- **物価水準の決定の条件**：黒字なら一意、赤字なら2つの定常状態のうち高債務の方が鞍点安定。一意性には財政ルールか長期インフレ期待の固定が要る。
- **再分配・財政の組成の重要性**：同じ赤字でも、移転か減税かで $$a(r)$$ の動きが違い、実質金利と物価の跳びが変わる。

## 4. 対象外の現象 {#sec4}

### 4.1 論文が主張しないこと

- 局所的な鞍点安定性の厳密な証明は与えていない（離散化系の固有値での議論と数値確認のみ）。大域的な決定性（リミットサイクルなど）も範囲外。
- 価格硬直性のある経済は扱わない（伸縮価格に限る）。内生労働供給は付録G.4、他の財政ルール（D.2〜D.4）、拡散所得過程（付録H）は本記事の対象外。
- 原稿が引用する付録I（指数連動債）は、添付PDFに本文が含まれていなかったため、本記事では扱わない。
- 恒常的赤字が望ましいか（厚生）や、赤字の最適水準は主張しない。

### 4.2 結論を支えている暗黙の仮定

| 暗黙の仮定 | 外すと何が変わるか | 原論文は検討しているか |
|---|---|---|
| 税・移転関数と政府支出が名目的に固定され、赤字が時間不変（A6）。 | 財政が債務に反応すれば、決定性の条件（式 (40)）が変わる。 | 検討している（3.2節、付録D）。 |
| 資産需要 $$a(r)$$ が1種類の資産（名目債）で完結し、実物資本や外国資産で代替されない（A3, 禀賦経済）。 | 資本があれば債務は資本を押し出し、均衡と定常状態の数が変わる。 | 付録G.4で内生労働供給は扱うが、資本蓄積は扱わない（本記事による補足）。 |
| 定常状態の数が2つ（数値実験で常に2つ）で、$$a(r)$$ が増加（A8）。 | 3つ以上あれば安定性の判定が複雑になる。 | 数値実験で確認と述べる。 |
| 税・移転が歪みを生まない（禀賦経済、A2）。 | 労働供給や貯蓄が税に反応すれば、赤字の財源別の差（移転か減税か）に歪みの費用が加わる。 | 付録G.4で内生労働供給を扱うが、本記事では対象外。 |
| 局所分析で分布からの反作用を無視（A9）。 | 反作用が大きければ鞍点安定性の判定が変わる。 | 数値的に十分小さいと述べる（脚注）。 |

### 4.4 未解決の問い・今後の課題

- 価格硬直性を入れた場合の物価水準と産出の同時決定（原論文は今後の課題とする）。
- 局所分析を厳密にする無限次元の安定性（連続体経済の固有値の性質、または系列空間の巻き数基準）。
- 赤字の財源別（移転・減税・支出）の最適な組み合わせ（本記事による補足）。

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Bewley, T. (1986). Stationary monetary equilibrium with a continuum of independently fluctuating consumers. In W. Hildenbrand & A. Mas-Colell (Eds.), *Contributions to Mathematical Economics in Honor of Gérard Debreu*, North-Holland, 79–102.
  - **位置づけ**: 個人の所得リスクと借入制約の下で、貨幣（名目資産）を貯蓄手段とする定常均衡を示した金字塔。本モデルの家計部門の出発点。
- **[原著]** Leeper, E. M. (1991). Equilibria under 'active' and 'passive' monetary and fiscal policies. *Journal of Monetary Economics*, 27(1), 129–147.
  - **位置づけ**: 能動的・受動的な金融・財政政策の組み合わせと物価水準の決定を整理した、財政理論の基礎。A6 の「能動的」の呼称の由来。
- **[前提]** Aiyagari, S. R. (1994). Uninsured idiosyncratic risk and aggregate saving. *Quarterly Journal of Economics*, 109(3), 659–684.
  - **位置づけ**: 個人リスクと借入制約の下での集計貯蓄を定式化。定常資産需要 $$a(r)$$ の理論的基盤。
- **[手法]** Achdou, Y., Han, J., Lasry, J.-M., Lions, P.-L., & Moll, B. (2022). Income and wealth distribution in macroeconomics: A continuous-time approach. *Review of Economic Studies*, 89(1), 45–86.
  - **位置づけ**: HJB・KFEの連続時間手法と風上差分。本記事の式 (11)、(16)、(50) の手法。
- **[前提]** Doepke, M., & Schneider, M. (2006). Inflation and the redistribution of nominal wealth. *Journal of Political Economy*, 114(6), 1069–1097.
  - **位置づけ**: 予期しない物価上昇が名目資産の保有者から債務者へ富を移す効果。借入を入れた拡張（式 (54)）の背景。
- **[前提]** Blanchard, O. (2019). Public debt and low interest rates. *American Economic Review*, 109(4), 1197–1229.
  - **位置づけ**: 国債の収益率が成長率を下回る（$$r\lt g$$）経済での公的債務の持続性を論じた。恒常的赤字の議論の動機。
- **[対抗]** Bassetto, M., & Cui, W. (2018). The fiscal theory of the price level in a world of low interest rates. *Journal of Economic Dynamics and Control*, 89, 5–22.
  - **位置づけ**: 世代重複などの設定で、低金利の下では物価水準理論が一意性を与えない場合を示し、本論文の複数性の議論と関連する。
- **[対抗]** Kocherlakota, N., & Phelan, C. (1999). Explaining the fiscal theory of the price level. *Federal Reserve Bank of Minneapolis Quarterly Review*, 23(4), 14–23.
  - **位置づけ**: 能動的財政ルールが均衡外の「政府予算を破綻させる脅し」だという批判。2.3節で本論文が応答する論点。

---

## 付録：導出手順 {#appendix}

### A.0 構造図

```
[RA] A.2: Euler(65) -> r=ρ(66) -> b0=s*/ρ(68)           ... 式22の前向き積分
[BIU] A.3: r*=ρ-ξ'(s*/r*)(69) -> 一意性(b2,b6) -> 爆発排除(b8,b10,b12,b15) -> 命題1(式34,35)
      A.4: 線形化(77) -> 傾き(78) -> 係数(coef, 式53) -> 接点(tang1, 式39) -> 命題2
[HA ] A.5: 実質化(dadt,dbdt) -> 式8,22
           FOC/オイラー(e5,e9) -> 期待消費(85) -> 非拘束(86)・拘束(87) -> 集計(88) -> 近似(89) -> 式46
      A.6: シェア運動(e22,e24) -> 式48
      A.7: 長期債の裁定(f7,f11) -> 式58
      A.8: 実質金利ルール(d3a,d4,d7) -> 式41
      A.9: パレート順序(97)、高資産の消費下限(e32,e31)、爆発排除(e35,e36)
```

### A.1 使う道具

数値例は、[A.10 の表B](#examples) にある。

**T1 割引現在価値（定数フロー）**

$$
\underbrace{\int_0^Te^{-\rho t}s\,dt}_{\text{割引フロー和}}\qquad=\qquad\underbrace{\frac{s\bigl(1-e^{-\rho T}\bigr)}{\rho}}_{\text{閉形式}}\tag{60}
$$

> （式の意図・補足）定数 $$s$$ のフローを割引率 $$\rho$$ で積分する公式。A.2 Step 4 で $$T\to\infty$$ として使う。

**T2 2次のテイラー展開**

$$
\underbrace{x^{-\gamma}}_{\text{べき乗}}\qquad\approx\qquad\underbrace{1}_{\text{定数項}}\qquad-\qquad\underbrace{\gamma(x-1)}_{\text{1次項}}\qquad+\qquad\underbrace{\tfrac12\gamma(\gamma+1)(x-1)^2}_{\text{2次項}}\tag{61}
$$

> （式の意図・補足）$$x=1$$ まわりの展開。A.5 Step 8 で $$x=c(a_j,z')/c(a_j,z_j)$$ として、慎重さ（プルーデンス）の項を取り出すのに使う。

**T3 遷移率の零和**

$$
\underbrace{\sum_{z'\ne z}\lambda_{zz'}}_{\text{流出率の和}}\qquad=\qquad\underbrace{-\lambda_{zz}}_{\text{対角要素}}\tag{62}
$$

> （式の意図・補足）連続時間マルコフ連鎖の遷移率行列の行和が零という性質。A.5 の Step 7〜8 で、和を全 $$z'$$ にわたる和に書き換えるのに使う。

**T4 ポアソン過程の期待変化（伊藤の補題）**

$$
\underbrace{\mathbb E[dc_j]/dt}_{\text{期待消費変化}}\qquad=\qquad\underbrace{\partial_ac\,\varsigma}_{\text{資産変化の効果}}\qquad+\qquad\underbrace{\partial_tc}_{\text{時間変化}}\qquad+\qquad\underbrace{\sum_{z'\ne z_j}\lambda_{z_jz'}[c(a_j,z')-c(a_j,z_j)]}_{\text{ジャンプ}}\tag{63}
$$

> （式の意図・補足）補償済みポアソン過程の項は期待値で消える。A.5 Step 4 で使う。

**T5 CRRAの閉形式価値関数（定数割引・定数利子率）**

$$
\underbrace{V_t(w)}_{\text{価値関数}}\qquad=\qquad\underbrace{\psi_t^{-\gamma}\frac{w^{1-\gamma}}{1-\gamma}}_{\text{閉形式}}\qquad\text{消費方策}\ c_t(w)=\psi_tw\tag{64}
$$

> （式の意図・補足）所得なしで資産 $$w$$ だけで消費する問題の解（A.9 Step 2）。$$\psi_t$$ は消費・資産比率。

### A.2 代表的個人経済の一意性（原論文の付録A）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　オイラー方程式**〔使う仮定：A4〕

$$
\underbrace{\frac{dc_t}{c_t}}_{\text{消費成長率}}\qquad=\qquad\underbrace{\frac1\gamma(r_t-\rho)\,dt}_{\text{異時点間代替}}\tag{65}
$$

> （式の意図・補足）代表的個人の最適性条件（原論文の (A5)）。次のStepで市場清算を使って金利を決める。

**Step 2　市場清算で実質金利が決まる**〔使う仮定：A4〕

$$
\underbrace{c_t}_{\text{消費}}\qquad=\qquad\underbrace{1-x^{\ast}}_{\text{一定}}\qquad\Longrightarrow\qquad\underbrace{r_t}_{\text{実質金利}}\qquad=\qquad\underbrace{\rho}_{\text{割引率}}\tag{66}
$$

> （式の意図・補足）消費が一定なので (65) の左辺が零になり、金利は割引率に等しい。代表的個人経済は $$\xi\equiv0$$ のBIU経済（命題1の特殊ケース）。

**Step 3　実質債務の前向き積分**〔使う仮定：A6〕

$$
\underbrace{b_0}_{\text{初期実質債務}}\qquad=\qquad\underbrace{\int_0^Te^{-\rho t}s^{\ast}dt}_{\text{黒字の割引和}}\qquad+\qquad\underbrace{e^{-\rho T}b_T}_{\text{終端債務の割引値}}\tag{67}
$$

> （式の意図・補足）式 (22) に $$r_t=\rho$$ を入れて前向きに積分（原論文の (A7)）。終端項は横断性と非負性で零になる。

**Step 4　横断性で終端項を消す**〔使う仮定：A3, A6〕

$$
\underbrace{b_0}_{\text{初期実質債務}}\qquad=\qquad\underbrace{\lim_{T\to\infty}\int_0^Te^{-\rho t}s^{\ast}dt}_{\text{黒字の割引和}}\qquad=\qquad\underbrace{\frac{s^{\ast}}{\rho}}_{\text{黒字÷割引率}}\tag{68}
$$

> （式の意図・補足）終端項は横断性（非正）と債務の非負性（非負）の両方から零（原論文の (A8)）。T1 の公式で $$T\to\infty$$ とした。赤字（$$s^{\ast}\lt0$$）なら $$b_0\lt0$$ となり、借入制約・非負債務に反して均衡にならない。

**確認**（特殊ケース）：$$s^{\ast}=0.02,\ \rho=0.05$$ なら $$b_0=0.4$$（本記事の例で、表Bに計算）。

| 入力・使う道具 | 内容 |
|---|---|
| $$s^{\ast},\ \rho$$ | 黒字比率、割引率 |
| T1 | 割引現在価値 |

### A.3 BIU経済：命題1の証明（原論文の付録B.1）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　定常状態の一意性**〔使う仮定：A10〕

$$
\underbrace{r^{\ast}}_{\text{実質金利}}\qquad=\qquad\underbrace{\rho}_{\text{割引率}}\qquad-\qquad\underbrace{\xi'\!\Bigl(\frac{s^{\ast}}{r^{\ast}}\Bigr)}_{\text{便宜収益}}\tag{69}
$$

> （式の意図・補足）式 (31) と (33) から。原論文の (B1)。左辺は $$r^{\ast}$$ について増加。

$$
\underbrace{\frac{d}{dr}\Bigl[\rho-\xi'\!\Bigl(\frac{s^{\ast}}{r}\Bigr)\Bigr]}_{\text{右辺の傾き}}\qquad=\qquad\underbrace{\xi''\!\Bigl(\frac{s^{\ast}}{r}\Bigr)\frac{s^{\ast}}{r^2}}_{\text{凹性で負}}\qquad\lt\qquad\underbrace{0}_{\text{減少}}\tag{70}
$$

> （式の意図・補足）$$\xi''\lt0$$ と $$s^{\ast}>0$$, $$r^{\ast}>0$$ から右辺は減少（原論文の (B2)）。増加と減少の関数の交点は高々1つ。

**Step 2　定常状態の存在**〔使う仮定：A10〕

$$
\underbrace{I(r)}_{\text{差}}\qquad=\qquad\underbrace{\rho}_{\text{割引率}}\qquad-\qquad\underbrace{\xi'\!\Bigl(\frac{s^{\ast}}{r}\Bigr)}_{\text{便宜収益}}\qquad-\qquad\underbrace{r}_{\text{金利}}\tag{71}
$$

> （式の意図・補足）原論文の (B6)。$$I$$ は連続で狭義減少、$$r\to0^+$$ で正、$$r\to\infty$$ で $$-\infty$$ なので中間値の定理により根が1つある。この根が (69) の解。

**Step 3　実質資産の単調性**〔使う仮定：A10〕

$$
\underbrace{\dot a_t}_{\text{資産の変化}}\qquad=\qquad\underbrace{\bigl(\rho-\xi'(a_t)\bigr)a_t}_{\text{利子収入}}\qquad-\qquad\underbrace{s^{\ast}}_{\text{基礎的黒字}}\tag{72}
$$

> （式の意図・補足）式 (22) に $$r_t=\rho-\xi'(a_t)$$ を入れた債務の動き（原論文の (B7)）。$$a_t=b_t$$。

$$
\underbrace{\frac{\dot a_t}{a_t}}_{\text{成長率}}\qquad=\qquad\underbrace{\rho}_{\text{割引率}}\qquad-\qquad\underbrace{\xi'(a_t)}_{\text{便宜収益}}\qquad-\qquad\underbrace{\frac{s^{\ast}}{a_t}}_{\text{黒字比}}\tag{73}
$$

> （式の意図・補足）式 (72) を $$a_t$$ で割った（原論文の (B8)）。Step 1 の結果から $$a_t\gt a^{\ast}$$ で正、$$a_t\lt a^{\ast}$$ で負。下方への爆発は有限時間で $$a_t\ge0$$ を破る。

**Step 4　上方爆発の排除（横断性）**〔使う仮定：A10〕

$$
\underbrace{e^{-\rho t}a_t}_{\text{割引資産}}\qquad=\qquad\underbrace{a_0\exp\{-K(t)\}}_{\text{初期値×減衰}}\qquad\text{ただし}\ K(t)=\int_0^t\Bigl[\xi'(a_u)+\frac{s^{\ast}}{a_u}\Bigr]du\tag{74}
$$

> （式の意図・補足）式 (73) を積分（原論文の (B9)〜(B10)）。被積分関数は正なので $$K$$ は増加。$$K(\infty)$$ が有限なら $$e^{-\rho t}a_t\not\to0$$ となり横断性 (32) を破る。

$$
\underbrace{\dot a_t}_{\text{資産の変化}}\qquad\ge\qquad\underbrace{\tfrac12(\rho-\epsilon)\,a_t}_{\text{指数成長}}\qquad\text{for}\ t\ge t'\tag{75}
$$

> （式の意図・補足）$$a_t\to\infty$$ で $$\xi'(a_t)\le\epsilon$$、$$s^{\ast}\le\frac12(\rho-\epsilon)a_t$$（原論文の (B11)〜(B12)）。これから $$a_u\ge a_\tau e^{(\rho-\epsilon)(u-\tau)/2}$$ となり、$$\int s^{\ast}/a_u\,du$$ が有限になる。

$$
\underbrace{\xi'(a)}_{\text{便宜収益}}\qquad\le\qquad\underbrace{\frac{|\xi(a)|+|\xi(0)|}{a}}_{\text{平均の傾き}}\tag{76}
$$

> （式の意図・補足）凹性から $$\xi(a)-\xi(0)\ge a\,\xi'(a)$$（原論文の (B15)）。$$|\xi(a)|\le Ca^{\epsilon}$$ と合わせて $$\xi'(a)\le C'a^{\epsilon-1}$$（B16）が得られ、これも積分可能で $$K(\infty)<\infty$$。横断性違反なので上方爆発は均衡でない。

**確認**：Step 1〜4 から、実質均衡は $$a_t=a^{\ast}$$ のみで、$$P_0=B_0/b^{\ast}$$（式 (34)）。

| 入力・使う道具 | 内容 |
|---|---|
| $$\xi,\ \rho,\ s^{\ast}$$ | 例の設定 $$\xi(a)=-15e^{-0.4a}$$ など |
| 中間値の定理 | $$I(r)=0$$ の根の存在 |

### A.4 命題2と局所安定性（原論文の付録B.2と本文4.2節）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　定常点まわりの線形化の係数**〔使う仮定：A10〕

$$
\underbrace{\frac{d}{db}\bigl[r(b)b-s^{\ast}\bigr]_{b=b^{\ast}}}_{\text{係数}}\qquad=\qquad\underbrace{r'(b^{\ast})\,b^{\ast}}_{\text{金利の債務弾力}}\qquad+\qquad\underbrace{r^{\ast}}_{\text{定常金利}}\tag{77}
$$

> （式の意図・補足）式 (38) の係数そのもの。$$r(b)=\rho-\xi'(b)$$ なので $$r'(b)=-\xi''(b)>0$$。

**Step 2　供給曲線の傾き**〔使う仮定：なし（純粋な微分）〕

$$
\underbrace{\frac1{b'(r^{\ast})}}_{\text{傾きの逆数}}\qquad=\qquad\underbrace{-\frac{r^{\ast}}{b^{\ast}}}_{\text{金利÷債務}}\tag{78}
$$

> （式の意図・補足）$$b(r)=s^{\ast}/r$$ より $$b'(r)=-s^{\ast}/r^2=-b^{\ast}/r^{\ast}$$。この関係で式 (77) を傾きだけの式に直す。

**Step 3　係数を曲線の傾きで書く**〔使う仮定：A8（$$r'(b^{\ast})=1/a'(r^{\ast})$$）〕

$$
\underbrace{r'(b^{\ast})b^{\ast}+r^{\ast}}_{\text{係数}}\qquad=\qquad\underbrace{b^{\ast}\Bigl[\frac1{a'(r^{\ast})}-\frac1{b'(r^{\ast})}\Bigr]}_{\text{需要・供給の傾きの差}}\tag{79}
$$

> （式の意図・補足）$$r'(b)$$ は需要曲線の逆関数の傾き $$1/a'(r)$$、また式 (78) より $$r^{\ast}=-b^{\ast}/b'(r^{\ast})$$ を使った。これが式 (53) の係数。赤字では $$b'(r)>0$$ で、需要が供給を下から切る点（高債務）は正、上から切る点（低債務）は負。

**Step 4　最大赤字の接点**〔使う仮定：A8〕

$$
\underbrace{a'(r)}_{\text{需要の傾き}}\qquad=\qquad\underbrace{b'(r)}_{\text{供給の傾き}}\qquad=\qquad\underbrace{-\frac{s^{\ast}}{r^2}}_{\text{供給の微分}}\tag{80}
$$

> （式の意図・補足）接点では値 $$a(r)=b(r)$$ と傾きが一致する。これに $$a(r)=s^{\ast}/r$$ を掛けて整理すると式 (39) の弾力性が $$-1$$ となる。

**確認**：赤字の例で、下の定常状態では係数 $$\lt0$$（安定）、上の定常状態では係数 $$\gt0$$（不安定）。接点では弾力性 $$-1$$（表Bに計算）。命題2：定常状態がなければ均衡はなく、2つあれば $$b_0\in(0,b_H^{\ast}]$$ の連続体の均衡が存在する。

| 入力・使う道具 | 内容 |
|---|---|
| $$\xi,\ \rho,\ s^{\ast}$$ | 赤字の例 $$\xi(a)=-40e^{-0.3a}$$、$$\rho=2$$、$$s^{\ast}=-5$$ |
| $$a(r),\ b(r)$$ | 需要・供給曲線 |

### A.5 家計・政府の実質化と実質金利汎関数（原論文の付録E.3, E.4）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　家計の実質予算制約への変換**〔使う仮定：A4〕

$$
\underbrace{\frac{da_{jt}}{dt}}_{\text{実質資産の変化}}\qquad=\qquad\underbrace{\frac{dA_{jt}/dt}{P_te^{gt}}}_{\text{名目の変化÷基準}}\qquad-\qquad\underbrace{(\pi_t+g)a_{jt}}_{\text{物価と成長の希釈}}\tag{81}
$$

> （式の意図・補足）$$a=A/(Pe^{gt})$$ を時間微分した。式 (3) の右辺を代入し、$$y_t=e^{gt}$$、$$r_t=i_t-\pi_t-g$$ を使うと式 (8) になる。

**Step 2　政府の実質予算制約への変換**〔使う仮定：A6〕

$$
\underbrace{\frac{db_t}{dt}}_{\text{実質債務の変化}}\qquad=\qquad\underbrace{\frac{dB_t/dt}{P_te^{gt}}}_{\text{名目の変化÷基準}}\qquad-\qquad\underbrace{(\pi_t+g)b_t}_{\text{希釈}}\tag{82}
$$

> （式の意図・補足）同様に式 (18) の右辺を代入すると式 (22) になる。

**Step 3　1階条件とオイラー型の式**〔使う仮定：A4〕

$$
\underbrace{u'(c_t)}_{\text{限界効用}}\qquad=\qquad\underbrace{\partial_av_t(a,z)}_{\text{資産の限界価値}}\tag{83}
$$

> （式の意図・補足）HJB (11) の1階条件（原論文の (E5)）。これを $$a$$ と $$t$$ で微分し、包絡線条件と合わせて次を得る（(E6)〜(E8)）。

$$
\underbrace{(\rho-r_t)\,u'(c_t)}_{\text{割引と金利の差}}\qquad=\qquad\underbrace{\sum_{z'\ne z}\lambda_{zz'}\bigl[u'(c_t(a,z'))-u'(c_t(a,z))\bigr]}_{\text{所得ジャンプ}}\qquad+\qquad\underbrace{u''(c_t)\bigl[\partial_tc_t+\varsigma_t\partial_ac_t\bigr]}_{\text{消費の変化}}\tag{84}
$$

> （式の意図・補足）非拘束（$$a>0$$）の家計について成り立つ（原論文の (E9)）。式 (83) の微分と包絡線条件から導出。次のStepで消費の期待変化に直す。

**Step 4　期待消費変化（道具T4）**〔使う仮定：A2〕

$$
\underbrace{\frac{\mathbb E[dc_j]}{dt}}_{\text{期待消費変化}}\qquad=\qquad\underbrace{\partial_ac\,\varsigma+\partial_tc}_{\text{連続変化}}\qquad+\qquad\underbrace{\sum_{z'\ne z_j}\lambda_{z_jz'}\bigl[c(a_j,z')-c(a_j,z_j)\bigr]}_{\text{ジャンプ}}\tag{85}
$$

> （式の意図・補足）原論文の (E11)〜(E12)。補償済みポアソン項は期待値で零。式 (84) の第3項と合わせて次のStepで消費成長率が出る。

**Step 5　非拘束家計の期待消費成長率**〔使う仮定：A4〕

$$
\underbrace{\frac{\mathbb E_t[dc_{jt}]}{c_{jt}}}_{\text{期待消費成長}}\qquad=\qquad\underbrace{\frac1\gamma(r_t-\rho)dt}_{\text{異時点間代替}}\qquad+\qquad\underbrace{\frac1\gamma\sum_{z'}\lambda_{z_jz'}\Bigl[\Bigl(\frac{c_t(a_j,z')}{c_{jt}}\Bigr)^{-\gamma}-1\Bigr]dt}_{\text{慎重さ}}\qquad+\qquad\underbrace{\sum_{z'}\lambda_{z_jz'}\Bigl[\frac{c_t(a_j,z')}{c_{jt}}-1\Bigr]dt}_{\text{ジャンプ}}\tag{86}
$$

> （式の意図・補足）式 (84) と (85) を組み合わせ、CRRAで $$u'/u''=-c/\gamma$$ を使って得る（原論文の (E13)→(E3)）。慎重さの項は、所得が不確実なほど消費成長を高める（予備的貯蓄）。

**Step 6　拘束家計の期待消費成長率**〔使う仮定：A3〕

$$
\underbrace{\frac{\mathbb E_t[dc_{jt}]}{c_{jt}}}_{\text{期待消費成長}}\qquad=\qquad\underbrace{\sum_{z'}\lambda_{z_jz'}\Bigl[\frac{c_t(0,z')}{c_{jt}}-1\Bigr]dt}_{\text{所得ジャンプ}}\tag{87}
$$

> （式の意図・補足）拘束時は税引後所得をそのまま消費するので消費は所得のジャンプだけで動く（原論文の (E14)〜(E15)）。

**Step 7　集計して消費総和が一定という条件を課す**〔使う仮定：A1, A4〕

$$
\underbrace{\frac{C_t^u}{\gamma}(r_t-\rho)}_{\text{異時点間代替}}\qquad+\qquad\underbrace{C_t^u\tilde{\mathbb E}_t^u\Bigl[\frac1\gamma\sum_{z'}\lambda_{z_jz'}\Bigl(\frac{c_t(a_j,z')}{c_{jt}}\Bigr)^{-\gamma}+\sum_{z'}\lambda_{z_jz'}\frac{c_t(a_j,z')}{c_{jt}}\Bigr]}_{\text{非拘束の予備的貯蓄}}\qquad+\qquad\underbrace{C_t^c\tilde{\mathbb E}_t^c\Bigl[\sum_{z'}\lambda_{z_jz'}\frac{c_t(a_j,z')}{c_{jt}}\Bigr]}_{\text{拘束家計}}\qquad=\qquad\underbrace{0}_{\text{総消費一定}}\tag{88}
$$

> （式の意図・補足）全家計の期待消費変化を積分すると、大数の法則と (29) により零（原論文の (E16)〜(E20)）。T3 で $$\sum_{z'\ne z}\lambda_{zz'}=-\lambda_{zz}$$ を使い、和を全 $$z'$$ に直した。

**Step 8　2次近似で慎重さの項を取り出す**〔使う仮定：A4〕

$$
\underbrace{\frac1\gamma\sum_{z'}\lambda_{z_jz'}\Bigl(\frac{c'}{c}\Bigr)^{-\gamma}+\sum_{z'}\lambda_{z_jz'}\frac{c'}{c}}_{\text{式の括弧}}\qquad\approx\qquad\underbrace{\frac{\gamma+1}{2}\sum_{z'}\lambda_{z_jz'}\Bigl(\frac{c'}{c}-1\Bigr)^2}_{\text{プルーデンス項}}\tag{89}
$$

> （式の意図・補足）T2 を $$x=c'/c$$ に適用し、T3（$$\sum_{z'}\lambda_{z_jz'}=0$$）で定数・1次項を消す（原論文の (E21) の直前）。これを (88) に代入すると式 (46) になる。

**確認**：Step 5 の式 (86) を、Step 3〜4 の式から導いた値と比べて一致することを表Bで確認する（道具の単独例）。

| 入力・使う道具 | 内容 |
|---|---|
| $$\gamma,\ \lambda,\ c,\ c'$$ | 2状態の単純な例（表B。基準値とは別） |
| T2, T3, T4 | 展開、零和、期待変化 |

### A.6 資産シェアの運動方程式（原論文の付録E.5）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　シェアの成長率**〔使う仮定：A3（$$a_t=b_t$$ の市場清算）〕

$$
\underbrace{\frac{d\omega_{jt}}{dt}}_{\text{シェアの変化}}\qquad=\qquad\underbrace{\omega_{jt}\,\frac{\dot a_{jt}}{a_{jt}}}_{\text{自分の資産の成長}}\qquad-\qquad\underbrace{\omega_{jt}\,\frac{\dot b_t}{b_t}}_{\text{総資産の成長}}\tag{90}
$$

> （式の意図・補足）$$\omega=a_j/a_t$$ と $$a_t=b_t$$ から（原論文の (E22)）。

**Step 2　式 (8)、(22) を代入**〔使う仮定：A6〕

$$
\underbrace{\frac{d\omega_{jt}}{dt}}_{\text{シェアの変化}}\qquad=\qquad\underbrace{\frac{z_{jt}-\tau^{\ast}(z_{jt})-c_{jt}+\omega_{jt}s^{\ast}}{b_t}}_{\text{貯蓄の変化÷債務}}\tag{91}
$$

> （式の意図・補足）利子項 $$r_ta_{jt}$$ と $$r_tb_t$$ が打ち消し、基礎的黒字 $$s^{\ast}$$ のシェア負担が残る（原論文の (E23)〜(E24)）。これを移流とする分布のKFEが式 (48)（(E25)〜(E27)）。

| 入力・使う道具 | 内容 |
|---|---|
| (8), (22) | 実質予算制約 |

### A.7 長期債の裁定（命題3、原論文の付録F.2）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　長期債の1階条件**〔使う仮定：A4〕

$$
\underbrace{q_t\,\partial_{A^s}v_t}_{\text{短期債の価値×価格}}\qquad=\qquad\underbrace{\partial_{A^l}v_t}_{\text{長期債の価値}}\tag{92}
$$

> （式の意図・補足）長期債への貯蓄 $$u=dA^l/dt$$ の1階条件（原論文の (F7)）。

**Step 2　包絡線条件の差から裁定式を得る**〔使う仮定：A4〕

$$
\underbrace{\bigl(q_ti_t-(\chi-\delta q_t)-\dot q_t\bigr)\,\partial_{A^l}v_t}_{\text{裁定の乖離×限界価値}}\qquad=\qquad\underbrace{0}_{\text{均衡}}\tag{93}
$$

> （式の意図・補足）$$A^l$$ と $$A^s$$ の包絡線条件の差を、(92) とその時間微分で整理（原論文の (F8)〜(F11)）。市場清算で $$\partial_{A^l}v_t>0$$ なので括弧が零となり、式 (58) を得る。

### A.8 実質金利反応ルール（原論文の付録D.1）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　ヌルクライン**〔使う仮定：A6〕

$$
\underbrace{r\,(b-\phi_r)}_{\text{金利×調整債務}}\qquad=\qquad\underbrace{(b^{\ast}-\phi_r)\,r^{\ast}}_{\text{定数}}\tag{94}
$$

> （式の意図・補足）ルール (40) を (22) に入れ、$$db=0$$、$$s^{\ast}=r^{\ast}b^{\ast}$$ を使う。これを $$r$$ について解いたのが式 (41)。

**Step 2　ヌルクラインの傾き**〔使う仮定：なし（純粋な微分）〕

$$
\underbrace{\frac{dr}{db}}_{\text{傾き}}\qquad=\qquad\underbrace{-\frac{(b^{\ast}-\phi_r)\,r^{\ast}}{(b-\phi_r)^2}}_{\text{式(null)の微分}}\tag{95}
$$

> （式の意図・補足）原論文の (D4)。$$b^{\ast}\gt\phi_r$$ かつ $$r^{\ast}\lt0$$ なら正で、右上がりの曲線になる。

**Step 3　局所安定性の係数**〔使う仮定：A8〕

$$
\underbrace{r^{\ast}+(b^{\ast}-\phi_r)\,r'(b^{\ast})}_{\text{係数}}\qquad\gt\qquad\underbrace{0}_{\text{不安定}}\tag{96}
$$

> （式の意図・補足）原論文の (D7)〜(D9)。定常状態がただ1つなら需要曲線がヌルクラインを下から切るので係数が正で、局所的に不安定（これが物価水準の局所決定性）。$$b_0\ne b^{\ast}$$ の経路は、債務が下方なら借入制約、上方なら横断性を破る。

### A.9 パレート順序・高資産の消費下限・爆発排除（原論文の付録E.1, E.2, E.6）

数値例は、[A.10 の表B](#examples) にある。

**Step 1　資産需要がゼロになる金利の存在（E.1）**：金利が $$-\infty$$ に近づくと $$(\rho-r)u'(c)$$ が発散し、すべての家計の貯蓄率が負になる。よって $$a(r)=0$$ となる有限の $$\underline r$$ がある（式 (43)）。

**Step 2　高い金利の定常状態のパレート優位（E.2）**〔使う仮定：A6〕

$$
\underbrace{da_{jt}}_{\text{追加の資産増加}}\qquad=\qquad\underbrace{\bigl[(r_H^{\ast}-r_L^{\ast})\,a_{jt}\bigr]dt}_{\text{金利差×資産}}\tag{97}
$$

> （式の意図・補足）同じ所得ショック列で低い金利 $$r_L^{\ast}$$ の消費計画を高い $$r_H^{\ast}$$ でも実現できるときの貯蓄の差（原論文の (E2)）。黒字と税・移転は金利に依存しないので、高い金利は全家計の予算集合を広げる。

**Step 3　消費・資産比率の閉形式（E.6、補題1）**〔使う仮定：A4〕

$$
\underbrace{\psi_t}_{\text{消費・資産比率}}\qquad=\qquad\underbrace{\Bigl[\int_t^{\infty}e^{-\int_t^s\theta_udu}ds\Bigr]^{-1}}_{\text{割引積分の逆数}}\qquad\in\qquad\underbrace{[\theta,\bar\theta]}_{\text{範囲}}\tag{98}
$$

> （式の意図・補足）原論文の (E32)。$$\theta_u=[\rho-(1-\gamma)r_u]/\gamma$$、$$\theta=\rho\min\{1,\gamma^{-1}\}$$、$$\bar\theta=\rho\max\{1,\gamma^{-1}\}$$。道具T5の閉形式の係数で、$$\dot\psi_t=\psi_t(\psi_t-\theta_t)$$ を満たす。

**Step 4　高資産での消費の下限**〔使う仮定：A4〕

$$
\underbrace{c_t(a,z)}_{\text{消費}}\qquad\ge\qquad\underbrace{\psi\,a}_{\text{資産の一定割合}}\qquad\text{for}\ a\ge\bar A\tag{99}
$$

> （式の意図・補足）補題1（原論文の (E31)）。資産が十分大きい家計は少なくとも一定割合 $$\psi\in(0,\theta)$$ を消費する。横断性条件の直観（資源を残さない）に対応する。

**Step 5　実質債務の上方爆発の排除**〔使う仮定：A4, A6〕

$$
\underbrace{\int_{j}c_{jt}\,dj}_{\text{総消費}}\qquad\ge\qquad\underbrace{\psi\,(a_t-\bar A)}_{\text{高資産家計の消費}}\tag{100}
$$

> （式の意図・補足）原論文の (E35)。低資産の家計の資産は高々 $$\bar A$$ であることと式 (99) から。

$$
\underbrace{a_t}_{\text{集計資産}}\qquad\le\qquad\underbrace{\bar A}_{\text{低資産の上限}}\qquad+\qquad\underbrace{\frac{1-x^{\ast}}{\psi}}_{\text{消費制約の上限}}\tag{101}
$$

> （式の意図・補足）財市場の清算 (29) で総消費が $$1-x^{\ast}$$ なので、式 (100) から集計資産に上限がつく（原論文の (E36)）。市場清算 (28) により $$b_t$$ は上方に爆発できない。下方は $$b_t\ge0$$ で排除される。

| 入力・使う道具 | 内容 |
|---|---|
| T5 | CRRAの閉形式価値関数 |
| (29), (28) | 市場清算 |

### A.10 共通基準設例と全数式の具体的計算 {#examples}

以下の基準設例値を用いて、全数式の具体的計算を行う。異質的家計経済（HA）の分布を要する式は数値解が必要なので対象外とし、HAの較正値（原論文の表1）と、BIU経済の原論文の例（図1：例S、図2：例D）を基準にする。例Dの $$\rho=2$$ は図2から、図3のルール $$\phi_r=-1$$ は図3から採り、図3の $$\rho$$ は本記事による補足（例Dと同じ）。

| 記号・項目 | 意味 | 基準設例値 |
|---|---|---|
| $$g,\ \gamma,\ \rho$$ | 成長率、危険回避度、調整割引率（HA較正） | $$g=0.02,\ \gamma=1,\ \rho=0.053$$ |
| $$s^{\ast},\ b^{\ast},\ x^{\ast}$$ | 基礎的黒字、債務産出比率、政府支出（HA較正） | $$s^{\ast}=-0.02,\ b^{\ast}=1.03,\ x^{\ast}=0.14$$ |
| $$\tau_0,\ \tau_1$$ | 移転、比例税率（$$\tau(z)=-\tau_0+\tau_1z$$） | $$\tau_0=0.20,\ \tau_1=0.32$$ |
| $$z_k,\ m_k$$ | 禀賦シェアと質量（仮設。原論文は値を示さない） | $$z=(0.4,0.8,1.0,1.2,1.6),\ m=(0.1,0.25,0.3,0.25,0.1)$$ |
| $$i^{\ast},\ \theta_m,\ \phi_m$$ | 名目金利、ルールの係数（仮設） | $$i^{\ast}=0.026,\ \theta_m=0.5,\ \phi_m=1.5$$ |
| 例S：$$\xi,\ \rho,\ s^{\ast}$$ | BIU黒字の例（図1） | $$\xi=-15e^{-0.4a},\ \rho=4,\ s^{\ast}=10$$ |
| 例D：$$\xi,\ \rho,\ s^{\ast}$$ | BIU赤字の例（図2） | $$\xi=-40e^{-0.3a},\ \rho=2,\ s^{\ast}=-5$$ |
| $$r,\ \pi$$（結果） | HAの実質金利、インフレ | $$r=-0.01942,\ \pi=0.02542$$ |
| $$r^{\ast},\ b^{\ast}$$（結果、例S） | 定常実質金利、債務 | $$2.6636,\ 3.7544$$ |
| $$r_H,\ b_H,\ r_L,\ b_L$$（結果、例D） | 上・下の定常状態 | $$-1.1112,\ 4.4997,\ -7.9325,\ 0.6303$$ |
| $$d_{\max}$$（結果、例D） | 最大赤字 | $$9.247$$ |

**表A：本文の式の計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) シェアの総和 | $$\sum_km_kz_k=0.04+0.20+0.30+0.30+0.16$$ | $$1.000$$ | 仮設の5状態分布（質量 0.10, 0.25, 0.30, 0.25, 0.10）で総和が 1 に一致し、式の規格化どおり |
| (2) 目的関数 | — | 対象外 | 無限期間の期待値で、価値関数の数値解が必要なため |
| (3) 名目予算制約 | $$iA+(z-\tau)Py-P\tilde c=0.026\times0.7+0.88\times1.3e^{0.1}-1.3\times0.9e^{0.1}$$ | $$dA/dt=-0.0105$$ | 仮設（$$A=0.7,\ P=1.3,\ t=5,\ z=1,\ \tilde c=0.9e^{0.1}$$）。支出が所得を上回り名目資産が減る向きに働く |
| (4) インフレ率の定義 | $$dP/dt=\pi P=0.025\times1.3$$ | $$0.0325$$ | 仮設の $$\pi=0.025$$ で物価が正の率で上昇し、定義どおり |
| (5) 実質資産 | $$a=0.7/(1.3e^{0.1})$$ | $$a=0.48722$$ | 名目 0.7 が物価と成長で割られ 0.487 に縮み、希釈の意図どおり |
| (6) 実質消費 | $$c=0.9e^{0.1}/e^{0.1}$$ | $$c=0.9$$ | 成長トレンドが除かれ、消費が 0.9 に戻る |
| (7) 実質利子率 | $$r=0.026-0.025-0.02$$ | $$r=-0.019$$ | $$r\lt0$$（$$r\lt g$$ に当たる）で、恒常赤字の領域に入る。較正値 $$s^{\ast}/b^{\ast}=-0.0194$$ に近い |
| (8) 実質予算制約 | $$ra+z-\tau-c=-0.019\times0.4872+0.88-0.9$$ | $$da/dt=-0.029257$$ | 名目式から換算した値 -0.029257 と一致し、変換の意図どおり |
| (9) 資産シェアの総和 | $$\sum_km_k\omega_k=0.02+0.20+0.30+0.30+0.18$$ | $$1.000$$ | 仮設のシェア $$(0.2,0.8,1.0,1.2,1.8)$$ で総和が 1 に一致 |
| (10) 調整割引率 | $$\rho=0.053-(1-1)\times0.02$$ | $$\rho=0.053$$ | $$\gamma=1$$ では $$
ho=	ilde
ho$$ で、補正が消える |
| (11) HJB方程式 | — | 対象外 | 価値関数の数値解（格子上の反復）が必要なため |
| (12) 借入制約の境界条件 | $$(z-\tau(z))^{-\gamma}=0.472^{-1}$$（$$z=0.4$$） | $$\ge2.119$$ | 最低所得状態で下限 2.119 を持ち、$$\tau(z)\lt z$$（0.472 > 0）で定義される |
| (13) 消費関数 | $$(\partial_av)^{-1/\gamma}=(0.0415^{-2}\cdot2^{-2})^{-1/2}$$（道具の単独例） | $$0.083$$ | $$\psi w=0.0415\times2=0.083$$ と一致し、消費関数の意図どおり |
| (14) 貯蓄関数 | $$ra+z-\tau-c=-0.019\times0.5+0.88-0.9$$ | $$\varsigma=-0.0295$$ | 仮設（$$a=0.5,\ c=0.9$$）で消費が所得を上回り資産が減る |
| (15) 横断性（有界性）条件 | — | 対象外 | $$T\to\infty$$ の極限で、価値関数の解が必要なため |
| (16) KFE | — | 対象外 | 分布の偏微分方程式で、数値解が必要なため |
| (17) シェア分布との関係 | — | 対象外 | 分布の関数形（数値解）が必要なため |
| (18) 名目政府予算制約 | $$iB-(T-x)Py=0.026\times1.03-(0.12-0.14)$$ | $$dB/dt=0.04678$$ | 赤字（$$T-x=-0.02$$）と利払いで名目債が増える向きに働く |
| (19) 純税収比率 | $$\sum_km_k\tau(z_k)=-0.20+0.32\times\sum m_kz_k$$ | $$T=0.12$$ | $$\tau(z)=-\tau_0+\tau_1z$$（$$\tau_0=0.20,\ \tau_1=0.32$$）で 0.12。移転が税収を相殺 |
| (20) 基礎的黒字比率 | $$T-x=0.12-0.14$$ | $$s=-0.02$$ | 原論文の較正値 $$s^{\ast}=-2.0\%$$ に一致 |
| (21) 実質債務 | $$b_0=B_0/P_0=1.03/1$$ | $$b_0=1.03$$ | 仮設 $$B_0=1.03,\ P_0=1$$ で債務産出比率 1.03（較正値） |
| (22) 実質政府予算制約 | $$rb-s=(-0.019417)(1.03)-(-0.02)$$ | $$db/dt=0.0000$$ | 較正値 $$r=s^{\ast}/b^{\ast}$$ で債務が一定になり、定常の条件を満たす |
| (23) 一般的な財政ルール | — | 対象外 | 関数形が未指定の一般形のため（具体形は式 (40)） |
| (24) テイラー型ルール | $$-0.5[0.026-0.026-1.5(0.025417-0.025)]$$ | $$di/dt=0.000313$$ | 仮設（$$\theta_m=0.5,\ \phi_m=1.5,\ \bar\imath=0.026,\ \bar\pi=0.025$$）。インフレが目標超で金利が上がる向き |
| (25) 初期物価水準 | $$P_0=B_0/b_0=1.03/1.03$$ | $$P_0=1$$ | 仮設の $$B_0=b_0$$ で物価 1 に基準化される |
| (26) インフレ経路 | $$\pi=0.026-(-0.019417)-0.02$$ | $$\pi=0.02542$$ | 原論文の較正値 2.5% に近い（2.54%。実質金利 0.1% の丸めによる差） |
| (27) インフレのODE | $$-0.5[0.025417-1.5(0.000417)-0.019417-0.006]$$ | $$d\pi/dt=0.000313$$ | 実質金利が一定なので式 (24) の $$di/dt$$ と一致 |
| (28) 資産市場の清算 | $$a=b=1.03$$ | $$1.03=1.03$$ | 家計資産と政府債務が一致（較正値） |
| (29) 財市場の清算 | $$1-x^{\ast}=1-0.14$$ | $$0.86$$ | 総消費が産出の 86%。政府支出 14% を除く |
| (30) BIU家計の目的関数 | — | 対象外 | 無限期間の積分で、解は式 (31) で与えられるため |
| (31) BIUのオイラー方程式（例S） | $$r=\rho-\xi'(a^{\ast})=4-6e^{-0.4\times3.7544}$$ | $$r^{\ast}=2.6636$$ | 便宜収益の分だけ金利が割引率 4 を下回り、式の意図どおり |
| (32) BIUの横断性条件 | $$e^{-4T}\times3.7544$$（$$T=10$$） | $$1.60e-17$$ | 定常資産は一定で、割引後は 0 に収束 |
| (33) 債務供給曲線（例S） | $$b(r^{\ast})=10/2.6636$$ | $$b^{\ast}=3.7544$$ | 需要側の $$a^{\ast}=3.7544$$ と一致し、需要・供給の交点を確認 |
| (34) 命題1：物価水準 | $$P_0=B_0/b^{\ast}=2.0/3.7544$$ | $$P_0=0.5327$$ | 仮設 $$B_0=2.0$$。実質債務が一意なので物価が一意に決まる |
| (35) 命題1：インフレ | $$\pi=i^{\ast}-r^{\ast}=3.0-2.6636$$ | $$\pi=0.3364$$ | 仮設 $$i^{\ast}=3.0$$。名目金利と実質金利でインフレが決まる |
| (36) 黒字の恒久的低下（$$\Delta_s=0.3$$） | $$P_0/\Delta_s$$（RA）、$$\pi'=i^{\ast}-r'$$（BIU） | $$3.333P_0$$、BIUの新定常：$$r'=1.4211,\ b'=2.1110$$ | RAでは物価が 3.33 倍に跳び、BIUでは金利が 2.66 から 1.42 に下がり、$$i^{\ast}$$ 固定で $$\pi$$ が 0.336 から 1.579 に上がる |
| (37) ヘリコプターマネー（$$\Delta_B=0.14$$） | $$P_0'=1.14\times0.5327,\ b'=B_0'/P_0'=2.28/0.6073$$ | $$P_0'=0.6073,\ b'=3.7544$$ | 実質債務が 3.7544 のまま変わらず、物価だけが 14% 上がる（中立性） |
| (38) 定常点まわりの線形化（例D） | $$r'(b^{\ast})b^{\ast}+r^{\ast}$$（上、下の定常状態） | $$3.0886$$（上）、$$-6.0543$$（下） | 上の定常状態で正（不安定）、下で負（安定）で、式の意図どおり |
| (39) 最大赤字の接点（例D） | $$a'(r)r/a(r)$$（$$r=-4.1207$$） | $$-1.0000$$、最大赤字 $$9.247$$ | 弾力性が $$-1$$ になる点で赤字が最大（約 9.25）。赤字 5 では交点が 2 つ、赤字 15 では交点なし |
| (40) 実質金利反応ルール（例D） | $$s=-5+(-1)(r-r^{\ast})$$（$$r=r^{\ast}-1$$） | $$s=-4$$ | 金利が 1 下がると赤字が 5 から 4 に縮み、式の意図どおり。（$$\rho=2$$ は本記事による補足） |
| (41) ヌルクライン（例D） | $$(b^{\ast}-\phi_r)r^{\ast}/(b-\phi_r)$$（$$b=6$$） | $$r=-0.8730$$ | $$b=b^{\ast}$$ では $$r^{\ast}=-1.1112$$ を通り、$$b=6$$ では −0.873 と右上がり |
| (42) 定常資産需要の定義 | — | 対象外 | 定常分布の数値解（資産分布）が必要なため |
| (43) 需要ゼロの金利（BIU版で代用） | $$a_{\text{BIU}}(r)=-\ln((2-r)/12)/0.3$$（$$r=\rho-\xi'(0)=-10$$） | $$0$$ | $$r=-10$$ で資産需要が 0 になり、需要ゼロの金利が存在する意図どおり（HA経済そのものは対象外） |
| (44) 定常均衡の条件（例D） | $$a(r)=s^{\ast}/r$$（2つの根） | 上：$$r_H=-1.1112,\ a=b=4.4997$$。下：$$r_L=-7.9325,\ a=b=0.6303$$ | 2つの定常状態で需要と供給が一致。高債務・高金利側が上（Pareto優位） |
| (45) 消費関数の状態依存 | — | 対象外 | 分布を含む状態空間の数値解が必要なため |
| (46) 実質金利汎関数 | — | 対象外 | 集計モーメント $$\tilde{\mathbb E}$$ が分布の数値解から決まるため（玩具の例は表B） |
| (47) 実質金利の写像 | — | 対象外 | 式 (46) の数値解が必要なため |
| (48) シェア分布のPDE | — | 対象外 | 分布の数値解が必要なため（運動の核は表B のA.6） |
| (49) 実質債務の運動方程式 | $$rb-s^{\ast}=(-0.019417)(1.03)+0.02$$ | $$0.0000$$ | 較正した定常状態で債務が動かず、式 (22) と同じ値 |
| (50) 離散化したシェア分布 | — | 対象外 | 数値解（格子）が必要なため |
| (51) 離散化した債務 | — | 対象外 | 数値解が必要なため |
| (52) ヤコビ行列 | — | 対象外 | ヤコビ行列の固有値は数値解が必要なため（スカラー部分は式 (53)） |
| (53) 債務の局所動学（例D） | $$b^{\ast}[1/a'(r^{\ast})-1/b'(r^{\ast})]$$（上、下） | $$3.0886$$（上）、$$-6.0543$$（下） | 式 (38) の係数と一致し、傾きで書き直した意図どおり |
| (54) 借入限度 | $$\tilde a_5=y_0e^{0.02\times5}\times(-0.1)$$ | $$-0.1105$$ | 仮設 $$\underline a=-0.1$$。限度が成長とともに拡大し、$$a_{jt}\ge-0.1$$ に対応 |
| (55) 借入あり境界条件 | $$(0.472+(-0.0194+0.16)(-0.1))^{-1}$$（$$z=0.4$$） | $$\ge2.184$$ | 借入の楔 $$\vartheta=0.16$$（表1）で限界効用が 2.119 から 2.184 に高まる |
| (56) 長期債つき政府予算制約 | $$0.026\times0.6+(0.04-0.2\times0.177)\times0.5+0.02$$ | $$dB^s+qdB^l=0.0379$$ | 仮設の保有額（0.6, 0.5）、$$\chi=0.04,\ \delta=0.2$$。赤字と利払いで債務が増える |
| (57) 長期債つき家計予算制約 | $$0.026\times0.3+(0.04-0.2q)\times0.2+0.88-0.9$$ | $$dA^s+qdA^l=-0.0113$$ | 仮設の保有額（0.3, 0.2）。消費が所得を上回り資産が減る |
| (58) 短期債と長期債の裁定 | $$\dot q/q+(\chi-\delta q)/q$$（$$q=\chi/(i+\delta)=0.177$$） | $$0+0.026=0.026$$ | 定常の価格で長期債の収益率が短期名目金利 0.026 に一致 |
| (59の1行目) 主要式1：需要＝供給（例D） | $$a(r_H)=s^{\ast}/r_H$$ | $$4.4997=4.4997$$ | 両辺が一致（式 (44) と同じ） |
| (59の2行目) 主要式2：接点の弾力性 | $$a'(r)r/a(r)$$ | $$-1.0000$$ | 接点で $$-1$$ を確認（式 (39) と同じ） |
| (59の3行目) 主要式3：物価水準 | $$P_0=B_0/b_0$$ | $$P_0=0.5327$$ | 式 (34) と同じ値（例S） |
| (59の4行目) 主要式4：インフレ | $$\pi=i-r-g$$（$$g=0$$） | $$\pi=0.3364$$ | 式 (35) と同じ値（例S） |
| (59の5行目) 主要式5：債務の局所動学 | $$b^{\ast}[\cdots]$$ | $$3.0886$$（上）、$$-6.0543$$（下） | 式 (53) と同じ値。上で不安定、下で安定 |

**表B：付録の道具と導出の式の計算**

| 対象 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| T1 割引現在価値（道具の単独例） | $$s=1,\ \rho=0.05,\ T=200$$：$$s(1-e^{-\rho T})/\rho$$ | $$19.999$$（$$s/\rho=20$$） | $$T\to\infty$$ で 20 に近づき、公式の意図どおり |
| T2 テイラー展開（道具の単独例） | $$x=1.1,\ \gamma=2$$：$$1.1^{-2}$$ と $$1-2(0.1)+3(0.01)$$ | $$0.8264$$ 対 $$0.8300$$（差 0.0036） | 2次近似の誤差は約 0.4%で、近似として許容できる |
| T3 遷移率の零和（道具の単独例） | $$\lambda_{12}=0.3,\ \lambda_{13}=0.2,\ \lambda_{11}=-0.5$$ | $$0.5=-(-0.5)$$ | 流出率の和が対角要素の符号反転に等しい |
| T4 ポアソンの期待変化（道具の単独例） | $$\partial_ac\,\varsigma+\lambda(c'-c)=0.1\times(-0.0295)+0.5\times0.1$$ | $$0.0471$$ | ジャンプ項（0.05）が期待消費変化を支配 |
| T5 CRRAの閉形式（道具の単独例） | $$c=(\psi^{-2}w^{-2})^{-1/2}$$（$$\psi=0.0415,\ w=2$$） | $$0.083=\psi w$$ | 消費方策が $$\psi w$$ と一致 |
| A.2 Step 1（式 (65)） | $$(r-\rho)/\gamma=(0.03-0.05)/2$$ | $$-0.01$$ | 金利が割引率より低いと消費が減る向き |
| A.2 Step 2（式 (66)） | $$c$$ 一定 $$\Rightarrow(r-\rho)/\gamma=0$$ | $$r=\rho=0.05$$ | 消費が一定のとき金利が割引率に一致 |
| A.2 Step 3（式 (67)） | $$s=0.02,\ \rho=0.05,\ T=20,\ b_T=0.4$$：$$0.2528+e^{-1}\times0.4$$ | $$0.2528+0.1472=0.4000$$ | 両辺が 0.4 で一致（右辺 $$b_0=0.4$$） |
| A.2 Step 4（式 (68)） | $$0.4(1-e^{-10})$$（$$T=200$$） | $$0.39998\to0.4=s/\rho$$ | 極限で $$s^{\ast}/\rho$$ に収束 |
| A.2 確認 | RA較正：$$b_0=s^{\ast}/\rho=0.02/0.01942$$ | $$1.03$$ | 表Aの式 (21) の債務 1.03 と一致 |
| A.3 Step 1（式 (69)） | $$\rho-\xi'(s^{\ast}/r^{\ast})=4-6e^{-0.4\times3.7544}$$ | $$2.6636=r^{\ast}$$ | 両辺が 2.6636 で一致 |
| A.3 Step 1（式 (70)） | $$\xi''(a^{\ast})s^{\ast}/r^{\ast2}$$ | $$-0.7535\lt0$$ | 右辺が減少で、交点が1つ |
| A.3 Step 2（式 (71)） | $$I(0.01),\ I(100),\ I(r^{\ast})$$ | $$3.99,\ -101.76,\ 0.0000$$ | 符号が正から負に変わり、根が $$r^{\ast}$$ にある |
| A.3 Step 3（式 (72)） | $$\dot a$$（$$a=b^{\ast}-0.5,\ b^{\ast},\ b^{\ast}+1$$） | $$-2.295,\ 0.000,\ 4.758$$ | 定常点より上で増え、下で減る |
| A.3 Step 3（式 (73)） | $$\dot a/a$$（$$a=b^{\ast}+1$$） | $$1.0008$$ | 正の成長率で、上方では債務が増え続ける |
| A.3 Step 4（式 (74)） | $$K$$ の被積分関数 $$\xi'(a)+s^{\ast}/a$$（$$a=b^{\ast}+1$$） | $$2.9992\gt0$$ | 被積分関数が正で $$K$$ が増加 |
| A.3 Step 4（式 (75)） | $$\dot a$$ と $$\frac12(\rho-\epsilon)a$$（$$a=50,\ \epsilon=\xi'(50)$$） | $$190.00\ge100.00$$ | 大きな $$a$$ で指数成長の下限が成り立つ |
| A.3 Step 4（式 (76)） | $$\xi'(5)$$ と $$(|\xi(5)|+|\xi(0)|)/5$$ | $$0.8120\le3.4060$$ | 不等号が成り立つ |
| A.3 確認 | $$P_0=B_0/b^{\ast}$$（表A式 (34) と比較） | $$0.5327$$ | 導出の最終式の値が表Aと一致 |
| A.4 Step 1（式 (77)） | $$r'(b^{\ast})b^{\ast}+r^{\ast}$$（上、下） | $$3.0886,\ -6.0543$$ | 上で正、下で負 |
| A.4 Step 2（式 (78)） | $$1/b'(r_H)$$ と $$-r_H/b_H$$ | $$0.24695=0.24695$$ | 両辺が一致 |
| A.4 Step 3（式 (79)） | $$b^{\ast}[1/a'-1/b']$$（上、下） | $$3.0886,\ -6.0543$$ | 式 (77) の値と両方で一致 |
| A.4 Step 4（式 (80)） | $$a'(r)$$ と $$b'(r)=-s/r^2$$（接点 $$r=-4.1207,\ s=-9.2473$$） | $$0.5446=0.5446$$ | 接点で傾きが一致 |
| A.4 確認 | $$a'(r)r/a(r)$$ と赤字 15 の交点 | $$-1.0000$$、赤字15：$$\max(a-b)=-1.1480\lt0$$ | 接点で $$-1$$。赤字 15 では交点がなく均衡なし（命題2(1)） |
| A.5 Step 1（式 (81)） | $$\frac{-0.010534}{1.3e^{0.1}}-0.045\times0.48722$$ | $$-0.029257$$ | 式 (8) の値 −0.029257 と一致 |
| A.5 Step 2（式 (82)） | $$0.04678-(0.025417+0.02)\times1.03$$ | $$0.0000$$ | 式 (22) の値（0）と一致 |
| A.5 Step 3（式 (83)） | $$u'(c)=0.083^{-2}$$ と $$\partial_aV=\psi^{-2}w^{-2}$$ | $$145.16=145.16$$ | 1階条件の両辺が一致（道具T5） |
| A.5 Step 3（式 (84)） | $$(\rho-r)u'$$ と $$\lambda[u'(c')-u'(c)]+u''(\cdots)$$（$$\gamma=2,\ c=1,\ c'=1.1$$） | $$0.0200=-0.0868+0.1068$$ | 両辺が 0.0200 で一致（道具の単独例） |
| A.5 Step 4（式 (85)） | $$E[dc]/dt=-0.0534+0.05$$ | $$-0.0034$$ | T4 の期待変化が式 (86) と一致 |
| A.5 Step 5（式 (86)） | $$(r-\rho)/\gamma+\frac\lambda\gamma(x^{-\gamma}-1)+\lambda(x-1)$$（$$x=1.1$$） | $$-0.0034$$ | 式 (84) から導いた値 −0.0034 と一致 |
| A.5 Step 6（式 (87)） | $$\lambda(c'/c-1)=0.5\times0.1$$ | $$0.05$$ | 拘束家計の期待成長が所得ジャンプの分だけ |
| A.5 Step 7（式 (88)） | $$\frac{C^u}{\gamma}(r-\rho)+\cdots$$（$$C^u=0.8,\ C^c=0.2$$、式を $$r$$ について解く） | $$r=-0.0232$$、左辺 $$=0.0000$$ | 玩具の集計で左辺が 0 になる金利が決まる（道具の単独例） |
| A.5 Step 8（式 (89)） | $$x=1.1,\ \gamma=2,\ \lambda=0.5$$：厳密値と近似値 | $$0.00661$$ 対 $$0.00750$$（差 0.0009） | 2次近似が厳密値に近い |
| A.5 確認 | 式 (86) の2つの導出（E13 経由と直接） | $$-0.003388=-0.003388$$ | 一致（道具の単独例） |
| A.6 Step 1（式 (90)） | $$\omega[\dot a_j/a_j-\dot b/b]$$（$$b=1.0,\ \omega=0.5$$） | $$-0.0300$$ | 式 (91) の値と一致 |
| A.6 Step 2（式 (91)) | $$(z-\tau-c+\omega s^{\ast})/b=(0.88-0.9-0.01)/1$$ | $$-0.0300$$ | 利子項が打ち消され −0.03 で、式 (90) と一致 |
| A.7 Step 1（式 (92)) | $$q\,\partial_{A^s}v$$ と $$\partial_{A^l}v$$（$$q=0.177,\ \partial_{A^s}v=3.0$$） | $$0.531=0.531$$ | 仮設の限界価値で両辺が一致 |
| A.7 Step 2（式 (93)) | $$qi-(\chi-\delta q)-\dot q$$（$$\dot q=0$$） | $$0.0046018-0.0046018=0$$ | 定常の価格で乖離が 0 |
| A.8 Step 1（式 (94)) | $$r(b-\phi_r)$$ と $$(b^{\ast}-\phi_r)r^{\ast}$$（$$b=6$$） | $$-6.1112=-6.1112$$ | 両辺が一致（例D） |
| A.8 Step 2（式 (95)) | $$-(b^{\ast}-\phi_r)r^{\ast}/(b^{\ast}-\phi_r)^2$$ | $$0.2020\gt0$$ | $$b^{\ast}\gt\phi_r,\ r^{\ast}\lt0$$ で傾きが正 |
| A.8 Step 3（式 (96)) | $$r^{\ast}+(b^{\ast}-\phi_r)r'(b^{\ast})$$ | $$4.0220\gt0$$ | 不安定で、ルール下の交点は1つ（根の数 1） |
| A.9 Step 2（式 (97)) | $$(r_H-r_L)a_j=(-1.1112+7.9325)\times0.5$$ | $$3.411\ge0$$ | 高い金利で資産の増加が非負（例Dの2つの金利） |
| A.9 Step 3（式 (98)) | $$\theta_u=(0.053+0.03)/2,\ \theta,\ \bar\theta$$ | $$0.0265\le0.0415\le0.053,\ \dot\psi=0$$ | 範囲に入り、定数金利で $$\dot\psi=0$$（道具の単独例） |
| A.9 Step 4（式 (99)) | $$c=\psi a$$ と $$\psi a$$（$$a=50,\ \psi=0.02$$ を下限に） | $$2.075\ge1.000$$ | 高資産での消費が下限を上回る（道具の単独例） |
| A.9 Step 5（式 (100)) | $$\int c=0.86$$ と $$\psi(a_t-\bar A)$$（$$a_t=40,\ \bar A=10$$） | $$0.86\ge0.60$$ | 総消費が下限を上回る（仮設） |
| A.9 Step 5（式 (101)) | $$\bar A+(1-x^{\ast})/\psi=10+0.86/0.02$$ | $$a_t\le53$$ | 仮設の $$\bar A=10,\ \psi=0.02$$ で集計資産に上限がつく |
| A.9 確認 | 較正値 $$a_t=b_t=1.03$$ と上限 53 | $$1.03\le53$$ | 較正した債務は上限の内側 |

> 設例の読み方：検算した式は、定常条件、予算制約の換算、導出の前後（両辺が一致したもの）。仮設の入力は、禀賦シェア、$$B_0,\ P_0,\ i^{\ast}$$、長期債の保有額、玩具の例。分布・価値関数の数値解が要る式（HJB、KFE、PDE、ヤコビ行列、実質金利汎関数など）は対象外とした。

### A.11 サージェント12の教訓による総合レビュー {#sargent-review}

（本記事による評価。原論文の主張ではない）

| 教訓 | 判定 | 論文での現れ方（根拠） | 確認すべき点 |
|---|---|---|---|
| L1 実行可能性 | 整合 | 市場清算 (28)、(29)、政府予算制約 (22) | 債務が正（$$b\ge0$$）の範囲に限る |
| L2 トレードオフ | 整合 | 赤字拡大で $$r^{\ast},\ b^{\ast}$$ が低下、最大赤字 (39) | 財政余地と社会保険の厚生上の比較はない |
| L3 私的情報 | 整合 | 個人所得リスクが保険不能（A1, A3）（本記事による補足） | 保険不能の原因（私的情報）は明示されない |
| L4 誘因への反応 | 整合 | 家計は金利・税に貯蓄で反応（式 (11)、(13)） | 基本モデルは労働供給を固定（A2） |
| L5 平等と効率 | 緊張 | 税は禀賦シェアへの課税で歪みがない（A2, 式 (19)） | 再分配の歪み（超過負担）が評価されない |
| L6 均衡 | 整合 | 最適反応と市場清算で均衡を定義（定義1、式 (28)） | 再分配への反応は MPC の異質性で織り込む |
| L7 約束の信憑性 | 緊張 | 定数の基礎的黒字へのコミット（A6、式 (23)） | 事後にルールを守る誘因は内生でない |
| L8 政府・有権者の誘因 | 緊張 | 能動的ルールが債務の爆発を「脅し」に使う（A6） | 政府の履行は仮定で、誘因から導かれない |
| L9 世代間の費用移転 | 該当なし | 家計は無限期間で世代がない（A4） | — |
| L10 政府支出の最終負担 | 整合 | 政府予算制約 (18)、(22)、物価の跳び (25) | 負担は名目債保有者と納税者に分かれる |
| L11 ただ乗り | 該当なし | 政府支出は無駄な支出（$$x_t$$）で公共財の供給はない | — |
| L12 価格の情報集約 | 該当なし | 完全予見で情報問題がない（A4） | — |

**総合評価**：整合 6件／緊張 3件／該当なし 3件（合計12件）。この論文の結論に最も効くのは L8 と L7 で、赤字下の物価水準の決定は、時間不変の財政ルールが履行されるという仮定（A6）に依存する。L5 も効く：税・移転の再分配効果を歪みなしに評価しているため、最大赤字の差（移転と減税）が歪みの費用を含まない。4.2 に L5, L7, L8 に対応する行を置いた。

### A.12 著者について

**Greg Kaplan（グレッグ・カプラン）**
- **アカデミックな経歴**: 原稿の所属は、シカゴ大学 Kenneth C. Griffin Department of Economics、e61 Institute、NBER。学位・職歴の詳細は本記事では確認できた範囲に限る。
- **主要な研究分野**: マクロ経済学、異質的家計モデル、消費と財政・金融政策。
- **評判・学術的貢献**: Kaplan & Violante (2014, *Econometrica*)「財政刺激給付に対する消費反応のモデル」、Kaplan, Moll & Violante (2018, *American Economic Review*)「HANKによる金融政策」の共著者。

**George Nikolakoudis（ジョージ・ニコラクーディス）**
- **アカデミックな経歴**: 2026年原稿の所属はイェール大学経済学部（NBERの2023年版ではプリンストン大学の所属）。経歴の詳細は確認できなかった。
- **主要な研究分野**: 財政・金融政策とマクロ経済学（本論文の分野）。
- **評判・学術的貢献**: 確認できた範囲では、本論文が主要な業績。

**Giovanni L. Violante（ジョヴァンニ・L・ヴィオランテ）**
- **アカデミックな経歴**: 原稿の所属は、プリンストン大学経済学部、CEPR、NBER。
- **主要な研究分野**: マクロ経済学、労働市場、異質的家計と不平等、財政政策。
- **評判・学術的貢献**: 上記の Kaplan & Violante (2014)、Kaplan, Moll & Violante (2018) の共著者。Kaplan & Violante (2022, *Annual Review of Economics*) で異質的家計モデルの限界消費性向を整理した。

---

**© 原論文の著作権は著者に帰属する**（NBER版は © 2023 by Greg Kaplan, Georgios Nikolakoudis, and Giovanni L. Violante）。本記事は、原論文の数理モデルについての解説であり、記事内の本記事による補足・評価は筆者による。
{% endraw %}
