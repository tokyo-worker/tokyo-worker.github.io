---
layout: post
title: "ソブリン・ファンドによる公的年金給付の最適カバー率：数理モデルと設例"
date: 2026-12-03 00:00:00 +0900
categories: [マクロファイナンス, 公的年金・ソブリンリスク]
math: true
excerpt_separator: ""
catalog:
  type: "特定の理論テーマ・独自モデル定式化"
  authors: "複数研究の統合モデル（Gray, Merton & Bodie 2007, Chien, Cole & Lustig 2025, Merton 1977, Abel 2001, Feldstein & Ranguelova 2001, Jiang et al. 2024 等）"
  year: 2026
  title: "ソブリン・ファンドによる公的年金給付の最適カバー率：数理モデルと設例"
  source: "標準モデル・統合解説・目次（v8）"
  tag: "年金積立・ソブリンファンド・政府バランスシート"
---

{% raw %}
# ソブリン・ファンドによる公的年金給付の最適カバー率：数理モデルと設例
### 運用益で賄う給付の割合 $$\lambda$$ を、期待収支・保証プット・統合バランスシートの制約で決める

---

## 目次

- [1. 数理モデル](#sec1)
  - 1.0 前提
  - 1.1 ファンドの積立動態と純債務の金利感応度（式(1)(2)）
  - 1.2 年金最低保証のプット価値（式(3)）
  - 1.3 最適化問題と3つの制約（式(4)〜(6)）
  - 1.4 統合政府の純債務動態とリターン・ウェッジ（式(7)〜(9)）
  - 1.5 距離指標・統合ソブリン資産・SAaR（式(10)〜(12)）
  - 1.6 金利変化の家計への分配効果（式(13)）
  - 1.7 主要帰結：制約の上限の最小値が最適カバー率を決める（式(14)）
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. 対象外の現象](#sec4)（4.1 主張しないこと／4.2 暗黙の仮定／4.4 今後の課題）
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - A.0 構造図 ／ A.1 使う道具 ／ A.2〜A.11 式ごとの導出
  - [A.12 共通基準設例と全数式の具体的計算](#examples)
  - [A.13 サージェント12の教訓による総合レビュー](#sargent-review)

---

## 1. 数理モデル {#sec1}

この記事は、v7 の記事を「数理モデル記事化テンプレート（v15）」の様式に組み直したものです。式番号 (1)〜(13) は v7 と同じです。本文の独立式はすべて、左辺と各項の下に短い説明を付け、直後に「式の意図・補足」を置きました。具体的な数値は、付録の [A.12](#examples) に集めています。

### 1.0 前提

**主体・時間・情報構造**

主体は、統合政府（一般政府・中央銀行・公的年金ファンド）と、2つの家計グループ（$$i=1$$：若年・中低所得層、$$i=2$$：高齢・高資産層）です。時間は離散時点 $$t=0,1,2,\dots$$ で、リスク評価のホライズンを $$T$$ とします。ファンドの収益ショック $$\varepsilon_{t+1}$$ は平均 $$0$$・分散 $$1$$ の標準化ショックで、その分布は既知とします（分布が既知であることは本記事による補足）。

**A1　リスクプレミアムと対価**

ファンドの期待実質利回り $$r_p(\mathbf{w})$$ は、政府の調達実質金利 $$r_g$$ を上回ります（$$r_p(\mathbf{w})\gt r_g$$）。この超過は、ボラティリティ $$\sigma_p(\mathbf{w})\gt 0$$ とテールリスクの対価です。外すと、無リスクで無限の給付財源を作れるという非現実的な結果になります。

**A2　期間構造のミスマッチとウェッジ**

統合政府は、長期のリスク資産（デュレーション $$D^A$$）を、短期の負債（$$D^L\lt D^A$$）で調達します。金融抑圧などによるリターン・ウェッジ $$\omega_t\le 0$$ がありえます。外すと、金利上昇時の純債務の急膨張や、スプレッド縮小のリスクが消えます。

**A3　年金最低保証のオプション構造**

運用益充当給付 $$\lambda\,\mathrm{Ben}_t$$ には、暗黙の最低保証バリア $$B_{\mathrm{Pen}}(\lambda)$$ があり、下振れの不足分は一般財政が補填します。外すと、政府が負う非線形のテールリスク（プットのショート）が消えます。

**A4　リスクと期間構造の許容上限**

保証プットの価値・デルタ、ソブリン資産のテールリスク（SAaR）、デュレーション乖離に、許容上限（$$\bar{P},\bar{\Delta},\alpha,\bar{D}_{\text{gap}}$$）を課します。外すと、リスクを無視して $$\lambda=1$$ が選ばれます。

**S1　単調性（本記事による補足）**

政府の目的関数 $$U(\lambda,\mathbf{w})$$ は $$\lambda$$ について増加的で、保証バリア $$B_{\mathrm{Pen}}(\lambda)$$ も $$\lambda$$ とともに増えます。式(14)で「制約の上限の最小値が最適解」と読むために置きます。外すと、最適解が上限の最小値とは別の点（内点や不連続な点）になりえます。

**正則条件**

$$\lambda\in[0,1]$$、$$\sigma_p(\mathbf{w})\gt 0$$、$$F_t\gt 0$$、$$T\gt 0$$、$$R=1+r_g\gt 0$$、$$B_{\mathrm{Pen}}(0)=0$$ かつ $$B_{\mathrm{Pen}}(\lambda)$$ は $$\lambda$$ の増加関数です。

### 1.1 ファンドの積立動態と純債務の金利感応度（式(1)(2)）

**ソブリン・ファンドの積立動態**

$$
\begin{aligned}
\underbrace{\Delta F_t}_{\text{残高の純増}}
&=\underbrace{\bigl(r_p(\mathbf{w})-c(\mathbf{w})\bigr)F_t}_{\text{控除後期待運用益}}
-\underbrace{\lambda\,\mathrm{Ben}_t}_{\text{充当給付}}\\
&\qquad+\underbrace{\sigma_p(\mathbf{w})F_t\varepsilon_{t+1}}_{\text{確率ショック}}
\end{aligned}
\tag{1}
$$

> （式の意図・補足）ファンド残高が、運用益・給付への充当・収益ショックでどう動くかを表す式で、カバー率 $$\lambda$$ を決めるときの「毎年の収支」の土台になります。v7 の式(1)をそのまま置いたもので、期待値をとるとショック項が消えて式(4)の収支条件になります（付録A.4）。読み方は、控除後期待運用益が充当給付を上回れば残高は増え、ショックが下振れ（$$\varepsilon_{t+1}\lt 0$$）すれば残高は減る、です。

**統合政府の純債務の金利弾力性**

$$
\underbrace{\frac{\partial\ln ND_t}{\partial\ln R}}_{\text{純債務の弾力性}}
=\underbrace{-D^{ND}(\mathbf{w})}_{\text{符号反転}}
\;\gt\;\underbrace{0}_{\text{増加の境目}}
\tag{2}
$$

> （式の意図・補足）実質金利が上がったとき、統合政府の純債務がどれだけ増えるかを測る式です。短期負債で長期資産を持つ構造（仮定A2）のもとで、純債務デュレーションが負になることを示すために置きます。デュレーションの定義と合成（付録A.1のT1〜T3）から導きます（付録A.2）。読み方は、$$D^{ND}\lt 0$$ なら弾力性が正で、金利上昇が純債務を増やす、です。

| 記号・項目 | 意味 |
|---|---|
| $$\Delta F_t,\ F_t$$ | ソブリン・ファンドの残高の純増額、および残高（リスク資産 $$F_t^{\mathrm{risk}}$$ ＋無リスクダム $$F_t^{\mathrm{dam}}$$） |
| $$r_p(\mathbf{w}),\ c(\mathbf{w})$$ | ファンドの期待実質利回り、為替・テールヘッジ・ダムのコスト率 |
| $$\tilde{r}_p(\mathbf{w})$$ | 純期待利回り（$$\tilde{r}_p\equiv r_p-c$$） |
| $$\lambda,\ \mathrm{Ben}_t$$ | 運用益で賄う給付のカバー率、$$t$$ 期の公的年金の総給付 |
| $$\sigma_p(\mathbf{w}),\ \varepsilon_{t+1}$$ | ファンドの純ボラティリティ、標準化ショック |
| $$\mathbf{w}$$ | 資産配分・テールヘッジ強度・ダム資産比率の戦略ベクトル |
| $$ND_t,\ R$$ | 統合政府の純債務の時価、実質金利ファクター（$$R\equiv 1+r_g$$） |
| $$D^{ND}(\mathbf{w})$$ | 純債務デュレーション（$$D^{ND}=\bigl(D_tD^L-A_tD^A\bigr)/ND_t$$、付録A.1のT3） |

### 1.2 年金最低保証のプット価値（式(3)）

**年金最低保証プット価値（ソブリンCCA）**

$$
\begin{aligned}
\underbrace{P_{\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{保証プット価値}}
&=\underbrace{B_{\mathrm{Pen}}(\lambda)\,e^{-r_gT}N\bigl(-d_{2,\mathrm{Pen}}\bigr)}_{\text{保証支払の現在価値}}\\
&\qquad-\underbrace{F_tN\bigl(-d_{1,\mathrm{Pen}}\bigr)}_{\text{下振れ時の回収価値}}
\end{aligned}
\tag{3}
$$

> （式の意図・補足）運用益充当給付の最低保証は、政府がファンド残高を原資産とするプット・オプションを売っている（ショートしている）のと同じ、という見方（仮定A3）を価格にした式です。リスク中立の評価（付録A.3）で導き、距離 $$d_{1,\mathrm{Pen}},d_{2,\mathrm{Pen}}$$ は式(10)で定義します。読み方は、$$\lambda$$ が上がってバリア $$B_{\mathrm{Pen}}(\lambda)$$ が高くなるか、$$\sigma_p$$ が急に上がると、プット価値が非線形に増える、です。

| 記号・項目 | 意味 |
|---|---|
| $$P_{\mathrm{Pen}}(\lambda,\mathbf{w})$$ | 年金保証プットの現在価値 |
| $$B_{\mathrm{Pen}}(\lambda)$$ | カバー率 $$\lambda$$ に対応する保証バリア（プットの行使価格） |
| $$r_g,\ T$$ | 政府の調達実質金利（リスク中立の割引率）、評価ホライズン |
| $$N(\cdot)$$ | 標準正規分布の累積分布関数 |
| $$d_{1,\mathrm{Pen}},\ d_{2,\mathrm{Pen}}$$ | 保証バリアまでの標準化距離（式(10)） |

### 1.3 最適化問題と3つの制約（式(4)〜(6)）

**最適化問題と期待収支の整合条件**

$$
\begin{aligned}
\max_{\lambda\in[0,1],\,\mathbf{w}}\;&\underbrace{U(\lambda,\mathbf{w})}_{\text{政府の目的関数}}\\
\text{s.t.}\;&\underbrace{\tilde{r}_p(\mathbf{w})F_t}_{\text{純期待運用益}}\ \ge\ \underbrace{\lambda\,\mathrm{Ben}_t}_{\text{運用益充当給付}}
\end{aligned}
\tag{4}
$$

> （式の意図・補足）運用益で賄う割合 $$\lambda$$ を、現役世代の負担軽減（目的関数 $$U$$）が最大になるように選ぶ問題と、その第1の制約です。第1の制約は、式(1)の期待値をとって、残高が減らない条件（期待純増額が0以上）にしたものです（付録A.4）。読み方は、ファンド規模 $$F_t$$ と純期待利回り $$\tilde{r}_p$$ が大きいほど、維持できる $$\lambda$$ の上限が高い、です。この制約だけでは $$\lambda$$ の上限が緩いので、式(5)(6)が加わります。

**保証プット価値とデルタの制約**

$$
\underbrace{P_{\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{保証プット価値}}
\ \le\ \underbrace{\bar{P}}_{\text{プット上限}}
\tag{5a}
$$

$$
\underbrace{1-N\bigl(d_{1,\mathrm{Pen}}(\lambda,\mathbf{w})\bigr)}_{\text{プットのデルタ}}
\ \le\ \underbrace{\bar{\Delta}}_{\text{デルタ上限}}
\tag{5b}
$$

> （式の意図・補足）平時は小さく見える保証債務が、危機時に非線形に増えて財政を直撃しないよう、プットの水準（5a）と、残高 $$F_t$$ への感応度である傾き（5b）の両方に上限を置く式です。（5a）は式(3)、（5b）は式(3)を $$F_t$$ で微分した結果（付録A.5）から来ています。読み方は、バリアが残高に近づくほど $$d_{1,\mathrm{Pen}}$$ が小さくなり、デルタが上限 $$\bar{\Delta}$$ に先にぶつかる、です。

**ソブリン資産のテールリスクとデュレーションの制約**

$$
\underbrace{\mathrm{Prob}\bigl(V_{\mathrm{Sov},T}(\lambda,\mathbf{w})\le V_{\min}\bigr)}_{\text{ソブリン危機の確率}}
\ \le\ \underbrace{\alpha}_{\text{許容確率}}
\tag{6a}
$$

$$
\underbrace{\bigl\lvert D^{ND}(\mathbf{w})-D^{T-G}(\lambda)\bigr\rvert}_{\text{デュレーション乖離}}
\ \le\ \underbrace{\bar{D}_{\text{gap}}}_{\text{乖離上限}}
\tag{6b}
$$

> （式の意図・補足）（6a）は、$$T$$ 年後に統合ソブリン資産が危機の閾値 $$V_{\min}$$ を割る確率を $$\alpha$$ 以下にする制約です。（6b）は、純債務のデュレーションと将来の基礎的財政収支のデュレーションが離れすぎないようにする制約です。（6a）は式(12)と同値で、$$V_{\mathrm{Sov},T}$$ は式(11)で定まります。読み方は、期待収支(4)と、プット・デルタ(5)、およびこの(6)が同時に効くことで、$$\lambda$$ の上限が決まる、です。

| 記号・項目 | 意味 |
|---|---|
| $$U(\lambda,\mathbf{w})$$ | 政府の目的関数（現役世代の負担軽減など。$$\lambda$$ について増加的、前提S1） |
| $$\bar{P},\ \bar{\Delta}$$ | 保証プット価値の上限、プットのデルタの上限 |
| $$N(d_{1,\mathrm{Pen}})$$ | 標準正規の累積分布関数の値。$$1-N(d_{1,\mathrm{Pen}})$$ がプットのデルタの大きさ |
| $$V_{\mathrm{Sov},T},\ V_{\min}$$ | $$T$$ 年後の統合ソブリン資産価値、ソブリン危機の閾値 |
| $$\alpha$$ | 許容する危機確率 |
| $$D^{T-G}(\lambda)$$ | 将来の基礎的財政収支（税収 $$-$$ 歳出）の実効デュレーション |
| $$\bar{D}_{\text{gap}}$$ | デュレーション乖離の上限 |

### 1.4 統合政府の純債務動態とリターン・ウェッジ（式(7)〜(9)）

**統合政府の純債務動態（GDP比）**

$$
\begin{aligned}
\underbrace{\frac{ND_t}{Y_t}}_{\text{純債務GDP比}}
&=\underbrace{\sum_{j=0}^{t}\frac{G_{t-j}-T_{t-j}}{Y_{t-j}}\frac{R^D_{t-j,t}}{X_{t-j,t}}}_{\text{赤字の累積寄与}}\\
&\quad-\underbrace{\sum_{j=0}^{t}\frac{A_{t-j}}{Y_{t-j}}\frac{R^A_{t-j,t}-R^D_{t-j,t}}{X_{t-j,t}}}_{\text{スプレッド収益の寄与}}\\
&\quad+\underbrace{\frac{R^D_{0,t}}{X_{0,t}}\frac{ND_{-1}}{Y_{-1}}}_{\text{初期残高の持ち越し}}
\end{aligned}
\tag{7}
$$

> （式の意図・補足）一般政府・中央銀行・公的年金の予算制約を1つにまとめ、過去の赤字と資産取得を現在まで後方代入した式で、純債務比率が何で決まるかを示します。$$A_{t-j}$$ は $$t-j$$ 期に取得した資産（取得時点ごとの区分）と読み、導出は付録A.6です（この読みは本記事による補足）。読み方は、第2項の超過リターン $$R^A-R^D$$ が、第1項の赤字と第3項の利払い増を相殺する、です。

**定常状態における純債務比率の安定条件**

$$
\underbrace{\frac{r^A-r^D}{1+x}\frac{A}{Y}}_{\text{スプレッド項}}
\;+\;\underbrace{\frac{x-r^D}{1+x}\frac{ND}{Y}}_{\text{ドーマー項}}
\;=\;\underbrace{\frac{G-T}{Y}}_{\text{定常赤字GDP比}}
\tag{8}
$$

> （式の意図・補足）純債務比率が一定に保たれるときに、どれだけの基礎的財政赤字まで許されるか（維持可能な赤字枠）を表す式です。1期の予算制約から導きます（付録A.7）。v7 の第2項は $$D/Y$$ でしたが、導出すると $$ND/Y$$ になるため、本記事ではそちらに直しました（v7 の形で置いた場合の差は A.12 に記載）。読み方は、金利が成長率より高く（$$r^D\gt x$$）ドーマー項が負でも、スプレッド項が大きければ赤字を支えられる、です。

**無裁定リスク価格とリターン・ウェッジ**

$$
\begin{aligned}
\underbrace{\omega_t}_{\text{ウェッジ}}
&\equiv\underbrace{\mathbb{E}_t\bigl[R^D_{t+1}-R^f_t\bigr]}_{\text{実際の超過リターン}}\\
&\qquad-\underbrace{\left[\left(1-\frac{A_t}{D_t}\right)\beta^S_t+\frac{A_t}{D_t}\beta^A_t\right]\alpha_t}_{\text{理論の超過リターン}}
\end{aligned}
\tag{9}
$$

> （式の意図・補足）政府の調達金利が、無裁定（確率的割引ファクターSDF）から決まる理論値からどれだけ外れているかを測る式で、仮定A2のウェッジ $$\omega_t$$ の定義です。第2項は、財政余剰と資産のSDFベータを時価ウェイトで合成したものです（付録A.8）。読み方は、$$\omega_t\lt 0$$ は金融抑圧などで低利調達できている状態で、$$\omega_t\to 0$$ になると $$r^D$$ が上がり、式(8)の赤字枠が縮む、です。

| 記号・項目 | 意味 |
|---|---|
| $$G_t,\ T_t,\ Y_t$$ | 基礎的財政支出、税収等収入、名目GDP |
| $$x,\ X_{t-j,t}$$ | 定常名目成長率、$$t-j$$ 期から $$t$$ 期までの累積成長率 |
| $$R^D_{t-j,t},\ R^A_{t-j,t}$$ | 同期間の累積の負債粗コスト、累積の資産粗リターン |
| $$A_{t-j}$$ | $$t-j$$ 期に取得した資産（式(7)では取得時点ごとの区分） |
| $$ND_{-1}$$ | 初期の純債務（$$R^D$$ で複利をかけて持ち越す） |
| $$r^A,\ r^D,\ A,\ D$$ | 定常の資産利回り・負債コスト（実質）、資産・負債の時価 |
| $$R^f_t,\ \omega_t$$ | 無リスク粗金利、リターン・ウェッジ |
| $$\beta^S_t,\ \beta^A_t,\ \alpha_t$$ | 財政余剰・資産のSDFベータ、SDFの分散比率（許容危機確率 $$\alpha$$ とは別物） |

### 1.5 距離指標・統合ソブリン資産・SAaR（式(10)〜(12)）

**保証バリアまでの標準化距離**

$$
\underbrace{d_{1,\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{標準化距離 }d_1}
=\underbrace{\frac{\ln\bigl(F_t/B_{\mathrm{Pen}}(\lambda)\bigr)+\bigl(r_g+\tfrac12\sigma_p(\mathbf{w})^2\bigr)T}{\sigma_p(\mathbf{w})\sqrt{T}}}_{\text{バッファの基準化値}}
\tag{10a}
$$

$$
\underbrace{d_{2,\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{標準化距離 }d_2}
=\underbrace{d_{1,\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{距離 }d_1}
-\underbrace{\sigma_p(\mathbf{w})\sqrt{T}}_{\text{拡散項}}
\tag{10b}
$$

> （式の意図・補足）残高 $$F_t$$ が保証バリア $$B_{\mathrm{Pen}}(\lambda)$$ から、ボラティリティで測って何単位離れているか（距離-to-distress）を表す式で、式(3)と式(5b)に代入されます。式(3)の導出の最後に出てくる形です（付録A.3）。読み方は、バリアが高い（$$\lambda$$ が大きい）か、$$\sigma_p$$ が大きいと、$$d_{1,\mathrm{Pen}},d_{2,\mathrm{Pen}}$$ が小さくなり、危機に近づく、です。

**統合ソブリン資産価値**

$$
\begin{aligned}
\underbrace{V_{\mathrm{Sov},t}(\lambda,\mathbf{w})}_{\text{ソブリン資産}}
&=\underbrace{R_{\mathrm{FX},t}}_{\text{外貨準備}}
+\underbrace{\mathrm{NFA}_t}_{\text{ネット財政資産}}
+\underbrace{F_t}_{\text{ファンド残高}}\\
&\quad-\underbrace{P_{\mathrm{Other},t}}_{\text{他の暗黙保証}}
-\underbrace{P_{\mathrm{Pen}}(\lambda,\mathbf{w})}_{\text{年金保証プット}}
\end{aligned}
\tag{11}
$$

> （式の意図・補足）国家全体のバランスシートから、暗黙の保証債務（プットの価値）を引いた正味のソブリン資産を表す式で、式(6a)(12)の判定に使います。v7 の連結バランスシートの項目をそのまま足し引きしたものです。読み方は、危機時には $$\mathrm{NFA}_t$$ と $$F_t$$ が減ると同時に、$$P_{\mathrm{Other},t}$$ と $$P_{\mathrm{Pen}}$$ が増えて、$$V_{\mathrm{Sov},t}$$ が二重に下がる、です。

**ソブリン資産リスク（SAaR）制約**

$$
\underbrace{\mathrm{SAaR}_\alpha\bigl(V_{\mathrm{Sov},T}\bigr)}_{\text{下側分位点}}
\ \ge\ \underbrace{V_{\min}}_{\text{危機閾値}}
\quad\Longleftrightarrow\quad
\underbrace{\mathrm{Prob}\bigl(V_{\mathrm{Sov},T}\le V_{\min}\bigr)}_{\text{危機の確率}}
\ \le\ \underbrace{\alpha}_{\text{許容確率}}
\tag{12}
$$

> （式の意図・補足）式(6a)の確率の制約を、「下側 $$\alpha$$ 分位点が閾値以上」という同じ内容の言い方で書いたものです。分布関数の単調性から同値になります（付録A.9）。読み方は、分位点 $$\mathrm{SAaR}_\alpha$$ が $$V_{\min}$$ を上回っていれば、危機の確率は $$\alpha$$ 以下、です。

| 記号・項目 | 意味 |
|---|---|
| $$d_{1,\mathrm{Pen}},\ d_{2,\mathrm{Pen}}$$ | 保証バリアまでの標準化距離（$$\lambda,\mathbf{w}$$ の関数） |
| $$V_{\mathrm{Sov},t}$$ | 統合ソブリン資産価値 |
| $$R_{\mathrm{FX},t},\ \mathrm{NFA}_t$$ | 外貨準備、ネット財政資産（将来税収の現在価値 $$-$$ 硬直的歳出の現在価値） |
| $$P_{\mathrm{Other},t}$$ | 年金以外の暗黙保証（金融機関など）のプット価値 |
| $$\mathrm{SAaR}_\alpha(\cdot)$$ | 信頼水準 $$1-\alpha$$ の下側分位点（ソブリン資産リスク） |

### 1.6 金利変化の家計への分配効果（式(13)）

**家計グループ $$i$$ の厚生変化（十分統計量）**

$$
\underbrace{\Delta W_i}_{\text{厚生変化}}
\;\approx\;\underbrace{\bigl(D_i^{c-y}-D_i^{\theta}\bigr)}_{\text{デュレーション差}}
\cdot\underbrace{\theta_i}_{\text{金融資産額}}
\cdot\underbrace{d\ln R}_{\text{金利の変化率}}
\tag{13}
$$

> （式の意図・補足）実質金利が動いたとき、家計の得失が、保有資産と将来の超過消費のデュレーションの差で決まることを示す式です。資産価値の変化と、将来の超過消費の現在価値の変化の差をとって導きます（付録A.10）。読み方は、預金中心で $$D_i^{\theta}\approx 0\lt D_i^{c-y}$$ の層は、金利が下がる（$$d\ln R\lt 0$$）と $$\Delta W_i\lt 0$$ になる、です。

| 記号・項目 | 意味 |
|---|---|
| $$\Delta W_i$$ | 家計グループ $$i$$ の貨幣換算の厚生変化 |
| $$D_i^{c-y},\ D_i^{\theta}$$ | 超過消費（消費 $$-$$ 所得）のデュレーション、保有金融資産のデュレーション |
| $$\theta_i$$ | 家計グループ $$i$$ の金融資産額 |
| $$d\ln R$$ | 実質金利ファクターの変化率 |

### 1.7 主要帰結：制約の上限の最小値が最適カバー率を決める（式(14)）

**主要式**

$$
\boxed{
\begin{aligned}
\underbrace{\lambda^{\ast}}_{\text{最適カバー率}}
&=\underbrace{\min\{\bar\lambda_E,\ \bar\lambda_P,\ \bar\lambda_\Delta,\ \bar\lambda_S\}}_{\text{4つの上限の最小}}\\
\underbrace{\bar\lambda_E}_{\text{収支の上限}}
&=\underbrace{\max\{\lambda:\ \text{式(4)の制約}\}}_{\text{(4)を満たす最大値}}\\
\underbrace{\bar\lambda_P}_{\text{プットの上限}}
&=\underbrace{\max\{\lambda:\ \text{式(5a)}\}}_{\text{(5a)を満たす最大値}}\\
\underbrace{\bar\lambda_\Delta}_{\text{デルタの上限}}
&=\underbrace{\max\{\lambda:\ \text{式(5b)}\}}_{\text{(5b)を満たす最大値}}\\
\underbrace{\bar\lambda_S}_{\text{SAaR・乖離の上限}}
&=\underbrace{\max\{\lambda:\ \text{式(6a)(6b)}\}}_{\text{(6)を満たす最大値}}
\end{aligned}
}
\tag{14}
$$

**主要式の読み方**

**ひと目で言うと**：公的年金を全額賦課（$$\lambda=0$$）で賄うのでも、全額を運用益（$$\lambda=1$$）で賄うのでもなく、期待収支・保証プット・SAaR/デュレーションの3種類の制約がそれぞれ出す上限のうち、最も厳しいものが最適カバー率 $$\lambda^{\ast}$$ を決めます。したがって $$\lambda^{\ast}$$ は 0 と 1 の間の内点になります。内点になるのは、前提S1（$$U$$ と $$B_{\mathrm{Pen}}$$ の単調性）と、上限が1より小さいという条件が成り立つ場合です。

**① 最適解の式**

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\lambda^{\ast}$$ | 最適カバー率 | 式(4)の最大化問題の解。$$U$$ が $$\lambda$$ について増加的（S1）なので、実行可能な $$\lambda$$ の最大値になる（付録A.11） |
| $$\min\{\cdot\}$$ | 4つの上限の最小値 | 制約はすべて $$\lambda$$ の上限を与える（バリアが $$\lambda$$ とともに増える、S1）ので、共通部分の最大値は最小の上限に一致する |

**② 4つの上限**

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\bar\lambda_E$$ | 期待収支から決まる上限 | 純期待運用益が充当給付に届く最大の $$\lambda$$。$$\tilde{r}_pF_t/\mathrm{Ben}_t$$ 以下（式(4)） |
| $$\bar\lambda_P$$ | 保証プットの水準から決まる上限 | $$P_{\mathrm{Pen}}\le\bar P$$ を満たす最大の $$\lambda$$（式(5a)、数値で解く） |
| $$\bar\lambda_\Delta$$ | プットのデルタから決まる上限 | $$1-N(d_{1,\mathrm{Pen}})\le\bar\Delta$$ を満たす最大の $$\lambda$$（式(5b)）。バリアについて閉形式で解ける（付録A.11） |
| $$\bar\lambda_S$$ | SAaRとデュレーション乖離から決まる上限 | 式(6a)(6b)を満たす最大の $$\lambda$$。$$V_{\mathrm{Sov},T}$$ の分布が必要なため、設例では上限の計算ではなく、採用値での充足確認にとどめる |

**意味**：4つの制約はそれぞれ $$\lambda$$ に上限を課すので、最適解は、最も厳しい（最小の）上限の位置にあります。

**結論へのつながり**：論文の結論である「内点の最適カバー率の存在」は、この式で、全額運用益（$$\lambda=1$$）がプットのデルタと期待収支の上限を超えるために選ばれないことと対応します。ただし、この式は上限の最小値を読むだけで、4つのうちどれが先に効くかは、$$F_t,\sigma_p,\bar\Delta$$ などの値で変わります。

**主要式のつながり**

```
式(1)(4)  期待収支          ──▶ λ̄_E ─┐
式(3)(10)(5a) プット価値    ──▶ λ̄_P ─┤
式(3)(10)(5b) プットのデルタ ──▶ λ̄_Δ ─┼─▶ min ──▶ λ*（式(14)）
式(7)(11)(12)(6) SAaR・乖離 ──▶ λ̄_S ─┘
```

**比較静学**

| 変化 | 結果 | 符号・式 |
|---|---|---|
| ファンド残高 $$F_t$$ が大きい | $$\bar\lambda_E$$ と $$\bar\lambda_\Delta$$ が上がる | $$\bar\lambda_E\propto F_t$$（式(4)）、$$\bar\lambda_\Delta$$ は $$F_t$$ に比例（付録A.11） |
| 純期待利回り $$\tilde{r}_p$$ が高い | $$\bar\lambda_E$$ が上がる | 式(4)。$$\partial\bar\lambda_E/\partial\tilde{r}_p\gt 0$$ |
| 総給付 $$\mathrm{Ben}_t$$ が大きい | $$\bar\lambda_E$$ が下がる | 式(4)。$$\partial\bar\lambda_E/\partial\mathrm{Ben}_t\lt 0$$ |
| デルタ上限 $$\bar\Delta$$ を緩める | $$\bar\lambda_\Delta$$ が上がる | 式(5b)。$$\bar\Delta$$ が大きいほど許される $$d_1$$ が小さくなる |
| ボラティリティ $$\sigma_p$$ が上がる | $$\bar\lambda_\Delta$$ が下がる（$$\sigma_p\sqrt{T}$$ が小さい範囲） | 式(10a)(5b)。条件の導出は付録A.11 |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 |
|---|---|
| 平常時は無視できる保証コストが、危機で急増する | 式(3)(10)：距離 $$d_{1,\mathrm{Pen}}$$ が 2.73 から 0.76 に縮み、プット価値が 0.057 から 21.02 兆円に増える（表A） |
| 運用益で給付の全額を賄う設計（$$\lambda=1$$）は選ばれない | 式(4)(5b)(14)：ファンドを増やさなければデルタが 1.0 に達し、増やす場合は GDP比 200%級の規模が要る（表C 設例5） |
| 無リスクのダム資産が、危機時の強制売却を避けさせる | 式(4)：ダム 30 は収益から決まる上限を 0.25 から 0.226 に下げる代わりに、危機でもリスク資産を売らずに3年分の給付を賄う（表C 設例2） |
| 短期負債で長期資産を持つ統合政府は、金利上昇で純債務が膨らむ | 式(2)：$$D^{ND}=-8.33$$ 年で、金利 +1% が純債務を 600 から 650 兆円へ増やす（表A） |
| 金利低下は預金中心の若年層に不利で、長期資産中心の高齢層に有利 | 式(13)：金利 −1% で $$\Delta W_1=-60$$、$$\Delta W_2=+70$$ 兆円（表A） |
| 金融抑圧が剥がれると、維持できる赤字枠が縮む | 式(8)(9)：$$\omega\to 0$$（$$r^D=2.5\%$$）で GDP比 2.36% から 0.73% に下がる（表A） |

---

## 3. 整理している点 {#sec3}

- **期待収支・保証プット・SAaR を1つの最適化に収めている**：運用益で賄う割合 $$\lambda$$ を、式(4)(5)(6)の3種類の制約と1つの目的関数 $$U$$ で決める枠組みに整理しています。
- **最適解を「上限の最小値」として読める**：各制約が $$\lambda$$ の上限を与えるため、最適カバー率は最も厳しい上限として決まります（式(14)）。基準設例では、ストレス時のデルタ上限（0.2109）が最も厳しい制約です。
- **財政の維持可能性と家計への分配を同じバランスシートで見ている**：純債務の動態（式(7)(8)）、ウェッジ（式(9)）、金利変化の家計への得失（式(13)）を、1つの統合バランスシートの上でつなげています。

---

## 4. 対象外の現象 {#sec4}

### 4.1 本記事が主張しないこと

- 日本の公的年金ファンド（GPIF など）の実際の運用成績や制度の優劣は評価しません。
- 設例の数値は、仮設を含む例示です。最適カバー率の予測や推奨ではありません（$$\lambda^{\ast}=0.2109$$ は基準設例の値です）。
- 賦課方式から積立方式への移行の最適経路と、世代間の最適な費用分担は扱いません。
- 家計の私的貯蓄・労働供給が公的給付にどう反応するかは扱いません。

### 4.2 結論を支えている暗黙の仮定

| 仮定 | 外すと何が変わるか | v7 は検討しているか |
|---|---|---|
| ファンド残高が対数正規（連続時間）で動くBS型の評価（式(3)(10)） | 裾の厚い分布や急落があると、プット価値とデルタが大きくなり、$$\bar\lambda_\Delta$$ が下がる | 検討していない（本記事による補足） |
| バリアが $$B_{\mathrm{Pen}}(\lambda)=750\lambda$$ と線形に増える（設例の置き方） | バリアの増え方が違うと、$$\bar\lambda_P$$ と $$\bar\lambda_\Delta$$ の値は変わる（上限の最小値という形は変わらない） | v7 の置き方。一般形は式(14)で扱う（本記事による補足） |
| 政府は最低保証を事後も履行する（A3、サージェントレビューのL7・L8） | 履行が政府の誘因で決まるなら、保証のペイオフが変わり、式(3)(11)の評価がずれる | 検討していない（本記事による補足） |
| 家計の行動反応を入れない（式(13)は一階近似） | 私的貯蓄が公的給付に反応すると、分配効果と $$\lambda$$ の望ましさが変わる | 今後の課題として挙げていた（4.4） |

### 4.4 未解決の問い・今後の課題

1. $$\bar\lambda_S$$ の確率計算：$$V_{\mathrm{Sov},T}$$ の分布を基準パラメータから導き、式(6a)(12)を設例の仮設なしに評価する（本記事による補足）。
2. 家計の私的貯蓄・労働供給の反応を内生化し、式(13)を一階近似から広げる。
3. 賦課方式からの移行期の二重負担を含む、動学的な最適化（本記事による補足）。

---

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Merton, R. C. (1977). An analytic derivation of the cost of deposit insurance and loan guarantees: An application of modern option pricing theory. *Journal of Banking & Finance*, 1(1), 3–11. 保証をプット・オプションとして価格づける枠組みで、式(3)の源です。
- **[拡張]** Gray, D. F., Merton, R. C., & Bodie, Z. (2007). Contingent claims approach to measuring and managing sovereign credit risk. *Journal of Investment Management*, 5(4), 5–28. ソブリンのバランスシートに偶発債権アプローチを適用した論文で、式(3)(10)(11)(12)の枠組みです。
- **[拡張]** Chien, Y., Cole, H. L., & Lustig, H. (2023). What about Japan? *NBER Working Paper* No. 31850. 統合政府の期間ミスマッチと純債務動態を扱い、式(2)(7)(8)(13)の背景です（ワーキングペーパー）。
- **[関連]** Jiang, Z., Lustig, H., Van Nieuwerburgh, S., & Xiaolan, M. Z. (2024). The U.S. public debt valuation puzzle. *Econometrica*, 92(4), 1309–1347. 政府債務の無裁定評価を扱い、式(9)のリスク価格の考え方に関わります。
- **[関連]** Abel, A. B. (2001). The effects of investing Social Security funds in the stock market when fixed costs prevent some households from holding stocks. *American Economic Review*, 91(1), 128–148. 公的年金資金の株式運用と家計間の分配を扱い、式(13)の分配の問題に関わります。
- **[関連]** Feldstein, M., & Ranguelova, E. (2001). Individual risk in an investment-based Social Security system. *American Economic Review*, 91(4), 1116–1125. 積立型年金のリスクと最低保証の費用を扱い、式(3)(5)の問題に関わります。
- **[関連]** Du, W., Tepper, A., & Verdelhan, A. (2018). Deviations from covered interest rate parity. *Journal of Finance*, 73(3), 915–957. 為替ヘッジコスト（CIP乖離）を扱い、式(1)の $$c(\mathbf{w})$$ に関わります。

---

## 付録：導出手順 {#appendix}

この付録の式番号は、本文の式(14)から続けて通し番号にしています。付録で補った中間式は「本記事による補足」として扱います。累積の記号は、$$R_{a,b}\equiv\prod_{u=a+1}^{b}R_u$$（$$R_{a,a}=1$$）と定義します。$$X_{a,b}$$ も同様です。

### A.0 構造図

```
【式(1) 積立動態】 ΔF = (r_p - c)F - λBen + σ_p F ε
      │ 期待値をとる（A.4）
      ▼
【式(4) 期待収支】 r~_p F ≥ λBen ───────────────────────────┐ λ̄_E
【式(3) 保証プット】 P = B e^{-rT}N(-d2) - F N(-d1)  ←(A.3)   │
      ├─ 水準 ─▶ 【式(5a)】 P ≤ P̄ ───────────────────────────┤ λ̄_P
      └─ F で微分(A.5) ─▶ 【式(5b)】 1-N(d1) ≤ Δ̄ ───────────┤ λ̄_Δ（閉形式 A.11）
【式(2) 金利弾力性】 ∂lnND/∂lnR = -D^ND  ←(A.2)             │
      └──▶ 【式(6b)】 |D^ND - D^{T-G}| ≤ D̄_gap ─────────────┤ λ̄_S
【式(7) 純債務動態 A.6】→【式(8) 定常条件 A.7】                │
【式(9) ウェッジ A.8】→ r^D の水準 → 式(8)                     │
【式(11) V_Sov】→【式(12) SAaR（A.9）=式(6a)】 ───────────────┘
【式(13) 家計厚生 A.10】（分配のチェック。上限は与えない）
                       ▼
          【式(14) λ* = min{λ̄_E, λ̄_P, λ̄_Δ, λ̄_S}（A.11）】
```

### A.1 使う道具

数値例は、[A.12 の表B](#examples) にある。

**T1　デュレーションの定義**

$$
\underbrace{D}_{\text{デュレーション}}
\qquad=\qquad
\underbrace{\frac{\sum_{k}k\,CF_kR^{-k}}{PV}}_{\text{時点の価値加重平均}}
\tag{15}
$$

> （式の意図・補足）将来のキャッシュフロー $$CF_k$$ が入る時点 $$k$$ を、各時点の現在価値（$$PV=\sum_kCF_kR^{-k}$$）で加重平均した残存期間です。T2の弾力性と、A.2・A.10で使います。

**T2　価格の金利弾力性**

$$
\underbrace{\frac{\partial\ln PV}{\partial\ln R}}_{\text{価格の弾力性}}
\qquad=\qquad
\underbrace{-D}_{\text{デュレーションの符号反転}}
\tag{16}
$$

> （式の意図・補足）$$PV$$ を $$R$$ で微分して $$R/PV$$ をかけると、分子が $$-\sum_kk\,CF_kR^{-k}$$ になり、T1の $$D$$ と一致します。デュレーションが「金利が1%動いたときの価値の変化率」であることを与える道具で、A.2とA.10で使います。

**T3　純債務デュレーション（時価加重の合成）**

$$
\underbrace{D^{ND}}_{\text{純債務デュレーション}}
\qquad=\qquad
\underbrace{\frac{D_tD^L-A_tD^A}{ND_t}}_{\text{時価加重の差}}
\tag{17}
$$

> （式の意図・補足）純債務は負債から資産を引いたものなので、負債のデュレーションを時価で重みづけし、資産のものを引いて、純債務で割ります。式(2)の $$D^{ND}$$ の定義で、A.2のStep 5で、この定義が弾力性の形と一致することを確かめます。

**T4　リスク中立下の対数正規分布**

$$
\underbrace{\ln F_T}_{T\text{年後の対数残高}}
\qquad=\qquad
\underbrace{\ln F_t+\bigl(r_g-\tfrac12\sigma_p^2\bigr)T}_{\text{平均}}
\qquad+\qquad
\underbrace{\sigma_p\sqrt{T}\,Z}_{\text{ショック}}
\tag{18}
$$

> （式の意図・補足）残高が幾何ブラウン運動に従い、リスク中立下ではドリフトが $$r_g$$ になる、という（式(3)(10)が前提とする）標準の置き方で、$$Z$$ は標準正規です。A.3で使います（式(1)の離散ショックとの対応は、本記事による補足）。

**T5　指数と指示関数の期待値**

$$
\underbrace{\mathbb{E}\bigl[e^{aZ}\mathbf{1}\{Z\lt k\}\bigr]}_{\text{部分期待値}}
\qquad=\qquad
\underbrace{e^{a^2/2}\,N(k-a)}_{\text{シフトした下側確率}}
\tag{19}
$$

> （式の意図・補足）標準正規の密度に $$e^{aZ}$$ をかけて $$Z\lt k$$ で積分すると、平方完成で密度が $$a$$ だけずれるため、このように書けます。A.3のStep 6で使います。

**T6　取得時点ごとの和の打ち消し（テレスコーピング）**

$$
\underbrace{\sum_{s=j+1}^{t}R^D_{s,t}\bigl(R^A_s-R^D_s\bigr)R^A_{j,s-1}}_{\text{各期のスプレッドの繰り越し}}
\qquad=\qquad
\underbrace{R^A_{j,t}-R^D_{j,t}}_{\text{累積リターンの差}}
\tag{20}
$$

> （式の意図・補足）各項が $$R^D_{s,t}R^A_{j,s}-R^D_{s-1,t}R^A_{j,s-1}$$ と書けるので、和が両端の2項だけを残して打ち消し合います。A.6のStep 6で、期ごとの予算制約を式(7)の累積の形に直すために使います。

### A.2 式(2)の導出：純債務の金利弾力性

数値例は、[A.12 の表B](#examples) にある。

**Step 1　純債務の定義**

$$
\underbrace{ND_t}_{\text{純債務}}
\qquad=\qquad
\underbrace{D_t}_{\text{負債の時価}}
\qquad-\qquad
\underbrace{A_t}_{\text{資産の時価}}
\tag{21}
$$

> （式の意図・補足）統合政府の純債務を、負債時価から資産時価を引いたものとして置きます。以降の微分の出発点です。

**Step 2　負債の金利感応度**〔T2を負債に適用〕

$$
\underbrace{\frac{\partial D_t}{\partial\ln R}}_{\text{負債の感応度}}
\qquad=\qquad
\underbrace{-D^L\,D_t}_{\text{短期ゆえ小さい}}
\tag{22}
$$

> （式の意図・補足）T2より $$\partial\ln D_t/\partial\ln R=-D^L$$ で、両辺に $$D_t$$ をかけた形です。次のStep 3と対にして、Step 4で差をとります。

**Step 3　資産の金利感応度**〔T2を資産に適用〕

$$
\underbrace{\frac{\partial A_t}{\partial\ln R}}_{\text{資産の感応度}}
\qquad=\qquad
\underbrace{-D^A\,A_t}_{\text{長期ゆえ大きい}}
\tag{23}
$$

> （式の意図・補足）Step 2と同じ手順を資産に適用したもので、$$D^A\gt D^L$$（仮定A2）なので資産の方が金利に敏感です。

**Step 4　純債務の金利感応度**〔Step 1を微分〕

$$
\underbrace{\frac{\partial ND_t}{\partial\ln R}}_{\text{純債務の感応度}}
\qquad=\qquad
\underbrace{-D^L\,D_t}_{\text{負債側}}
\qquad+\qquad
\underbrace{D^A\,A_t}_{\text{資産側}}
\tag{24}
$$

> （式の意図・補足）Step 1の両辺を $$\ln R$$ で微分し、Step 2・3を代入します。資産側の減少（$$D^AA_t$$）が負債側の減少（$$D^LD_t$$）を上回れば、純債務は増えます。

**Step 5　$$ND_t$$ で割る**〔使う仮定：A2〕

$$
\underbrace{\frac{\partial\ln ND_t}{\partial\ln R}}_{\text{純債務の弾力性}}
\qquad=\qquad
\underbrace{\frac{D^AA_t-D^LD_t}{ND_t}}_{\text{Step 4を }ND_t\text{ で割る}}
\qquad=\qquad
\underbrace{-D^{ND}}_{\text{T3より}}
\tag{25}
$$

> （式の意図・補足）Step 4を $$ND_t$$ で割り、T3の定義で右辺を $$-D^{ND}$$ に書き換えると式(2)になります。$$D^{ND}\lt 0$$ は $$A_tD^A\gt D_tD^L$$（長期資産が短期負債より大きく効く）と同値です。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$D_t,\ A_t,\ D^L,\ D^A$$ |
| 使う道具 | T2（価格の弾力性）、T3（純債務デュレーション） |
| 使う仮定 | A2（$$D^L\lt D^A$$） |

**確認**

資産がゼロ（$$A_t=0$$）の極限では、$$D^{ND}=D^L\gt 0$$ なので弾力性は $$-D^L\lt 0$$ となり、純債務（＝負債）は金利上昇で減る、という普通の債券の性質に戻ります。

### A.3 式(3)と式(10)の導出：保証プットと標準化距離

数値例は、[A.12 の表B](#examples) にある。

**Step 1　T年後の残高**〔使う仮定：A3、T4〕

$$
\underbrace{F_T}_{T\text{年後の残高}}
\qquad=\qquad
\underbrace{F_t\,e^{(r_g-\frac12\sigma_p^2)T}}_{\text{中心値}}
\qquad\times\qquad
\underbrace{e^{\sigma_p\sqrt{T}Z}}_{\text{ショック倍率}}
\tag{26}
$$

> （式の意図・補足）T4の対数式を指数に戻した形で、プットの原資産であるファンド残高の分布を決めます。以降はこの式に基づいてバリア割れの確率と期待値を計算します。

**Step 2　プットの割引期待値**〔使う仮定：A3〕

$$
\underbrace{P_{\mathrm{Pen}}}_{\text{保証プット価値}}
\qquad=\qquad
\underbrace{e^{-r_gT}}_{\text{割引}}
\;\;
\underbrace{\mathbb{E}\Bigl[\bigl(B-F_T\bigr)\mathbf{1}\{F_T\lt B\}\Bigr]}_{\text{保証支払の期待値}}
\tag{27}
$$

> （式の意図・補足）プットの支払は、$$T$$ 年後に残高が $$B=B_{\mathrm{Pen}}(\lambda)$$ を割ったときの不足分 $$B-F_T$$ で、その期待値を割り引いたものが価値です。次のStep 3で、2つの期待値に分けます。

**Step 3　2項への分解**

$$
\underbrace{P_{\mathrm{Pen}}}_{\text{保証プット価値}}
\qquad=\qquad
\underbrace{B\,e^{-r_gT}\,\mathrm{Prob}(F_T\lt B)}_{\text{保証額 × 発動確率}}
\qquad-\qquad
\underbrace{e^{-r_gT}\,\mathbb{E}\bigl[F_T\mathbf{1}\{F_T\lt B\}\bigr]}_{\text{発動時の残高の期待値}}
\tag{28}
$$

> （式の意図・補足）Step 2の $$(B-F_T)$$ を分配し、期待値を2つに割ったものです。第1項はStep 4・5で、第2項はStep 6で計算します。

**Step 4　標準化距離 $$d_2$$**

$$
\underbrace{d_{2,\mathrm{Pen}}}_{\text{標準化距離 }d_2}
\qquad=\qquad
\underbrace{\frac{\ln(F_t/B)+\bigl(r_g-\frac12\sigma_p^2\bigr)T}{\sigma_p\sqrt{T}}}_{\text{対数距離の基準化}}
\tag{29}
$$

> （式の意図・補足）Step 1より、$$F_T\lt B$$ は $$Z\lt -d_{2,\mathrm{Pen}}$$ と同値になる、その境界を定義したものです。分子の $$\ln(F_t/B)$$ が残高のバッファ、$$(r_g-\frac12\sigma_p^2)T$$ が平均的な変化です。

**Step 5　発動確率**

$$
\underbrace{\mathrm{Prob}(F_T\lt B)}_{\text{バリア割れの確率}}
\qquad=\qquad
\underbrace{N\bigl(-d_{2,\mathrm{Pen}}\bigr)}_{\text{標準正規の下側確率}}
\tag{30}
$$

> （式の意図・補足）Step 4の同値（$$F_T\lt B\iff Z\lt-d_{2,\mathrm{Pen}}$$）と、$$Z$$ が標準正規であることから従います。Step 3の第1項に代入されます。

**Step 6　発動時の残高の期待値**〔T5を適用〕

$$
\underbrace{\mathbb{E}\bigl[F_T\mathbf{1}\{F_T\lt B\}\bigr]}_{\text{発動時の残高の期待値}}
\qquad=\qquad
\underbrace{F_t\,e^{r_gT}\,N\bigl(-d_{1,\mathrm{Pen}}\bigr)}_{\text{割引前の回収価値}}
\tag{31}
$$

> （式の意図・補足）Step 1の $$F_T$$ にT5（$$a=\sigma_p\sqrt{T}$$、$$k=-d_{2,\mathrm{Pen}}$$）を使うと、指数の項 $$e^{-\sigma_p^2T/2+\sigma_p^2T/2}$$ が消えて $$F_te^{r_gT}$$ が残り、引数が $$k-a=-d_{2,\mathrm{Pen}}-\sigma_p\sqrt{T}$$ になります。この引数を $$-d_{1,\mathrm{Pen}}$$ と置くのが次のStep 7です。

**Step 7　標準化距離 $$d_1$$**

$$
\underbrace{d_{1,\mathrm{Pen}}}_{\text{標準化距離 }d_1}
\qquad=\qquad
\underbrace{\frac{\ln(F_t/B)+\bigl(r_g+\frac12\sigma_p^2\bigr)T}{\sigma_p\sqrt{T}}}_{\text{式(10a)の形}}
\tag{32}
$$

> （式の意図・補足）Step 6で現れた $$d_{2,\mathrm{Pen}}+\sigma_p\sqrt{T}$$ を整理すると、分子のドリフトが $$r_g-\frac12\sigma_p^2$$ から $$r_g+\frac12\sigma_p^2$$ に変わり、式(10a)と一致します。$$d_{1,\mathrm{Pen}}-d_{2,\mathrm{Pen}}=\sigma_p\sqrt{T}$$ が式(10b)です。

**Step 8　式(3)への集約**

$$
\underbrace{P_{\mathrm{Pen}}}_{\text{保証プット価値}}
\qquad=\qquad
\underbrace{B\,e^{-r_gT}N(-d_{2,\mathrm{Pen}})}_{\text{保証支払の現在価値}}
\qquad-\qquad
\underbrace{F_tN(-d_{1,\mathrm{Pen}})}_{\text{下振れ時の回収価値}}
\tag{33}
$$

> （式の意図・補足）Step 3にStep 5・6を代入し、第2項の $$e^{-r_gT}$$ と $$e^{r_gT}$$ を打ち消すと、式(3)になります。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$F_t,\ B_{\mathrm{Pen}}(\lambda),\ r_g,\ \sigma_p,\ T$$ |
| 使う道具 | T4（対数正規）、T5（部分期待値） |
| 使う仮定 | A3、およびリスク中立・対数正規の置き方（本記事による補足） |

**確認**

$$\sigma_p\to 0$$ の極限では、$$F_t e^{r_gT}\gt B$$ なら $$d_{1,\mathrm{Pen}},d_{2,\mathrm{Pen}}\to+\infty$$ で $$P_{\mathrm{Pen}}\to 0$$ になり、確実にバリアを上回る場合の保証が無価値になる、という直観に合います（数値は表B）。

### A.4 式(4)の導出：期待収支の整合条件とダムの機会費用

数値例は、[A.12 の表B](#examples) にある。

**Step 1　期待純増額**〔使う仮定：A1〕

$$
\underbrace{\mathbb{E}_t[\Delta F_t]}_{\text{期待純増額}}
\qquad=\qquad
\underbrace{\tilde{r}_p(\mathbf{w})F_t}_{\text{純期待運用益}}
\qquad-\qquad
\underbrace{\lambda\,\mathrm{Ben}_t}_{\text{充当給付}}
\tag{34}
$$

> （式の意図・補足）式(1)の期待値をとると、$$\mathbb{E}_t[\varepsilon_{t+1}]=0$$ でショック項が消えます。次のStep 2で、これが0以上になる条件を作ります。

**Step 2　残高を減らさない条件**

$$
\underbrace{\lambda}_{\text{カバー率}}
\qquad\le\qquad
\underbrace{\frac{\tilde{r}_p(\mathbf{w})F_t}{\mathrm{Ben}_t}}_{\text{収支から決まる上限}}
\tag{35}
$$

> （式の意図・補足）Step 1が0以上であることを $$\lambda$$ について解いた式で、式(4)の制約と同じ内容です。$$\tilde{r}_p$$ が $$\lambda$$ に依存しない場合の上限で、依存する場合はStep 3・4で扱います。

**Step 3　ダムを含む純期待運用益**

$$
\underbrace{\tilde{r}_p(\mathbf{w})F_t}_{\text{純期待運用益}}
\qquad=\qquad
\underbrace{\tilde{r}^{\mathrm{risk}}F_t}_{\text{全額リスク運用の場合}}
\qquad-\qquad
\underbrace{\bigl(\tilde{r}^{\mathrm{risk}}-r_{\mathrm{dam}}\bigr)m\lambda\,\mathrm{Ben}_t}_{\text{ダムの機会費用}}
\tag{36}
$$

> （式の意図・補足）無リスクのダム資産を給付 $$m$$ 年分（$$F^{\mathrm{dam}}=m\lambda\,\mathrm{Ben}_t$$）持つと、その分は純利回り $$\tilde{r}^{\mathrm{risk}}$$ ではなく $$r_{\mathrm{dam}}$$ しか稼がないので、差が機会費用になります。$$\lambda$$ が上がるとダムも増えるため、収支の上限が下がります（ダムの内訳は、v7 のStep 1を式にしたもの）。

**Step 4　ダム込みの上限**

$$
\underbrace{\bar\lambda_E}_{\text{収支の上限}}
\qquad=\qquad
\underbrace{\frac{\tilde{r}^{\mathrm{risk}}F_t}{\mathrm{Ben}_t\bigl[1+m\bigl(\tilde{r}^{\mathrm{risk}}-r_{\mathrm{dam}}\bigr)\bigr]}}_{\text{ダム込みの上限}}
\tag{37}
$$

> （式の意図・補足）Step 3を式(4)の制約（$$\ge\lambda\mathrm{Ben}_t$$）に入れて $$\lambda$$ について解いたもので、式(14)の $$\bar\lambda_E$$ です。分母の $$m(\tilde{r}^{\mathrm{risk}}-r_{\mathrm{dam}})$$ がダムの分だけ上限を下げます。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$F_t,\ \mathrm{Ben}_t,\ \tilde{r}^{\mathrm{risk}}=r^{\mathrm{risk}}-c^{\mathrm{risk}},\ r_{\mathrm{dam}},\ m$$ |
| 使う仮定 | A1（$$r_p\gt r_g$$）、$$\mathbb{E}[\varepsilon]=0$$ |

**確認**

ダムなし（$$m=0$$）なら $$\bar\lambda_E=\tilde{r}^{\mathrm{risk}}F_t/\mathrm{Ben}_t$$ で、Step 2と一致します。

### A.5 式(5b)の導出：プットのデルタ

数値例は、[A.12 の表B](#examples) にある。

**Step 1　式(3)を残高で微分する**

$$
\underbrace{\frac{\partial P_{\mathrm{Pen}}}{\partial F_t}}_{\text{プットのデルタ}}
\qquad=\qquad
\underbrace{-N(-d_{1,\mathrm{Pen}})}_{\text{直接の項}}
\qquad+\qquad
\underbrace{\frac{F_t\varphi(d_{1,\mathrm{Pen}})-B\,e^{-r_gT}\varphi(d_{2,\mathrm{Pen}})}{F_t\,\sigma_p\sqrt{T}}}_{\text{距離の変化の項}}
\tag{38}
$$

> （式の意図・補足）式(3)の $$F_tN(-d_{1,\mathrm{Pen}})$$ の微分で第1項が出て、$$\partial d_{1,\mathrm{Pen}}/\partial F_t=\partial d_{2,\mathrm{Pen}}/\partial F_t=1/(F_t\sigma_p\sqrt{T})$$ から第2項が出ます。$$\varphi$$ は標準正規の密度です。

**Step 2　密度の恒等式**

$$
\underbrace{F_t\,\varphi(d_{1,\mathrm{Pen}})}_{\text{左辺}}
\qquad=\qquad
\underbrace{B\,e^{-r_gT}\,\varphi(d_{2,\mathrm{Pen}})}_{\text{右辺}}
\tag{39}
$$

> （式の意図・補足）$$\varphi(d_1)/\varphi(d_2)=\exp\{-(d_1^2-d_2^2)/2\}$$ で、$$d_1^2-d_2^2=2[\ln(F_t/B)+r_gT]$$ となるため成り立ちます。Step 1の第2項の分子が0になります。

**Step 3　デルタ**

$$
\underbrace{\frac{\partial P_{\mathrm{Pen}}}{\partial F_t}}_{\text{プットのデルタ}}
\qquad=\qquad
\underbrace{-\bigl(1-N(d_{1,\mathrm{Pen}})\bigr)}_{\text{符号付きのデルタ}}
\tag{40}
$$

> （式の意図・補足）Step 1の第2項をStep 2で消し、$$N(-d)=1-N(d)$$ を使うと、デルタは $$-(1-N(d_{1,\mathrm{Pen}}))$$ だけになります。この絶対値が式(5b)の左辺です。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$F_t,\ B_{\mathrm{Pen}}(\lambda),\ r_g,\ \sigma_p,\ T$$ |
| 使う道具 | 式(3)、式(10)、標準正規の密度 $$\varphi$$ |

**確認**

$$\sigma_p\to 0$$ で $$F_t\gt B$$ なら $$d_{1,\mathrm{Pen}}\to+\infty$$ となりデルタは0、$$F_t\lt B$$ ならデルタは1（バリアを割ったプットは残高と1対1で動く）となり、プットの直観に合います。

### A.6 式(7)の導出：純債務の後方代入

数値例は、[A.12 の表B](#examples) にある。ここでは、期ごとの資産取得 $$A_t$$（新規取得額）と残高 $$S_t$$ を区別します（取得時点ごとの読みは本記事による補足）。

**Step 1　負債の遷移**〔使う仮定：A2〕

$$
\underbrace{D_t}_{\text{期末の負債}}
\qquad=\qquad
\underbrace{R^D_tD_{t-1}}_{\text{利払い込みの負債}}
\qquad+\qquad
\underbrace{G_t-T_t}_{\text{基礎的財政赤字}}
\qquad+\qquad
\underbrace{A_t}_{\text{資産の新規取得}}
\tag{41}
$$

> （式の意図・補足）負債は、前期の負債に利払いを加えたものに、基礎的財政赤字と資産の新規取得（負債で調達）を加えて増えます。次のStep 2の資産側と合わせて純債務の遷移（Step 3）を作ります。

**Step 2　資産残高の遷移**

$$
\underbrace{S_t}_{\text{期末の資産残高}}
\qquad=\qquad
\underbrace{R^A_tS_{t-1}}_{\text{運用後の資産}}
\qquad+\qquad
\underbrace{A_t}_{\text{新規取得}}
\tag{42}
$$

> （式の意図・補足）資産残高は、前期の残高に運用リターンをかけたものに、新規取得を加えたものです。式(7)の $$A_{t-j}$$ は、この新規取得の列です。

**Step 3　純債務の遷移**

$$
\underbrace{ND_t}_{\text{期末の純債務}}
\qquad=\qquad
\underbrace{R^D_tND_{t-1}}_{\text{利払い込みの純債務}}
\qquad+\qquad
\underbrace{G_t-T_t}_{\text{基礎的財政赤字}}
\qquad-\qquad
\underbrace{\bigl(R^A_t-R^D_t\bigr)S_{t-1}}_{\text{スプレッド収益}}
\tag{43}
$$

> （式の意図・補足）Step 1からStep 2を引き（$$ND_t=D_t-S_t$$）、$$R^D_tD_{t-1}-R^A_tS_{t-1}=R^D_tND_{t-1}-(R^A_t-R^D_t)S_{t-1}$$ と書き換えます。資産の超過リターンが純債務を減らす式(7)第2項の源です。$$t=0$$ では $$ND_0=ND_{-1}+(G_0-T_0)$$ とします。

**Step 4　後方代入**

$$
\begin{aligned}
\underbrace{ND_t}_{\text{期末の純債務}}
&=\underbrace{\sum_{u=0}^{t}R^D_{u,t}\bigl(G_u-T_u\bigr)}_{\text{赤字の累積}}
-\underbrace{\sum_{u=1}^{t}R^D_{u,t}\bigl(R^A_u-R^D_u\bigr)S_{u-1}}_{\text{スプレッド収益の累積}}\\
&\quad+\underbrace{R^D_{0,t}\,ND_{-1}}_{\text{初期残高の持ち越し}}
\end{aligned}
\tag{44}
$$

> （式の意図・補足）Step 3を $$u=0,\dots,t$$ について繰り返し代入すると、各期の項が、その期から $$t$$ 期までの累積負債コスト $$R^D_{u,t}$$ をかけた形で足し上がります。次のStep 5・6で、第2項を取得時点ごとの和に直します。

**Step 5　資産残高の取得時点別分解**

$$
\underbrace{S_{u-1}}_{\text{資産残高}}
\qquad=\qquad
\underbrace{\sum_{j=0}^{u-1}A_j\,R^A_{j,u-1}}_{\text{取得時点ごとの運用後の価値}}
\tag{45}
$$

> （式の意図・補足）Step 2を繰り返し代入した形で、時点 $$j$$ に取得した資産が $$u-1$$ 期までに $$R^A_{j,u-1}$$ 倍になるという意味です。

**Step 6　和の入れ替えとT6**〔T6を適用〕

$$
\underbrace{\sum_{u=1}^{t}R^D_{u,t}\bigl(R^A_u-R^D_u\bigr)S_{u-1}}_{\text{スプレッド収益の累積}}
\qquad=\qquad
\underbrace{\sum_{j=0}^{t}A_j\bigl(R^A_{j,t}-R^D_{j,t}\bigr)}_{\text{取得時点別の累積差}}
\tag{46}
$$

> （式の意図・補足）Step 5を代入して $$u$$ と $$j$$ の和を入れ替え、内側の和にT6を使うと、各取得時点 $$j$$ について累積リターンの差 $$R^A_{j,t}-R^D_{j,t}$$ だけが残ります（$$j=t$$ の項は0）。

**Step 7　GDPで割る**

$$
\underbrace{Y_t}_{t\text{期のGDP}}
\qquad=\qquad
\underbrace{Y_{u}\,X_{u,t}}_{u\text{期のGDP × 累積成長率}}
\tag{47}
$$

> （式の意図・補足）Step 4にStep 6を代入し、両辺を $$Y_t$$ で割って、各項で $$Y_t=Y_uX_{u,t}$$ を使うと、式(7)になります（$$ND_{-1}$$ の項も同様に $$Y_{-1}$$ を使う）。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$G_u-T_u,\ A_j,\ R^D,\ R^A,\ X,\ ND_{-1}$$ |
| 使う道具 | T6（和の打ち消し） |
| 使う仮定 | A2（資産を負債で調達する構造） |

**確認**

資産取得がゼロ（$$A_j\equiv 0$$）なら第2項が消え、$$ND_t$$ は赤字の累積と初期残高の持ち越しだけで決まる、という普通の政府債務の後方代入に一致します。数値では、式(7)の値と、Step 3の1期の遷移式の値が一致することを表Bで確かめます。

### A.7 式(8)の導出：定常状態の純債務比率条件

数値例は、[A.12 の表B](#examples) にある。ここでは、定常状態の $$A$$ を資産残高（A.6の $$S$$）と読み、基礎的財政赤字 $$G_{t+1}-T_{t+1}$$ は $$t+1$$ 期のGDPに対する比で表します（本記事による補足）。

**Step 1　1期の純債務の遷移**〔A.6のStep 3〕

$$
\underbrace{ND_{t+1}}_{\text{翌期の純債務}}
\qquad=\qquad
\underbrace{R^D\,ND_t}_{\text{利払い込みの純債務}}
\qquad+\qquad
\underbrace{G_{t+1}-T_{t+1}}_{\text{基礎的財政赤字}}
\qquad-\qquad
\underbrace{\bigl(R^A-R^D\bigr)A_t}_{\text{スプレッド収益}}
\tag{48}
$$

> （式の意図・補足）A.6のStep 3を、利回りと比率が一定の定常状態に当てはめた式です。次のStep 2でGDP比に直します。

**Step 2　GDP比の定常条件**

$$
\underbrace{\frac{ND}{Y}}_{\text{純債務比率}}
\qquad=\qquad
\underbrace{\frac{R^D}{1+x}\frac{ND}{Y}}_{\text{持ち越し}}
\qquad-\qquad
\underbrace{\frac{R^A-R^D}{1+x}\frac{A}{Y}}_{\text{スプレッド収益}}
\qquad+\qquad
\underbrace{\frac{G-T}{Y}}_{\text{赤字}}
\tag{49}
$$

> （式の意図・補足）Step 1の両辺を $$Y_{t+1}=(1+x)Y_t$$ で割り、比率が時間を通じて一定であると置きます。左辺と右辺の第1項の差が、成長と利払いの差になります。

**Step 3　赤字について整理**

$$
\underbrace{\frac{G-T}{Y}}_{\text{赤字}}
\qquad=\qquad
\underbrace{\frac{x-r^D}{1+x}\frac{ND}{Y}}_{\text{ドーマー項}}
\qquad+\qquad
\underbrace{\frac{r^A-r^D}{1+x}\frac{A}{Y}}_{\text{スプレッド項}}
\tag{50}
$$

> （式の意図・補足）Step 2を移項し、$$1-R^D/(1+x)=(x-r^D)/(1+x)$$、$$R^A-R^D=r^A-r^D$$ を使うと、式(8)の左右を入れ替えた形になります。v7 の第2項 $$(x-r^D)D/Y$$ との差は $$(x-r^D)A/\bigl((1+x)Y\bigr)$$ で、$$D=ND+A$$ から生じます。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$x,\ r^D,\ r^A,\ ND/Y,\ A/Y$$ |
| 使う道具 | A.6のStep 3（1期の遷移式） |

**確認**

資産がゼロ（$$A=0$$）なら、式(8)は $$(x-r^D)\,ND/Y/(1+x)=(G-T)/Y$$ となり、$$r^D\lt x$$ のときだけ赤字を維持できるという、標準のドーマー条件に戻ります。

### A.8 式(9)の導出：無裁定のリスク価格

数値例は、[A.12 の表B](#examples) にある。

**Step 1　無裁定条件から共分散の形へ**

$$
\underbrace{\mathbb{E}_t\bigl[R^e\bigr]}_{\text{期待超過リターン}}
\qquad=\qquad
\underbrace{-\frac{\mathrm{Cov}_t\bigl(M_{t+1},R^e\bigr)}{\mathbb{E}_t[M_{t+1}]}}_{\text{SDFとの共分散}}
\tag{51}
$$

> （式の意図・補足）超過リターン $$R^e$$ の価格が0（$$\mathbb{E}_t[M_{t+1}R^e]=0$$）という無裁定条件を、共分散で展開して $$\mathbb{E}_t[R^e]$$ について解いた式です。SDFと負の共分散を持つ資産ほど期待超過リターンが高くなります。

**Step 2　ベータの形**

$$
\underbrace{\mathbb{E}_t\bigl[R^e\bigr]}_{\text{期待超過リターン}}
\qquad=\qquad
\underbrace{\beta}_{\text{SDFベータ}}
\;\;
\underbrace{\alpha_t}_{\text{SDFの分散比率}}
\tag{52}
$$

> （式の意図・補足）$$\beta\equiv-\mathrm{Cov}_t(M_{t+1},R^e)/\mathrm{Var}_t(M_{t+1})$$、$$\alpha_t\equiv\mathrm{Var}_t(M_{t+1})/\mathbb{E}_t[M_{t+1}]$$ と置くと、Step 1の右辺が $$\beta\alpha_t$$ に書けます。リスクの量（$$\beta$$）と価格（$$\alpha_t$$）に分かれます。

**Step 3　負債のベータの時価加重**〔使う仮定：A2〕

$$
\underbrace{\beta^D_t}_{\text{負債のベータ}}
\qquad=\qquad
\underbrace{\left(1-\frac{A_t}{D_t}\right)\beta^S_t+\frac{A_t}{D_t}\beta^A_t}_{\text{時価加重の合成}}
\tag{53}
$$

> （式の意図・補足）政府債務の価値が、将来の財政余剰の現在価値（ウェイト $$1-A_t/D_t$$）と資産（ウェイト $$A_t/D_t$$）の合計で裏づけられると見なすと、ベータは時価加重の平均になります（この見方は、Jiang ほか（2024）の評価式に沿った、本記事による補足）。Step 2に代入した $$\beta^D_t\alpha_t$$ が、式(9)の第2項です。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$M_{t+1},\ R^e,\ \beta^S_t,\ \beta^A_t,\ A_t/D_t$$ |
| 使う仮定 | A2、無裁定（$$\mathbb{E}_t[M_{t+1}R^e]=0$$） |

**確認**

資産がゼロ（$$A_t=0$$）なら $$\beta^D_t=\beta^S_t$$ で、第2項は財政余剰のリスクだけで決まります。実際の超過リターンが理論値に一致すれば $$\omega_t=0$$ です。

### A.9 式(12)の導出：SAaRと危機確率の同値

数値例は、[A.12 の表B](#examples) にある。

**Step 1　分位点の定義**〔$$V_{\mathrm{Sov},T}$$ の分布は連続と仮定〕

$$
\underbrace{\mathrm{Prob}\bigl(V_{\mathrm{Sov},T}\le\mathrm{SAaR}_\alpha\bigr)}_{\text{分位点以下の確率}}
\qquad=\qquad
\underbrace{\alpha}_{\text{許容確率}}
\tag{54}
$$

> （式の意図・補足）$$\mathrm{SAaR}_\alpha$$ を、$$V_{\mathrm{Sov},T}$$ の下側確率がちょうど $$\alpha$$ になる点として定義します。分布が連続であることは、本記事による補足です。

**Step 2　累積分布関数の単調性**

$$
\underbrace{\mathrm{Prob}\bigl(V_{\mathrm{Sov},T}\le V_{\min}\bigr)}_{\text{危機の確率}}
\qquad\le\qquad
\underbrace{\mathrm{Prob}\bigl(V_{\mathrm{Sov},T}\le\mathrm{SAaR}_\alpha\bigr)}_{\text{分位点以下の確率}}
\tag{55}
$$

> （式の意図・補足）$$\mathrm{SAaR}_\alpha\ge V_{\min}$$ なら、累積分布関数が増加関数であることから、$$V_{\min}$$ 以下の確率は分位点以下の確率以下です。Step 1より右辺は $$\alpha$$ なので式(12)の「$$\Rightarrow$$」が従い、逆向きも同じ論法で成り立ちます。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$V_{\mathrm{Sov},T}$$ の分布、$$V_{\min},\ \alpha$$ |
| 使う道具 | 累積分布関数の単調性 |

**確認**

式(6a)は式(12)の右辺そのものなので、両者が同じ制約であることを確かめられます。

### A.10 式(13)の導出：金利変化の家計への分配効果

数値例は、[A.12 の表B](#examples) にある。

**Step 1　家計の異時点間予算**〔本記事による補足〕

$$
\underbrace{PV\bigl(c-y\bigr)_i}_{\text{超過消費の現在価値}}
\qquad=\qquad
\underbrace{\theta_i}_{\text{金融資産額}}
\tag{56}
$$

> （式の意図・補足）家計の将来の超過消費（消費 $$-$$ 所得）の現在価値を、保有する金融資産でちょうど賄えるものと置きます。この等式が成り立つことは、本記事による補足で、式(13)の係数の形を決めます。

**Step 2　資産側の変化**〔T2を適用〕

$$
\underbrace{d\theta_i}_{\text{資産の変化}}
\qquad=\qquad
\underbrace{-D_i^{\theta}\theta_i\,d\ln R}_{\text{資産デュレーションの影響}}
\tag{57}
$$

> （式の意図・補足）保有資産の価値は、T2より、$$D_i^{\theta}$$ に比例して金利上昇で下がります。預金中心（$$D_i^{\theta}\approx 0$$）なら、ほとんど動きません。

**Step 3　超過消費側の変化**〔T2を適用〕

$$
\underbrace{d\,PV(c-y)_i}_{\text{超過消費の現在価値の変化}}
\qquad=\qquad
\underbrace{-D_i^{c-y}\theta_i\,d\ln R}_{\text{超過消費デュレーションの影響}}
\tag{58}
$$

> （式の意図・補足）超過消費の現在価値も、T2とStep 1（$$PV(c-y)_i=\theta_i$$）より、$$D_i^{c-y}$$ に比例して金利上昇で下がります。将来にかけて消費が資産より多い（$$D_i^{c-y}$$ が大きい）人ほど、金利低下で必要な原資が膨らみます。

**Step 4　厚生変化**

$$
\underbrace{\Delta W_i}_{\text{厚生変化}}
\qquad=\qquad
\underbrace{d\theta_i}_{\text{資産側}}
\qquad-\qquad
\underbrace{d\,PV(c-y)_i}_{\text{必要原資の側}}
\tag{59}
$$

> （式の意図・補足）貨幣換算の厚生変化を、資産の変化から、必要な原資の変化を引いたものとして置きます。Step 2・3を代入して整理すると式(13)の $$(D_i^{c-y}-D_i^{\theta})\,\theta_i\,d\ln R$$ になります。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$D_i^{\theta},\ D_i^{c-y},\ \theta_i,\ d\ln R$$ |
| 使う道具 | T2（価格の弾力性） |
| 使う仮定 | $$PV(c-y)_i=\theta_i$$（本記事による補足）、一階近似 |

**確認**

$$D_i^{c-y}=D_i^{\theta}$$ なら $$\Delta W_i=0$$ で、資産と将来の必要原資のデュレーションが揃った家計は金利変化の影響を受けない、という直観に合います。

### A.11 式(14)の導出：上限の最小値と、デルタ上限の閉形式

数値例は、[A.12 の表B](#examples) にある。

**Step 1　実行可能な $$\lambda$$ の集合**〔使う仮定：A4、S1〕

$$
\underbrace{\Lambda}_{\text{実行可能な集合}}
\qquad=\qquad
\underbrace{\bigl[\,0,\ \min\{\bar\lambda_E,\bar\lambda_P,\bar\lambda_\Delta,\bar\lambda_S\}\,\bigr]}_{\text{4つの上限の最小まで}}
\tag{60}
$$

> （式の意図・補足）式(4)(5a)(5b)(6)はいずれも $$\lambda$$ の上限を与える（バリアが $$\lambda$$ とともに増える、S1）ので、すべてを満たす $$\lambda$$ は、最小の上限までの区間です。

**Step 2　最適解**〔使う仮定：S1〕

$$
\underbrace{\lambda^{\ast}}_{\text{最適カバー率}}
\qquad=\qquad
\underbrace{\max\Lambda}_{\text{実行可能な最大値}}
\qquad=\qquad
\underbrace{\min\{\bar\lambda_E,\bar\lambda_P,\bar\lambda_\Delta,\bar\lambda_S\}}_{\text{4つの上限の最小}}
\tag{61}
$$

> （式の意図・補足）$$U$$ が $$\lambda$$ について増加的（S1）なので、実行可能な集合の最大値が最適解で、Step 1より式(14)の第1行になります。

**Step 3　デルタ上限を与えるバリア**〔$$z\equiv N^{-1}(1-\bar\Delta)$$〕

$$
\underbrace{\bar B_\Delta}_{\text{デルタ上限のバリア}}
\qquad=\qquad
\underbrace{F_t\exp\Bigl[\bigl(r_g+\tfrac12\sigma_p^2\bigr)T-z\,\sigma_p\sqrt{T}\Bigr]}_{\text{式(10a)を }d_1=z\text{ で解く}}
\tag{62}
$$

> （式の意図・補足）式(5b)が等号になるのは $$d_{1,\mathrm{Pen}}=z$$ のときで、式(10a)の $$d_{1,\mathrm{Pen}}=z$$ を $$B$$ について解いたものです。$$1-N(d_1)$$ は $$B$$ の増加関数なので、$$B\le\bar B_\Delta$$ が式(5b)と同値になります。

**Step 4　デルタ上限のカバー率**

$$
\underbrace{\bar\lambda_\Delta}_{\text{デルタの上限}}
\qquad=\qquad
\underbrace{B_{\mathrm{Pen}}^{-1}\bigl(\bar B_\Delta\bigr)}_{\text{バリアを }\lambda\text{ に換算}}
\tag{63}
$$

> （式の意図・補足）$$B_{\mathrm{Pen}}(\lambda)$$ が $$\lambda$$ の増加関数（正則条件）なので、Step 3のバリアを $$\lambda$$ に戻します。設例では $$B_{\mathrm{Pen}}(\lambda)=750\lambda$$（給付15年分、v7のStep 2）と置くので、$$\bar\lambda_\Delta=\bar B_\Delta/750$$ です。

**Step 5　ボラティリティへの感応度**

$$
\underbrace{\frac{\partial\ln\bar B_\Delta}{\partial\sigma_p}}_{\text{バリア上限の感応度}}
\qquad=\qquad
\underbrace{\sqrt{T}\,\bigl(\sigma_p\sqrt{T}-z\bigr)}_{\text{括弧内の符号で決まる}}
\tag{64}
$$

> （式の意図・補足）Step 3の対数をとって $$\sigma_p$$ で微分したものです。$$\sigma_p\sqrt{T}\lt z$$ の範囲では負なので、ボラティリティが上がるとバリア上限（したがって $$\bar\lambda_\Delta$$）が下がり、1.7節の比較静学の根拠になります。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$F_t,\ r_g,\ \sigma_p,\ T,\ \bar\Delta$$、各上限 $$\bar\lambda_E,\bar\lambda_P,\bar\lambda_S$$ |
| 使う仮定 | A4、S1（単調性） |

**確認**

デルタ上限を緩める（$$\bar\Delta\to 0.5$$）と $$z\to 0$$ なので、$$\bar B_\Delta=F_t\exp[(r_g+\frac12\sigma_p^2)T]$$ となり、残高に近いバリアまで許されるようになります（数値は表B）。

### A.12 共通基準設例と全数式の具体的計算 {#examples}

以下の基準設例値を用いて、全数式の具体的計算を行う。基準値は v7 の入力パラメータを引き継ぎ、結果の値はすべて式から計算した（v7 の記載値と異なる箇所は、表D にまとめた）。

**基準設例の連結図（$$t=0$$、単位：兆円）**

```
【統合政府（一般政府＋中央銀行＋公的年金ファンド）の連結バランスシート】
  資産 A_0 = 400                              負債 D_0 = 1,000（短期、D^L = 1.0年）
   ・ソブリン・ファンド F_0 = 250              純債務 ND_0 = 600（D^ND = -8.33年）
     （リスク資産 220 ＋ 無リスクダム 30）
   ・外貨準備等 R_FX = 150（D^A = 15.0年）
  拡張項目：NFA = 750、その他暗黙保証 P_Other = 49.6（仮設）、年金保証プット P_Pen = 0.057
  統合ソブリン資産 V_Sov,0 = 150 + 750 + 250 - 49.6 - 0.057 = 1,100.34

【年率フロー（λ = 0.20、平常時）】
  ファンド運用益 4.58% x 250 = +11.45 ─┬▶ 年金給付への充当 λBen = 0.20 x 50 = ▲10.00
                                       └▶ ファンド残高への再投資         = + 1.45
  年金給付 Ben = 50 = ファンド充当 10 ＋ 保険料 40（現役世代、(1-λ)Ben）
  連結の基礎的財政赤字 = 一般歳出 76 ＋ 年金給付 50 − 税収 70 − 保険料 40 = 16.0（GDP比 2.67%）
  利払い 1.5% x 1,000 = ▲15.0、外貨準備等の運用益 4.0% x 150 = +6.0
  純債務の増加 = 16.0 ＋ 15.0 − 6.0 − 11.45 = +13.55（成長 2% x 600 = 12.0 より 1.55 大きい）

【家計】θ_1 = 600（預金中心、D_1^θ = 0.5）、θ_2 = 1,400（株式・長期債、D_2^θ = 8.0）
```

| 記号・項目 | 意味 | 基準設例値 |
|---|---|---|
| $$Y_0,\ x,\ r_g,\ R$$ | 名目GDP、名目成長率、調達実質金利、金利ファクター | $$Y_0=600,\ x=2.0\%,\ r_g=1.5\%,\ R=1.015$$ |
| $$\mathrm{Ben},\ \lambda$$ | 年金総給付、採用するカバー率（入力） | $$\mathrm{Ben}=50,\ \lambda=0.20$$ |
| $$F,\ F^{\mathrm{risk}},\ F^{\mathrm{dam}}$$ | ファンド残高、リスク資産、無リスクダム（給付3年分） | $$250,\ 220,\ 30$$ |
| $$r^{\mathrm{risk}},\ c^{\mathrm{risk}},\ r_{\mathrm{dam}},\ m$$ | リスク資産の利回り・ヘッジコスト、ダムの利回り、ダムの年数（入力） | $$5.5\%,\ 0.5\%,\ 1.5\%,\ 3$$ |
| $$r_p,\ c,\ \tilde r_p$$ | ファンド全体の期待利回り、コスト率、純利回り（結果） | $$5.02\%,\ 0.44\%,\ 4.58\%$$ |
| $$\sigma_p,\ T$$ | ボラティリティ（平時、危機時）、評価ホライズン | $$10\%\ (28\%),\ 5$$ |
| $$D_0,\ A_0,\ ND_0$$ | 負債、資産、純債務 | $$1000,\ 400,\ 600$$ |
| $$D^L,\ D^A,\ D^{ND},\ D^{T-G}$$ | 各デュレーション（$$D^{ND}$$ は結果、$$D^{T-G}$$ は仮設） | $$1,\ 15,\ -8.33,\ -6.0$$ 年 |
| $$B_{\mathrm{Pen}}(\lambda)$$ | 保証バリア（設例の置き方：給付15年分） | $$B_{\mathrm{Pen}}(\lambda)=750\lambda$$、$$B(0.20)=150$$ |
| $$\bar P,\ \bar\Delta,\ \alpha,\ V_{\min},\ \bar D_{\text{gap}}$$ | 各上限（入力） | $$2.0,\ 0.25,\ 5\%,\ 850,\ 3.0$$ |
| $$r^A,\ r^D,\ (G-T)/Y$$ | 資産の平均利回り（結果）、負債コスト、連結の基礎的財政赤字比 | $$4.3625\%,\ 1.5\%,\ 16.0/600$$ |
| $$R_{\mathrm{FX}},\ \mathrm{NFA},\ P_{\mathrm{Other}}$$ | 外貨準備（利回り 4.0%）、ネット財政資産、その他暗黙保証（仮設） | $$150,\ 750,\ 49.6$$ |
| $$\theta_i,\ D_i^{\theta},\ D_i^{c-y}$$ | 家計の金融資産、資産・超過消費のデュレーション | $$(600,\ 0.5,\ 10.5),\ (1400,\ 8.0,\ 3.0)$$ |
| $$\beta^S,\ \beta^A,\ \alpha_t$$ | SDFベータ、SDFの分散比率（積 1.5% が与件、分解は仮設） | $$1.0,\ 2.25,\ 1.0\%$$ |
| $$ND_{-1}/Y_{-1}$$ | 式(7)の初期純債務（$$ND_0=600$$ に合わせた仮設） | $$584/600$$ |

基準値は、前提 A1〜A4 と正則条件をすべて満たす（$$r_p=5.02\%\gt r_g=1.5\%$$、$$D^L=1\lt D^A=15$$、$$B(\lambda)$$ は増加関数、各上限は正）。

**表A：本文の式の計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) 積立動態 | $$\tilde r_pF-\lambda\mathrm{Ben}+\sigma_pF\varepsilon=0.0458\times250-0.20\times50+0.10\times250\,\varepsilon$$ | $$\varepsilon=0:\ +1.45,\quad\varepsilon=-1:\ -23.55\ (F_1=226.45)$$ | 期待純増額は +1.45 兆円で、1標準偏差の下振れでは −23.55 兆円となり、ショック項が積立を逆転させる式の意図どおり |
| (1) c(w) の内訳例（補助。式番号なし） | $$c=(i_{USD}-i_{JPY})-b=(4.0-1.0)-(-1.2)\ [\%],\ \ 6.0-c$$ | $$c=4.2\%,\ \text{円建て利回り }1.8\%\ (b=0\text{ のとき }3.0\%)$$ | CIP乖離 b が −1.2% に広がるとヘッジコストが 3.0% から 4.2% に増え、円建て利回りを 1.8% に下げる（v7 §1.2④と同値） |
| (2) 純債務の金利弾力性 | $$-D^{ND}=8.333;\ \ ND\times(1+0.0833)=600\times1.0833$$ | $$+8.33,\ \ ND:600\to650\ (+50)$$ | $$D^{{ND}}$$ が負なので弾力性は正で、金利 +1% が純債務を 600 から 650 へ増やすという式の意図どおり |
| (3) 保証プット価値 | $$150\,e^{-0.015\times5}N(-2.508)-250\,N(-2.732)=0.8446-0.7876$$ | $$P_{\mathrm{Pen}}=0.0570\ \text{（平時）},\ \ 21.02\ \text{（}F=184,\sigma_p=28\%\text{）}$$ | 平時は 0.057 兆円にすぎないが、危機条件では 21.02 兆円へ約 370 倍となり、非線形に増えるという式の意図どおり |
| (4) 期待収支の整合条件 | $$\tilde r_pF=0.0458\times250=11.45\ \ge\ \lambda\mathrm{Ben}=0.20\times50=10.00$$ | $$\text{成立（余裕 }+1.45\text{）},\ \bar\lambda_E=0.2262$$ | 純期待運用益 11.45 が充当給付 10.0 を上回り、λ=0.20 が収支の上限 0.2262 の内側に収まる |
| (5a) プット価値の上限 | $$P_{\mathrm{Pen}}=0.0570\ \le\ \bar P=2.0\ \ (\text{平時で評価})$$ | $$\text{成立},\ \bar\lambda_P=0.2662\ (\bar B=199.7)$$ | 平時のプット価値 0.057 は上限 2.0 を大きく下回り、バリア 199.7（λ=0.266）まで許される |
| (5b) プットのデルタの上限 | $$1-N(d_1)=1-N(0.759)\ \ (F=184,\sigma_p=28\%,B=150)\ \le\ \bar\Delta=0.25$$ | $$\text{成立}\ (0.2239),\ \text{平時 }0.0032,\ \ \bar\lambda_\Delta=0.2109$$ | ストレス時のデルタ 0.2239 が上限 0.25 の内側で、デルタ上限が最も厳しい上限 0.2109 を与える |
| (6a) SAaR・危機確率の制約 | $$\mathrm{Prob}(V_{\mathrm{Sov},T}\le850)=3.2\%\ \le\ \alpha=5\%\ \ (\text{仮設})$$ | $$\text{成立（仮設の確率で）}$$ | 仮設の危機確率 3.2% は許容 5% を下回る。確率は基準パラメータから決まらないため仮設（数値計算の対象外） |
| (6b) デュレーション乖離 | $$\lvert-8.33-(-6.0)\rvert=2.33\ \le\ \bar D_{\text{gap}}=3.0\ \ (D^{T-G}\text{ は仮設})$$ | $$2.33\ \le\ 3.0\ \text{成立}$$ | 仮設の $$D^{{T-G}}=-6.0$$ のもとで乖離 2.33 年が上限 3.0 年の内側に収まる |
| (7) 純債務の動態（GDP比）、$$t=1$$ | $$\text{第1項}=0.0267+0.0267\times\tfrac{1.015}{1.02}=0.05320;\ \text{第2項}=\tfrac{400}{600}\times\tfrac{1.043625-1.015}{1.02}=0.01871;\ \text{第3項}=\tfrac{1.015}{1.02}\times0.97333=0.96856$$ | $$ND_1/Y_1=0.05320-0.01871+0.96856=1.00306$$ | 資産のスプレッド収益 1.87% が赤字と利払いの増加を打ち消し、純債務比率が 1.0000 から 1.0031 へ小幅の上昇にとどまる |
| (8) 定常の純債務比率条件 | $$\tfrac{0.02862}{1.02}\times0.6667+\tfrac{0.005}{1.02}\times1.0000=0.01871+0.00490$$ | $$(G-T)/Y=0.02361\ (14.17\text{ 兆円}),\ \ \omega\to0\ (r^D=2.5\%)\text{ では }0.00727$$ | 維持できる赤字枠は GDP比 2.36%（約 14.2 兆円）で、基準の連結赤字 2.67% が上回るため比率は微増し、(7) の結果と向きが合う |
| (9) リターン・ウェッジ | $$\omega=(1.5\%-1.0\%)-\bigl[0.6\times1.0+0.4\times2.25\bigr]\times1.0\%$$ | $$\omega_0=0.5\%-1.50\%=-1.0\%$$ | 実際の超過リターン 0.5% が理論値 1.5% を下回り ω=−1.0%（金融抑圧）となる。β と α の分解は仮設 |
| (10a) 標準化距離 $$d_1$$ | $$\tfrac{\ln(250/150)+(0.015+0.005)\times5}{0.10\sqrt5}=\tfrac{0.5108+0.1000}{0.2236}$$ | $$d_1=2.732\ (\text{平時}),\ \ 0.759\ (\text{ストレス}F=184,\sigma_p=28\%)$$ | 平時は距離 2.73 と大きいが、ストレスで 0.76 に縮み、危機に近づくという式の意図どおり |
| (10b) 標準化距離 $$d_2$$ | $$d_2=d_1-\sigma_p\sqrt T=2.732-0.2236$$ | $$d_2=2.508\ (\text{平時}),\ \ 0.133\ (\text{ストレス})$$ | d2 は d1 より 0.2236 小さく、式(3)の第1項（保証支払）に入る距離になる |
| (11) 統合ソブリン資産価値 | $$150+750+250-49.6-0.057\ \ (\text{平時});\quad150+650+184-110\ \ (\text{複合危機})$$ | $$V_{\mathrm{Sov},0}=1,100.34,\ \ V_{\mathrm{Sov},T}=874$$ | 危機では資産側の減少と保証プットの増加で 1,100 から 874 へ下がる（危機の NFA・プット合計は仮設） |
| (12) SAaR制約 | $$\mathrm{SAaR}_{0.05}=874\ \ge\ V_{\min}=850\ \ (\text{仮設})$$ | $$\text{成立。}\ \mathrm{Prob}(V\le850)=3.2\%\le5\%\text{ と同値}$$ | 分位点 874 が閾値 850 を上回ることと、危機確率 3.2% が 5% 以下であることが同時に成り立つ（仮設の分布） |
| (13) 家計の厚生変化 | $$\Delta W_1=(10.5-0.5)\times600\times(-0.01);\ \ \Delta W_2=(3.0-8.0)\times1400\times(-0.01)$$ | $$\Delta W_1=-60,\ \ \Delta W_2=+70\ \text{（兆円）}$$ | 金利が 1% 下がると、預金中心の若年層は −60、長期資産中心の高齢層は +70 兆円となり、逆進的な分配という式の意図どおり |
| (14) 主要帰結（最適カバー率） | $$\bar\lambda_E=0.2262,\ \bar\lambda_P=0.2662,\ \bar\lambda_\Delta=0.2109,\ \bar\lambda_S=\text{—}$$ | $$\lambda^{\ast}=\min=\bar\lambda_\Delta=0.2109;\ \text{採用値 }0.20\ \text{は内側}$$ | 最小の上限はデルタ制約の 0.2109 で、基準設例が採る 0.20 はすべての上限の内側（v7 は 0.20 を境界としていた） |

**表B：付録の道具と導出の式の計算**

| 対象 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| T1 デュレーション（道具の単独例、基準値とは別） | $$CF=(40,60),\ R=1.015:\ D=\tfrac{1\times40/1.015+2\times60/1.015^2}{PV}$$ | $$PV=97.65,\ D=1.5964$$ | 時点1と2の価値加重平均が 1.596 年となり、1年と2年の間に収まる |
| T2 価格の弾力性（道具の単独例、基準値とは別） | $$\text{同じ }CF\text{ で }\ln R\text{ を微小に動かした数値微分}$$ | $$\partial\ln PV/\partial\ln R=-1.5964=-D$$ | 数値微分が −D と一致し、デュレーションが弾力性であることを確認 |
| T3 純債務デュレーション | $$\tfrac{1000\times1-400\times15}{600}$$ | $$D^{ND}=-8.333$$ | 時価加重の差が −8.33 年となり、負債側より資産側が長い構造を表す |
| T4 対数正規（残高の中心値と期待値） | $$250\,e^{(0.015-0.005)\times5};\ \ \times e^{0.025}$$ | $$262.82;\ \ E[F_T]=269.47=250\,e^{0.075}$$ | リスク中立の期待値が $$250e^{{0.075}}$$ と一致し、ドリフトが $$r_g$$ になっている |
| T5 部分期待値 | $$a=0.2236,\ k=-2.508:\ \int_{-\infty}^{k}e^{az}\varphi(z)dz\ \text{と}\ e^{a^2/2}N(k-a)$$ | $$0.003230\ \text{（数値積分）}=0.003230\ \text{（式）}$$ | 数値積分と式の右辺が 6桁まで一致する |
| T6 和の打ち消し（道具の単独例、基準値とは別） | $$R^D=(1.01,1.02,1.03),\ R^A=(1.05,1.04,1.06),\ j=0,\ t=3$$ | $$\text{左辺 }0.096414=\text{右辺 }R^A_{0,3}-R^D_{0,3}$$ | 3期の和が両端の差 0.096414 に打ち消し合って一致する |
| A.2 Step 1（式(21)） | $$1000-400$$ | $$ND=600$$ | 負債 1,000 から資産 400 を引いた純債務が 600 で、基準の貸借対照表どおり |
| A.2 Step 2（式(22)） | $$-1\times1000$$ | $$\partial D/\partial\ln R=-1000$$ | 短期負債の感応度は −1,000 で、デュレーション1年の小ささを表す |
| A.2 Step 3（式(23)） | $$-15\times400$$ | $$\partial A/\partial\ln R=-6000$$ | 長期資産の感応度は −6,000 で、負債側の6倍に及ぶ |
| A.2 Step 4（式(24)） | $$-1000+6000$$ | $$\partial ND/\partial\ln R=+5000$$ | 資産側の減少が負債側を上回り、純債務が増える向きに働く |
| A.2 Step 5（式(25)） | $$5000/600;\ \ -D^{ND}=-(-8.333)$$ | $$8.333=8.333$$ | 両辺が 8.333 で一致し、式(2)の弾力性が得られる |
| A.2 確認 | $$A_t=0:\ D^{ND}=\tfrac{1000\times1-0}{1000}=1\ (\text{別例：}D=1000,\ A=0)$$ | $$-D^{ND}=-1\lt0$$ | 資産ゼロでは弾力性が負に戻り、普通の債券の性質と整合する |
| A.3 Step 1（式(26)） | $$250\,e^{0.05}\times e^{0.2236Z}\ (Z=0,\ Z=-1)$$ | $$F_T=262.82,\ 210.16$$ | ショックが 1 標準偏差下振れすると残高が 262.82 から 210.16 に下がる |
| A.3 Step 2（式(27)） | $$e^{-0.075}\int_{-\infty}^{-d_2}(150-F_T(z))\varphi(z)dz$$ | $$P_{\mathrm{Pen}}=0.05700$$ | 数値積分で求めた保証プット価値は 0.0570 で、式(3)の値と一致する |
| A.3 Step 3（式(28)） | $$150\,e^{-0.075}\times0.006069-e^{-0.075}\times0.84896$$ | $$0.8446-0.7876=0.0570$$ | 2項の差が 0.0570 で、Step 2の値と一致する |
| A.3 Step 4（式(29)） | $$\tfrac{\ln(250/150)+(0.015-0.005)\times5}{0.2236}=\tfrac{0.5108+0.0500}{0.2236}$$ | $$d_2=2.5081$$ | バリア割れの境界 Z=−2.508 が得られ、式(10b)の d2 と一致する |
| A.3 Step 5（式(30)） | $$N(-2.508);\ \ \int_{-\infty}^{-2.508}\varphi(z)dz$$ | $$0.006069=0.006069$$ | 発動確率は 0.61% で、数値積分と式が一致する |
| A.3 Step 6（式(31)） | $$250\,e^{0.075}\,N(-2.7317)=269.47\times0.003150$$ | $$0.84896=0.84896$$ | 発動時の残高の期待値が数値積分と一致し、T5の結果が確認できる |
| A.3 Step 7（式(32)） | $$\tfrac{0.5108+(0.015+0.005)\times5}{0.2236}$$ | $$d_1=2.7317=d_2+0.2236$$ | d1 が d2 より σ√T だけ大きく、式(10a)(10b)と一致する |
| A.3 Step 8（式(33)） | $$150\,e^{-0.075}N(-2.508)-250\,N(-2.732)$$ | $$P_{\mathrm{Pen}}=0.0570$$ | 式(3)の値 0.0570 が Step 2・3 の値と一致し、導出が閉じる |
| A.3 確認 | $$\sigma_p=0.001,\ F=250,\ B=150$$ | $$P_{\mathrm{Pen}}=0.000000$$ | ボラティリティが 0 に近いと、バリアを確実に上回る場合のプットは 0 に近づく |
| A.4 Step 1（式(34)） | $$0.0458\times250-0.20\times50$$ | $$\mathbb{E}[\Delta F]=+1.45$$ | 期待純増額が +1.45 で、表Aの式(1)（ε=0）と一致する |
| A.4 Step 2（式(35)） | $$0.20\le11.45/50$$ | $$0.20\le0.229$$ | λ=0.20 が、ダムを含む収益に対する上限 0.229 の内側にある |
| A.4 Step 3（式(36)） | $$0.05\times250-(0.05-0.015)\times3\times0.20\times50=12.5-1.05$$ | $$11.45=11.45$$ | ダムの機会費用 1.05 を引いた収益が 11.45 で、Step 1・表Aの値と一致する |
| A.4 Step 4（式(37)） | $$\tfrac{0.05\times250}{50[1+3(0.05-0.015)]}=\tfrac{12.5}{55.25}$$ | $$\bar\lambda_E=0.2262$$ | ダムを含めた上限は 0.2262 で、ダムなしの 0.25 より低い |
| A.4 確認 | $$m=0:\ \tfrac{12.5}{50}$$ | $$0.25$$ | ダムなしでは Step 2 の上限 0.25 に一致する |
| A.5 Step 1（式(38)） | $$-N(-2.7317)+\tfrac{250\varphi(d_1)-150e^{-0.075}\varphi(d_2)}{250\times0.2236}$$ | $$-0.003150+0.000000$$ | 第2項が 0 になり、デルタは第1項だけで決まる |
| A.5 Step 2（式(39)） | $$250\,\varphi(2.7317);\ \ 150\,e^{-0.075}\varphi(2.5081)$$ | $$2.39036=2.39036$$ | 両辺が 2.39036 で一致し、密度の恒等式が成り立つ |
| A.5 Step 3（式(40)） | $$-(1-N(2.7317));\ \ \tfrac{P(250.01)-P(249.99)}{0.02}$$ | $$-0.003150=-0.003150$$ | 解析的なデルタと差分で求めた微分が一致する |
| A.5 確認 | $$\sigma_p=0.001:\ F=250,B=150;\ \ F=175,B=450$$ | $$\text{デルタ}=0.0000,\ 1.0000$$ | バリアの外側ではデルタ 0、内側では 1 になり、プットの直観に合う |
| A.6 Step 1（式(41)） | $$1.015\times1000+16.32+0$$ | $$D_1=1,031.32$$ | 負債が利払いと赤字で 1,031.32 に増える（$$A_1=0$$ と仮設） |
| A.6 Step 2（式(42)） | $$1.043625\times400+0$$ | $$S_1=417.45$$ | 資産が 4.3625% 運用されて 417.45 になる |
| A.6 Step 3（式(43)） | $$1.015\times600+16.32-0.028625\times400$$ | $$ND_1=613.87=1,031.32-417.45$$ | 1期の遷移が D_1−S_1 と一致し、純債務が 613.87 になる |
| A.6 Step 4（式(44)） | $$16.24+16.32-11.45+1.015\times584$$ | $$ND_1=613.87$$ | 後方代入の合計が Step 3 の 613.87 と一致する（$$ND_{{-1}}=584$$ は仮設） |
| A.6 Step 5（式(45)） | $$S_0=A_0R^A_{0,0}=400\times1$$ | $$S_0=400$$ | t=0 の残高が取得額に等しく、資産残高の定義と整合する |
| A.6 Step 6（式(46)） | $$1\times0.028625\times400;\ \ 400\times(1.043625-1.015)$$ | $$11.45=11.45$$ | スプレッド収益の累積が取得時点別の差と一致する |
| A.6 Step 7（式(47)） | $$600\times1.02$$ | $$Y_1=612$$ | GDP が累積成長率で 612 になり、式(7)の分母に使える |
| A.6 確認 | 式(7)の値と、Step 3 の $$ND_1/Y_1$$ の比較 | $$ 1.00306=1.00306\ \text{（一致）}$$ | 式(7)の GDP比と、1期の遷移式の GDP比が一致し、導出が閉じる |
| A.7 Step 1（式(48)） | $$1.015\times600+0.023611\times612-0.028625\times400$$ | $$612.00=1.02\times600$$ | 定常の赤字枠 2.361% のとき、翌期の純債務が成長率 2% どおりに増える |
| A.7 Step 2（式(49)） | $$0.995098\times1.0-0.018709+0.023611$$ | $$1.0000=1.0000$$ | 比率の定常条件が 1.0000 で閉じる |
| A.7 Step 3（式(50)） | $$\tfrac{0.005}{1.02}\times1.0+\tfrac{0.028625}{1.02}\times0.6667$$ | $$(G-T)/Y=0.02361$$ | 式(8)の値 2.361% と一致する。v7 の D/Y の形では 2.688% となり差が出る |
| A.7 確認 | $$A=0:\ \tfrac{x-r^D}{1+x}\tfrac{ND}{Y}=\tfrac{0.005}{1.02}\times1.0$$ | $$0.490\%$$ | 資産なしではドーマー項だけが残り、$$r^D\lt x$$ の下で正の赤字枠になる |
| A.8 Step 1（式(51)）（道具の単独例、基準値とは別） | $$M=(1.04,0.96),\ R^e=(-0.03,0.0325),\ \text{確率}\ 0.5:\ -\mathrm{Cov}/E[M]$$ | $$E[R^e]=0.00125=0.00125$$ | $$E[MR^e]=0$$ の下で、期待超過リターンが共分散の形と一致する |
| A.8 Step 2（式(52)）（同上） | $$\beta=0.00125/0.0016,\ \ \alpha=0.0016/1.0$$ | $$\beta\alpha=0.78125\times0.0016=0.00125$$ | ベータと分散比率の積が期待超過リターンと一致する |
| A.8 Step 3（式(53)） | $$0.6\times1.0+0.4\times2.25;\ \ \times\alpha_t=1.0\%$$ | $$\beta^D=1.50,\ \ 1.50\%$$ | 時価加重のベータ 1.5 に α=1.0% をかけて、理論超過リターン 1.5% が得られる（β と α は仮設） |
| A.8 確認 | $$A_t=0:\ \beta^D=1\times1.0+0$$ | $$\beta^D=\beta^S=1.0$$ | 資産ゼロでは負債のベータが財政余剰のベータに一致する |
| A.9 Step 1（式(54)） | $$\mathrm{Prob}(V\le874)\ \text{（仮設の分布）}$$ | $$=5.0\%=\alpha$$ | 仮設の分布で、874 が下側 5% 点になる |
| A.9 Step 2（式(55)） | $$\mathrm{Prob}(V\le850);\ \ \mathrm{Prob}(V\le874)$$ | $$3.2\%\le5.0\%$$ | 850 以下の確率が 874 以下の確率を下回る（累積分布関数の単調性） |
| A.9 確認 | 式(6a)と式(12)右辺の比較 | $$3.2\%\le\alpha=5\%$$ | 式(6a)と式(12)が同じ値で判定される |
| A.10 Step 1（式(56)）（仮設） | $$PV(c-y)_1=\theta_1;\ \ PV(c-y)_2=\theta_2$$ | $$600;\ \ 1400$$ | 家計ごとの必要原資が金融資産に等しいと置く（仮設） |
| A.10 Step 2（式(57)） | $$-0.5\times600\times(-0.01);\ \ -8.0\times1400\times(-0.01)$$ | $$d\theta_1=+3.0;\ \ d\theta_2=+112.0$$ | 金利が下がると、デュレーションの長い高齢層の資産が大きく増える |
| A.10 Step 3（式(58)） | $$-10.5\times600\times(-0.01);\ \ -3.0\times1400\times(-0.01)$$ | $$d\,PV_1=+63.0;\ \ d\,PV_2=+42.0$$ | 若年層は将来の超過消費の原資が大きく増える |
| A.10 Step 4（式(59)） | $$3.0-63.0;\ \ 112.0-42.0$$ | $$\Delta W_1=-60,\ \Delta W_2=+70$$ | 表Aの式(13)と一致し、逆進的な分配が得られる |
| A.10 確認 | $$D^{c-y}=D^{\theta}\ (\text{別例：}\ 5.0=5.0)$$ | $$\Delta W=0$$ | デュレーションが揃った家計は金利変化で厚生が動かない |
| A.11 Step 1（式(60)） | $$\bar\lambda_E=0.2262,\ \bar\lambda_P=0.2662,\ \bar\lambda_\Delta=0.2109$$ | $$\Lambda=[0,\ 0.2109]\ (\bar\lambda_S\text{ は対象外})$$ | 実行可能な区間は 0 から 0.2109 までで、0.20 が含まれる |
| A.11 Step 2（式(61)） | $$\min\{0.2262,\ 0.2662,\ 0.2109\}$$ | $$\lambda^{\ast}=0.2109$$ | 最小の上限はデルタ制約で、表Aの式(14)と一致する |
| A.11 Step 3（式(62)） | $$z=N^{-1}(0.75)=0.6745;\ \ 184\,e^{0.2710-0.6745\times0.6261}$$ | $$\bar B_\Delta=158.16$$ | バリアの上限が 158.16 で、そのときデルタがちょうど 0.25 になる |
| A.11 Step 4（式(63)） | $$158.16/750$$ | $$\bar\lambda_\Delta=0.2109$$ | バリアを λ に換算すると 0.2109 で、Step 2 と一致する |
| A.11 Step 5（式(64)） | $$\sqrt5\,(0.28\sqrt5-0.6745);\ \ \sqrt5\,(0.10\sqrt5-0.6745)$$ | $$-0.1082;\ \ -1.0083$$ | どちらも負で、ボラティリティが上がるとバリアの上限が下がる |
| A.11 確認 | $$\bar\Delta=0.5:\ z=0,\ \ 184\,e^{0.2710}$$ | $$\bar B_\Delta=241.27$$ | デルタ上限を 0.5 に緩めると、許されるバリアが残高 184 より高い 241.2 まで広がる |

> 設例の読み方：表A・表Bとも、恒等式や導出の前後は両辺を計算して一致を確認した（保証プットは数値積分とも一致）。仮設の入力は、$$D^{T-G}=-6.0$$、危機時の $$V_{\mathrm{Sov}}$$ の構成と確率 3.2%、$$\beta^S,\beta^A,\alpha_t$$、$$ND_{-1}$$、$$PV(c-y)_i=\theta_i$$ で、式(6a)(12)の分布と $$\bar\lambda_S$$ は基準パラメータから決まらないため対象外とした。

**表C：局面別の設例（v7 の設例1〜5 を、式から再計算）**

| 局面 | 計算した値（式番号） | 備考 |
|---|---|---|
| **設例1 平常時**（λ=0.20、ダム30、F=250、σ_p=10%） | 期待純増額 +1.45 兆円/年（式(1)）。$$d_1=2.73$$、$$P_{\mathrm{Pen}}=0.057$$、デルタ 0.0032（式(3)(5)(10)） | 制約(4)(5a)(5b)をすべて満たし、残高は毎年 1.45 兆円ずつ積み上がる |
| **設例2 危機とダム**（リスク資産 −30%：220→154、F=154+30=184、σ_p=28%、金利 +1%、λ=0.20） | $$d_1=0.759$$、デルタ 0.2239（≤0.25、式(5b)）、$$P_{\mathrm{Pen}}=21.02$$。純債務 +50（式(2)）、$$V_{\mathrm{Sov},T}=874$$（仮設の合計プット 110、式(11)） | ダム 30 で3年分の給付を賄えば、リスク資産 154 を売らずに済み、デルタは 0.2239 にとどまる。ただしプット価値は 21.02 に増える（v7 の 1.8 は再現できない） |
| **設例3 高カバー率・ヘッジなし**（λ=0.60、B=750×0.6=450、F=250→175、σ_p=28%） | $$d_1=-1.076$$、デルタ 0.8590（0.25 超）、$$P_{\mathrm{Pen}}=248.63$$。平時でも $$P_{\mathrm{Pen}}=167.75$$、デルタ 0.9854。$$V_{\mathrm{Sov},T}=637.4$$（850 未満、他の保証 88.98 は設例2から） | バリア 450 が残高 175 を上回って保証が深く発動し、(5a)(5b)と SAaR(12) をすべて破る（v7 は B=220 と置いていたが、B=750λ では 450） |
| **設例4 賦課方式から移行**（λ=0→0.20、F=250 を国債で調達） | 総債務 1,000→1,250（GDP比 166.7%→208.3%）。純債務は資産が同額増えるので 600 のまま（100%）。ファンドのキャリー 11.45−1.5%×250=7.70 兆円/年（期待値）。現役負担 50→40。預金中心層の厚生 −60（式(13)） | 総債務は増えるが純債務は変わらず、v7 の「純債務 141.7%」は連結の純債務では再現できない（総債務で見た値に近い）。7.70 のキャリーは、リスクを取った対価（A1）である |
| **設例5 λ=1**（給付50の全額を運用益で賄う） | ダム 150（利回り1.5%）で 2.25、残り 47.75 をリスク資産の純 4.5%（仮設、v7）で賄うと $$F\ge1,211$$（GDP比 202%）。純 5.0%（基準）でも 1,105。F=250 のままなら B=750 で $$d_1=-4.47$$、デルタ 1.0000。F=1,211 に増やすとデルタ 0.0048、$$P_{\mathrm{Pen}}=0.437$$ | λ=1 は、ファンドを増やさなければデルタ 1.0 で(5b)を破り、増やせば(5b)は満たすが GDP比 200% 級の規模が要る。除外の主因は規模とCIPコスト（仮設）で、v7 の「平時デルタ 0.45」は再現できない |

**表D：v7 の数値と本稿の計算値の差**

| 項目 | v7 の値 | 本稿の計算値 | 理由 |
|---|---|---|---|
| 保証プット価値（平時、式(3)） | 0.4 兆円 | 0.057 兆円 | 式(3)に基準値を代入。v7 の記号表の $$d_1\approx1.75$$ も式(10)の 2.73 と合わない |
| プットのデルタ（平時、式(5b)） | ≈0.04 | 0.0032 | 同上 |
| 危機時のプット価値（式(3)） | 18.5（F=175）/ 1.8（4.1節） | 23.15（F=175）/ 21.02（F=184） | 同じ危機条件で v7 の 2つの値が食い違っていた。式(3)の値に統一 |
| 危機時のデルタ（式(5b)、B=150） | ≈0.24 | 0.2239 | 式(10)(5b)で再計算 |
| 期待純増額（式(1)） | +2.5（ダムなし）/ +2.15 | +1.45 | ダム 30 を含む純利回り 4.58% で統一 |
| 資産の平均利回り $$r^A$$ | 4.6% | 4.3625% | (11.45+6.0)/400 |
| 維持可能な赤字枠（式(8)） | 2.85%（≈17兆円） | 2.36%（14.2兆円） | 第2項を $$D/Y$$ から $$ND/Y$$ に修正（A.7）。v7 の形のままだと 2.69% |
| ウェッジ剥落後の赤字枠（式(9)→(8)） | 0.56% | 0.73% | 上と同じ修正と r^A の更新 |
| スプレッド項（式(7)） | −2.07% | −1.87% | 累積リターンの差を成長率 1.02 で割る式どおりに計算 |
| 統合ソブリン資産（平時、式(11)） | 1,100.0 | 1,100.34 | P_Pen を 0.057 に更新 |
| λの上限（デルタ、式(5b)） | 0.20 | 0.2109 | B=750λ、ストレス F=184, σ_p=28% で解いた閉形式（A.11） |
| λ=0.60 のバリア | 220 | 450 | B_Pen(λ)=750λ（v7 4.1節）に統一 |
| 設例3 のデルタ | 0.68 | 0.8590 | バリア 450 で再計算 |
| 設例4 の純債務比率 | 100%→141.7% | 100% のまま（総債務 166.7%→208.3%） | ファンドは同額の資産なので純債務は変わらない |
| 設例5 の平時デルタ（λ=1） | ≈0.45 | 1.00（F=250）/ 0.0048（F=1,211） | B=750 で再計算。ファンドを増やすとデルタは小さい |
| 連結の基礎的財政赤字 | 6.0（税収70−歳出76） | 16.0 | 一般歳出76＋年金給付50−税収70−保険料40。ファンド充当 10 を加えた連結の値 |

> 表Dの差は、v7 の数値を書き換えずに残した記録です。式の形を変えたのは式(8)の第2項（$$D/Y\to ND/Y$$）だけで、他は同じ式に基準値を代入し直した結果です。

### A.13 サージェント12の教訓による総合レビュー {#sargent-review}

（本記事による評価。原論文の主張ではない）

| 教訓 | 判定 | 本記事のモデルでの現れ方（根拠） | 確認すべき点 |
|---|---|---|---|
| L1 実行可能性 | 整合 | 式(4)(5)(6)が資源・リスクの制約として最適化に入る（A4、式(14)） | $$\bar\lambda_S$$ は分布が要り、設例は仮設 |
| L2 トレードオフ | 整合 | ダムの機会費用が収益の上限に入る（式(4)、A.4 Step 3） | 機会費用は $$r_{\mathrm{dam}}$$ の置き方に依存 |
| L3 私的情報 | 該当なし | 家計の能力・努力を扱う場面がない（1.0 主体） | — |
| L4 誘因への反応 | 緊張 | 家計の行動反応を入れない（式(13)は一階近似、A.10） | 私的貯蓄・労働供給の反応 |
| L5 平等と効率 | 緊張 | 式(13)は分配だけを示す。税の歪みは $$U$$ に明示がない（本記事による補足） | 超過負担の評価 |
| L6 均衡 | 整合 | 式(9)のSDF無裁定でリターンを価格づける（A.8 Step 1〜3） | ファンド規模の価格影響は $$c(\mathbf{w})$$ に集約 |
| L7 約束の信憑性 | 緊張 | 最低保証が事後に守られる誘因を置かない（A3、式(3)） | コミットメントの暗黙の仮定 |
| L8 政府・有権者の誘因 | 緊張 | 政府は保証を履行すると置く（A3、式(3)(11)） | 履行が内生なら $$P_{\mathrm{Pen}}$$ が変わる |
| L9 世代間の費用移転 | 整合 | 世代・資産層別の得失を示す（式(13)、表C 設例4） | 将来世代の負担は動学で扱わない |
| L10 政府支出の最終負担 | 整合 | 財源（債務）と負担を予算制約に明示（式(7)(8)、A.6 Step 3） | — |
| L11 ただ乗り | 該当なし | 共有財源の負担の押しつけ合いを扱う場面がない（1.0 主体） | — |
| L12 価格の情報集約 | 整合 | ウェッジ $$\omega_t$$ で理論値との乖離を測る（式(9)、A2） | $$\omega\lt 0$$ が続く根拠は式(9)の外 |

**総合評価**：整合 6件／緊張 4件／該当なし 2件（合計12件）です。結論に最も効くのは、L7・L8（保証の履行が政府の誘因で決まらず外生であること）で、式(3)(11)のプット価値と、上限の最小値（式(14)）の水準を左右します。次に L1 が、$$\bar\lambda_S$$ を仮設で置いている点で効きます。緊張の L4 は、分配効果（式(13)）の読み方を狭めます。

{% endraw %}
