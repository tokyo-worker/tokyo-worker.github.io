---
layout: post
title: "Diamond (1965) \"National Debt in a Neoclassical Growth Model\"、American Economic Review: 数理モデル"
date: 2026-11-02 00:00:00 +0900
categories: [マクロ経済学, 財政・公債]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Peter A. Diamond"
  year: 1965
  title: "National Debt in a Neoclassical Growth Model"
  source: "American Economic Review"
  tag: "r＜g・OLG・公債バブル"
---

{% raw %}
# Diamond (1965) "National Debt in a Neoclassical Growth Model"、American Economic Review: 数理モデル
### 世代重複(OLG)モデルにおける内債・外債の長期効果：数理モデル早見表

---

## 論文の紹介

Peter A. Diamond (1965) "National Debt in a Neoclassical Growth Model," *American Economic Review*, 55(5), 1126–1150 は、Samuelson (1958) の消費貸借モデルに、耐久資本を用いる生産を組み込んだ2期間生存の世代重複(OLG)モデルを作り、次の2点を示した論文です。

- 競争均衡は、通常の非効率の原因がなくても、動学的に非効率(利子率が人口成長率を下回る)になりうる。
- 政府債務を外債・内債に分けて長期均衡の効用水準を比較すると、「正常」ケースでは外債は効用を下げ、内債はそれ以上に効用を下げる。

**論文リンク**：
- 無料で全文を読める版：<https://assets.aeaweb.org/asset-server/journals/aer/top20/55.5.1126-1150.pdf> （出版元のアメリカ経済学会（AEA）が、AER の「Top 20 Articles」として無料で公開している全文PDF）
- 公式版：出版元（AEA）のPDFが上記。DOIのURLは今回の検索では確認できなかった。American Economic Review, 55(5), 1126–1150（1965）

**本記事は、この論文そのものの解説ではなく、論文の背景にある数理モデルについての記事です。** 原論文のモデルは簡略化せず、式・前提・導出をそのまま収録しています(式番号のみ、本文から付録まで通して (1)〜(71) に付け替えています。原論文の式番号とは一致しません)。

---

## 目次

- [1. 数理モデル](#sec1)
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. モデルの対象外](#sec4)
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間・情報構造**

離散時間・無限期間の経済です。各個人は2期間生き、若年期に働き、老年期は退職します。同一世代の個人は同一で、完全予見(不確実性なし)です。$t$ 期の初めに生まれる人数(労働力)は次の式で成長します。

$$
\underbrace{L_t}_{\text{t期生まれの人数}}=\underbrace{L_0}_{\text{初期人口}}\,\bigl(1+\underbrace{n}_{\text{人口成長率}}\bigr)^{t}\tag{1}
$$

> 老年期の人数は1期前の世代の人数 $L_{t-1}$ です。したがって $L_{t-1}/L_t=1/(1+n)$ となり、以降の式の $1+n$ はここから出てきます。

**A1 生産技術**

時間を通じて不変の、規模に関して収穫一定の集計的生産関数 $F(K,L)=Lf(k)$($k=K/L$)を仮定します。$F$ は2回微分可能で、限界生産物は正、限界代替率は逓減です。資本減耗はなく、資本と産出は同一の財なので、資本を消費することもできます。離散時間なので、生産に使う資本は前期の貯蓄と前期に使った資本の合計です。外すと：資本減耗を入れる場合は、純産出を定める式(4)の形が変わります(本モデルでは扱いません)。

**A2 選好・遺産なし**

各個人は順序的効用関数 $U(e^1,e^2)$ を持ちます。非飽和、限界代替率逓減で、若年期消費・老年期消費はともに正常財です。遺産(bequest)はありません。外すと：国債残高の変化と遺産の変化が結びつくなら、後述の効果が変わりうると原論文は注意しています。

**A3 競争市場**

賃金は労働の限界生産物に等しく、利子率は資本の限界生産物に等しくなります。個人は若年期の賃金を現在消費と貯蓄(1期貸借)に配分します。若年世代が資本の供給側、企業家が需要側です。

**A4 唯一の安定な長期均衡・資本市場の傾き**

安定な長期均衡は(債務がある場合もない場合も)ただ1つと仮定します。資本の需要曲線は右下がりで、供給曲線は右上がりにも右下がりにもなりえます。本文は需要曲線のほうが急な「正常」ケースを扱い、供給曲線のほうが急な右下がりのケースは付録A(1.13節)で扱います。ワルラス安定性を課せば後者は除けますがマーシャル安定性では除けないため、原論文は両方を扱います。

**A5 政府債務**

債務はすべて1期満期で、毎期、資本市場の均衡と同時に借り換えられ、その期の利子率を支払います。債務・労働比率を一定にする(債務が $n$ で成長する)よう、利払いの一部を新規債務で、残りを若年世代への一括税で賄います(効率的でない場合は税が負になります)。外債は海外保有、内債は国内保有です。外すと：老年世代に課税すると、若年世代の貯蓄が増えて、本文で述べる効用低下が弱まります(完全には打ち消されません)。

**A6 分析の範囲**

比較するのは長期均衡(黄金時代経路)のみで、移行過程と社会厚生関数は扱いません。同じ政府支出を税で賄うか債務で賄うかを比べる差分的帰着(differential incidence)の枠組みです。

**正則条件**

$$
F_K\gt0,\quad F_L\gt0,\quad f''(k)\lt0,\quad 0\lt\frac{\partial s}{\partial w}\lt1
$$

| 記号・項目 | 意味 |
|---|---|
| $t$ | 時点(期) |
| $n$ | 人口(労働力)の成長率 |
| $L_t$ | $t$ 期の初めに生まれる人数(労働力) |
| $K_t,\ Y_t$ | $t$ 期の資本ストック・産出 |
| $F(K,L)=Lf(k)$ | 生産関数、$k=K/L$ は資本労働比率、$y=f(k)$ は労働者一人当たり産出 |
| $F_K,\ F_L$ | 資本・労働の限界生産物 |
| $e^1,\ e^2$ | 若年期・老年期の消費 |
| $U(e^1,e^2)$ | 生涯効用(順序的) |
| $s,\ w,\ r$ | 貯蓄、賃金、利子率 |

### 1.1 計画経済の資源制約

**資源の分割**

中央計画当局は、$t$ 期の生産後に $K_t+Y_t$ を、次期資本 $K_{t+1}$ と総消費 $C_t$ に分けます。消費は若年世代 $E^1_t=e^1_tL_t$ と老年世代 $E^2_t=e^2_tL_{t-1}$ に分けます。

$$
\underbrace{Y_t+K_t}_{\text{産出+資本}}=\underbrace{K_{t+1}}_{\text{次期資本}}+\underbrace{C_t}_{\text{総消費}}=K_{t+1}+\underbrace{e^1_tL_t}_{\text{若年世代の消費}}+\underbrace{e^2_tL_{t-1}}_{\text{老年世代の消費}}\tag{2}
$$

**純産出の形**

$$
\underbrace{Y_t-(K_{t+1}-K_t)}_{\text{純投資控除後の産出}}=C_t=e^1_tL_t+e^2_tL_{t-1}\tag{3}
$$

**資本労働比率が一定の場合**

資本労働比率 $k_t=K_t/L_t$ を一定に保つと $K_{t+1}=(1+n)K_t$ なので、次が成り立ちます。

$$
Y_t-\underbrace{nK_t}_{\text{資本の維持費}}=C_t=e^1_tL_t+e^2_tL_{t-1}\tag{4}
$$

$$
\underbrace{y_t-nk_t}_{\text{一人当たり消費可能量}}=\frac{C_t}{L_t}=e^1_t+\underbrace{\frac{e^2_t}{1+n}}_{\text{老年消費(一人当たり)}}\tag{5}
$$

> 式(5)は、資本労働比率が一定である期間の各期の消費可能性を表します。$k$ を一定に保ち続ける経路が黄金時代経路です。資本労働比率 $k$ が維持できるのは、産出資本比率が $n$ 以上($f(k)/k\ge n$、貯蓄率が1以下)の場合です。

| 記号・項目 | 意味 |
|---|---|
| $C_t$ | $t$ 期の総消費 |
| $E^1_t,\ E^2_t$ | $t$ 期の若年世代・老年世代の総消費 |
| $e^2_t$ | $t$ 期の老年期消費($t-1$ 期生まれの人の消費。$t$ 期生まれの人は $e^1_t$ と $e^2_{t+1}$ を消費する) |
| $y_t,\ k_t$ | 労働者一人当たりの産出・資本 |

### 1.2 黄金時代経路と黄金律

**最適な黄金時代経路の選択問題**

全員が同じ生涯消費パターンをとるという制約のもとで、各個人の効用が最も高くなる黄金時代経路を選びます。

$$
\max_{e^1,\,e^2}\ U(e^1,e^2)\quad\text{s.t.}\quad \underbrace{e^1+\frac{e^2}{1+n}}_{\text{世代調整後の生涯消費}}=\underbrace{y-nk}_{\text{消費可能量}}\tag{6}
$$

**黄金律(資本労働比率の選択)**

$$
\underbrace{F_K}_{\text{資本の限界生産物}}=f'(k^{\ast})=\underbrace{n}_{\text{人口成長率}}\tag{7}
$$

**消費配分(生物学的最適)**

$$
\underbrace{\frac{\partial U}{\partial e^1}}_{\text{若年期の限界効用}}=(1+n)\underbrace{\frac{\partial U}{\partial e^2}}_{\text{老年期の限界効用}}\tag{8}
$$

> 問題(6)は、消費可能量の高さ $y-nk$ を選ぶ問題と、その消費を生涯に配分する問題に分解できます。2つは互いに独立です。$k$ を黄金律水準より高くすると、資本を捨てて黄金律水準に下げ、以後すべての期の消費を高めることができるので、非効率です。式(8)は、利子率を成長率に等しくして個人が消費配分を決める場合の配分で、Samuelson (1958) の「生物学的最適」と同じです。最適な利子率が人口成長率で決まり、資本の限界生産物と一致するとは限らないという逆説は、定常状態を比較しているために生じます。

| 記号・項目 | 意味 |
|---|---|
| $k^{\ast}$ | 黄金律の資本労働比率 |
| 黄金時代経路 | 資本労働比率(したがって資本産出比率・資本の限界生産物)が一定の拡大経路 |

### 1.3 競争経済の枠組みと要素価格フロンティア

**個人の一生(競争経済)**

$t$ 期生まれの個人は、若年期に賃金 $w_t$ を得て、貯蓄 $s_t$ を貸し出し、残りを消費します。老年期には元利を消費します。

$$
\underbrace{e^1_t}_{\text{若年期消費}}=\underbrace{w_t}_{\text{賃金}}-\underbrace{s_t}_{\text{貯蓄}}\tag{9}
$$

$$
\underbrace{e^2_{t+1}}_{\text{老年期消費}}=\bigl(1+\underbrace{r_{t+1}}_{\text{利子率}}\bigr)\,s_t\tag{10}
$$

**要素価格(限界生産力)**

$$
w_t=\underbrace{F_L(K_t,L_t)}_{\text{労働の限界生産物}}\tag{11}
$$

$$
r_{t+1}=\underbrace{F_K(K_{t+1},L_{t+1})}_{\text{資本の限界生産物}}\tag{12}
$$

**要素価格フロンティア**

$$
F(K,L)=Lf(k),\quad k=\frac{K}{L},\qquad \underbrace{r=f'(k)}_{\text{利子率}},\quad \underbrace{w=f(k)-kf'(k)}_{\text{賃金}},\quad w=\phi(r)\tag{13}
$$

$$
\begin{aligned}
\frac{dw}{dr}&=\phi'(r)=\underbrace{-k}_{\text{資本労働比率}}\\
\frac{d^2w}{dr^2}&=\phi''(r)=\underbrace{\frac{-1}{f''(k)}}_{\text{フロンティアの曲がり具合}}
\end{aligned}\tag{14}
$$

> 資本の需要者は、$t+1$ 期に資本を使う企業家で、均衡利子率は資本の限界生産物に等しくなります。

| 記号・項目 | 意味 |
|---|---|
| $s_t$ | $t$ 期生まれの個人の貯蓄(貸出) |
| $w_t$ | $t$ 期の賃金 |
| $r_{t+1}$ | $t$ 期から $t+1$ 期への1期貸借の利子率 |
| $\phi(r)$ | 要素価格フロンティア(利子率 $r$ のもとで可能な賃金) |

### 1.4 個人の効用最大化

**最適条件**

賃金 $w$ と利子率 $r$ を所与として、生涯予算制約 $e^1+e^2/(1+r)=w$ のもとで効用を最大化します。

$$
\underbrace{\frac{\partial U}{\partial e^1}}_{\text{若年期の限界効用}}=(1+\underbrace{r}_{\text{利子率}})\underbrace{\frac{\partial U}{\partial e^2}}_{\text{老年期の限界効用}}\tag{15}
$$

**貯蓄関数**

$$
s_t=\underbrace{s(w_t,\,r_{t+1})}_{\text{貯蓄関数}}\tag{16}
$$

> $s$ は微分可能で、若年期・老年期の消費が正常財であることから $0\lt\partial s/\partial w\lt1$ です。$\partial s/\partial r$ の符号は正でも負でもありえます。

**間接効用の微分**

賃金と利子率の関数として表した効用(間接効用)を $V(w,r)$ と書きます。

$$
\begin{aligned}
\frac{\partial V}{\partial w}&=\underbrace{\frac{\partial U}{\partial e^1}}_{\text{若年期の限界効用}}\\
\frac{\partial V}{\partial r}&=\underbrace{\frac{s}{1+r}}_{\text{貯蓄の割引価値}}\,\frac{\partial U}{\partial e^1}
\end{aligned}\tag{17}
$$

> 原論文では、導出形の効用関数にも $U$ を使っています。本記事では、$U(e^1,e^2)$ と区別するために $V(w,r)$ と書き分けています。

| 記号・項目 | 意味 |
|---|---|
| $V(w,r)$ | 間接効用(賃金・利子率の関数としての効用) |
| $\partial s/\partial w,\ \partial s/\partial r$ | 貯蓄の賃金・利子率への反応(付録では $s_w,\ s_r$ と略記) |
| $\partial U/\partial e^1$ | 若年期消費の限界効用(付録では $U_1$ と略記) |

### 1.5 資本市場と利子率の決まり方

**資本の供給**

$$
S_t=s_tL_t=\underbrace{L_t\,s(w_t,\,r_{t+1})}_{\text{貯蓄の総和}}\tag{18}
$$

**資本の需要**

$$
r_{t+1}=\underbrace{f'\!\left(\frac{K_{t+1}}{L_{t+1}}\right)}_{\text{資本の限界生産物}}\tag{19}
$$

**資本市場の均衡($S_t=K_{t+1}$)**

$$
r_{t+1}=f'\!\left(\frac{S_t}{L_{t+1}}\right)=f'\!\left(\underbrace{\frac{s(w_t,\,r_{t+1})}{1+n}}_{\text{次期の一人当たり資本}}\right)\tag{20}
$$

**前期の賃金と利子率の関係($\psi$ 関数)**

均衡式(20)が定める関係を $r_{t+1}=\psi(w_t)$ と書きます。

$$
\frac{dr_{t+1}}{dw_t}=\psi'=\frac{\underbrace{f''\,\dfrac{\partial s}{\partial w}}_{\text{賃金→貯蓄→資本}}}{\underbrace{1+n-f''\,\dfrac{\partial s}{\partial r}}_{\text{利子率の逆反応}}}\lt0\tag{21}
$$

> 賃金が上がると貯蓄が増え、均衡利子率は下がります。需要曲線は右下がりで、供給曲線の傾きは正負いずれでもありえます。本文は式(21)の分母が正になる「正常」ケース(需要曲線のほうが急)を扱い、逆のケースは1.13節(付録A)で扱います。長期均衡では $k=s/(1+n)$ が成り立ちます。

| 記号・項目 | 意味 |
|---|---|
| $S_t$ | $t$ 期の貯蓄(資本の供給)の総和 |
| $\psi(w)$ | 前期の賃金から当期の利子率への対応 |
| $f',\ f''$ | $f(k)$ の1階・2階微分 |

### 1.6 競争均衡の動学と安定性

**時間経路**

$t$ 期の利子率 $r_t$ から、フロンティア $\phi$ で賃金 $w_t$ が、$\psi$ で次期の利子率 $r_{t+1}$ が決まります。

$$
r_{t+1}=\underbrace{\psi(\phi(r_t))}_{\psi\ と\ \phi\ の合成}\tag{22}
$$

**安定性の必要条件**

$$
0\lt\frac{dr_{t+1}}{dr_t}=\psi'\phi'=\frac{\underbrace{-kf''\dfrac{\partial s}{\partial w}}_{\text{賃金への反応}}}{1+n-f''\dfrac{\partial s}{\partial r}}\le1\tag{23}
$$

> $(w,r)$ 平面に $\phi$ と $\psi$ を描くと、初期点から階段状に唯一の均衡点に収束します。競争均衡の利子率は黄金律の水準(式(7))を上回るとは限りません。$r\lt n$ の均衡では、ある時点以降、資本労働比率が黄金律水準を恒常的に上回るので、動学的に非効率です。以下、$r\gt n$ を効率的(efficient)ケース、$r\lt n$ を非効率(inefficient)ケースと呼びます。

| 記号・項目 | 意味 |
|---|---|
| $\psi'\phi'$ | 利子率の1期から次期への遷移の傾き |
| 効率的 / 非効率 | 均衡で $r\gt n$ / $r\lt n$ |

### 1.7 例：コブ＝ダグラス型

**効用関数と貯蓄関数**

$$
U(e^1,e^2)=\beta\log e^1+(1-\beta)\log e^2\tag{24}
$$

$$
s=\underbrace{(1-\beta)}_{\text{貯蓄性向}}w\tag{25}
$$

**生産関数**

$$
y=Ak^{\alpha}\tag{26}
$$

**$\psi$ と $\phi$**

$$
r_{t+1}=\alpha A\left(\frac{(1-\beta)\,w_t}{1+n}\right)^{\alpha-1}\tag{27}
$$

$$
w_t=(1-\alpha)\,\alpha^{\frac{\alpha}{1-\alpha}}A^{\frac{1}{1-\alpha}}\,r_t^{\frac{\alpha}{\alpha-1}}\tag{28}
$$

**利子率の運動法則と長期均衡**

$$
r_{t+1}=\left(\frac{\alpha(1+n)}{(1-\beta)(1-\alpha)}\right)^{1-\alpha}r_t^{\alpha}\tag{29}
$$

$$
\underbrace{r^{E}}_{\text{長期均衡の利子率}}=\lim_{t\to\infty}r_t=\frac{\alpha(1+n)}{(1-\alpha)(1-\beta)}\tag{30}
$$

**黄金律と一致する場合**

$$
n=\frac{\alpha}{(1-\alpha)(1-\beta)-\alpha}\tag{31}
$$

> $n$ が式(31)を満たすときだけ $r^{E}=n$ で、均衡は黄金律と一致します。$n\gt0$ のとき、$\alpha,\ \beta$ の値によって、均衡利子率は $n$ より大きくも小さくもなります。

| 記号・項目 | 意味 |
|---|---|
| $\beta$ | 若年期消費のウェイト($0\lt\beta\lt1$) |
| $\alpha$ | 資本分配率($0\lt\alpha\lt1$) |
| $A$ | 生産性パラメータ |
| $r^{E}$ | 長期均衡利子率 |

### 1.8 国債の設定

**債務・労働比率一定**

固定した絶対額の債務は、成長する経済では漸近的に効果を失います。そこで、債務残高 $G_t$(期初の残高)を労働者数 $L_t$(課税ベース)との比で一定にします。以下、$g$ は、外債なら $g_1$、内債なら $g_2$ を表します。

$$
\frac{G_{t+1}}{L_{t+1}}=\frac{G_t}{L_t}=g\quad\Longleftrightarrow\quad \underbrace{G_{t+1}=(1+n)\,G_t}_{\text{債務は}\ n\ \text{で成長}}\tag{32}
$$

**一人当たりの税**

$$
\tau_t=\frac{r_tG_t-(G_{t+1}-G_t)}{L_t}=\underbrace{(r_t-n)}_{\text{利子率−成長率}}\,g\tag{33}
$$

**外債の場合の税引後賃金**

$$
\hat w_t=\underbrace{w_t}_{\text{賃金}}-\underbrace{(r_t-n)\,g_1}_{\text{一括税}}\tag{34}
$$

> $r\lt n$ の非効率ケースでは税は負(移転)になります。債務は1期満期で、利払いは賃金の受取と同時に支払われます。債務残高は期初の残高(前期に発行した量)で測ります。

| 記号・項目 | 意味 |
|---|---|
| $G_t$ | $t$ 期初の政府債務残高 |
| $g_1,\ g_2$ | 外債・内債の債務・労働比率 |
| $\tau_t$ | 若年世代一人当たりの一括税 |
| $\hat w_t$ | 税引後賃金 |

### 1.9 外債の効果

**資本市場の均衡(外債あり)**

$$
r_{t+1}=f'\!\left(\frac{s(\underbrace{w_t-(r_t-n)g_1}_{\text{税引後賃金}},\,r_{t+1})}{1+n}\right)\tag{35}
$$

**安定条件**

$$
0\lt\frac{dr_{t+1}}{dr_t}=\frac{-f''(k+g_1)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}}\le1\tag{36}
$$

**$\psi$ 曲線のシフト**

$$
\frac{\partial r_{t+1}}{\partial g_1}=\frac{f''(n-r_t)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}}\tag{37}
$$

**長期均衡の軌跡と均衡利子率の変化**

$$
r=f'\!\left(\frac{s(\phi(r)-(r-n)g_1,\;r)}{1+n}\right)\tag{38}
$$

$$
\frac{dr}{dg_1}=\frac{-f''(r-n)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_1)\dfrac{\partial s}{\partial w}}\tag{39}
$$

**効用の変化**

$$
\frac{dU}{dg_1}=\underbrace{\frac{d\hat w}{dg_1}\frac{\partial V}{\partial w}+\frac{dr}{dg_1}\frac{\partial V}{\partial r}}_{\text{要素価格を通じた変化}}=\frac{\partial U}{\partial e^1}\left[\frac{d\hat w}{dg_1}+\frac{s}{1+r}\frac{dr}{dg_1}\right]\tag{40}
$$

$$
\frac{d\hat w}{dg_1}=-(k+g_1)\frac{dr}{dg_1}-(r-n)\tag{41}
$$

$$
\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left[\underbrace{(r-n)}_{\text{新規債務の税}}+\underbrace{g_1\frac{dr}{dg_1}}_{\text{既存債務の税}}+\underbrace{\Bigl(k-\frac{s}{1+r}\Bigr)\frac{dr}{dg_1}}_{\text{要素価格の変化}}\right]\tag{42}
$$

**第3項の書き換え(長期均衡 $k=s/(1+n)$ を用いる)**

$$
\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left[(r-n)+g_1\frac{dr}{dg_1}+\underbrace{\frac{k}{1+r}(r-n)\frac{dr}{dg_1}}_{\text{純粋に国内の効果}}\right]\tag{43}
$$

> 式(37)の符号は $r-n$ の符号と同じです。外債は $\psi$ 曲線を動かし、均衡利子率を $n$ から遠ざけます($r=n$ なら追加の債務が利払いをちょうど賄うため効果なし)。式(42)の第1・2項は、$r\gt n$ なら税が増えて効用が下がり、$r\lt n$ なら税が減って効用が上がります。第3項は、利子率が要素価格フロンティア上を動くことの効果で、フロンティアの傾き $-k$ と無差別曲線の傾き $-s/(1+r)$ の大小で決まります。$dr/dg_1$ の符号が $r-n$ と同じなので、この項は常に効用を下げます。効率的ケース($r\gt n$)では外債は長期効用を下げ、非効率ケースでは先験的な結論はありません。

| 記号・項目 | 意味 |
|---|---|
| $\hat w$ | 税引後賃金 |
| $dr/dg_1$ | 外債の増加に伴う長期均衡利子率の変化 |
| $dU/dg_1$ | 外債の増加に伴う長期均衡の効用水準の変化 |

### 1.10 内債の効果

**資本市場の均衡(内債あり)**

内債は、政府が資本の需要側に入ることを意味します。$G_{t+1}$ は $t$ 期に発行され $t+1$ 期に償還される内債です。

$$
\underbrace{S_t}_{\text{貯蓄の総和}}=\underbrace{K_{t+1}}_{\text{物的資本}}+\underbrace{G_{t+1}}_{\text{内債}}\tag{44}
$$

$$
\frac{s_t}{1+n}=k_{t+1}+g_2\tag{45}
$$

$$
r_{t+1}=f'\!\left(\frac{s(w_t-(r_t-n)g_2,\;r_{t+1})}{1+n}-\underbrace{g_2}_{\text{債務による資本の押し出し}}\right)\tag{46}
$$

**安定条件**

$$
0\lt\frac{dr_{t+1}}{dr_t}=\frac{-f''(k+g_2)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}}\le1\tag{47}
$$

**$\psi$ 曲線のシフト**

$$
\frac{\partial r_{t+1}}{\partial g_2}=\frac{-f''\left(\dfrac{\partial s}{\partial w}(r-n)+(1+n)\right)}{1+n-f''\dfrac{\partial s}{\partial r}}\tag{48}
$$

**長期均衡の軌跡と均衡利子率の変化**

$$
r=f'\!\left(\frac{s(\phi(r)-(r-n)g_2,\;r)}{1+n}-g_2\right)\tag{49}
$$

$$
\frac{dr}{dg_2}=\frac{-f''\left(1+n+(r-n)\dfrac{\partial s}{\partial w}\right)}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_2)\dfrac{\partial s}{\partial w}}\tag{50}
$$

**効用の変化**

式(40)・(41)は外債・内債のどちらにも成り立ちます(内債では $g_1$ を $g_2$ に置き換えます)。

$$
\frac{dU}{dg_2}=-\frac{\partial U}{\partial e^1}\left[(r-n)+g_2\frac{dr}{dg_2}+\Bigl(k-\frac{s}{1+r}\Bigr)\frac{dr}{dg_2}\right]\tag{51}
$$

$$
\frac{dU}{dg_2}=-\frac{\partial U}{\partial e^1}\,\underbrace{(r-n)}_{\text{符号を決める}}\left[1+\underbrace{\frac{k+g_2}{1+r}\frac{dr}{dg_2}}_{\text{正}}\right]\tag{52}
$$

> 内債は、外債と同じ税の効果に加えて、家計のポートフォリオで物的資本を紙(国債)に置き換えるため、産出を減らします。式(48)は、$\partial s/\partial w\lt1$ と式(47)により正なので、$\psi$ 曲線は全ての $r$ で上方にシフトします。式(52)は $s=(1+n)(k+g_2)$ を用いて整理した式で、効率的ケースでは効用が下がり、非効率ケースでは上がります。内債は消費可能性を変えないので、利子率の変化が効用に与える効果は、図(消費制約線と無差別曲線の接点)で表せます。利子率が成長率から離れると、消費制約線の高さ $y-nk$ が下がり、かつ下がった線上で効用の低い点に動くので、効用は下がります。

| 記号・項目 | 意味 |
|---|---|
| $G_{t+1}$ | $t$ 期に発行し $t+1$ 期に償還する内債 |
| $g_2$ | 内債の債務・労働比率 |
| $dr/dg_2$ | 内債の増加に伴う長期均衡利子率の変化(正) |

### 1.11 内債と外債が併存するモデル

**資本市場の均衡・長期均衡の軌跡・安定条件**

$$
r_{t+1}=f'\!\left(\frac{s(w_t-(r_t-n)(g_1+g_2),\;r_{t+1})}{1+n}-g_2\right)\tag{53}
$$

$$
r=f'\!\left(\frac{s(\phi(r)-(r-n)(g_1+g_2),\;r)}{1+n}-g_2\right)\tag{54}
$$

$$
0\lt\frac{dr_{t+1}}{dr_t}=\frac{-f''(k+g_1+g_2)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}}\le1\tag{55}
$$

**債務の変化に伴う均衡利子率の変化**

$$
\begin{aligned}
\frac{dr}{dg_1}&=\frac{-f''(r-n)\dfrac{\partial s}{\partial w}}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_1+g_2)\dfrac{\partial s}{\partial w}}\\[3mm]
\frac{dr}{dg_2}&=\frac{-f''\left((r-n)\dfrac{\partial s}{\partial w}+(1+n)\right)}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_1+g_2)\dfrac{\partial s}{\partial w}}
\end{aligned}\tag{56}
$$

**債務の変化に伴う効用の変化**

$$
\begin{aligned}
\frac{dU}{dg_1}&=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_1}(g_1+g_2)+\frac{dr}{dg_1}\Bigl(k-\frac{s}{1+r}\Bigr)\right)\\[3mm]
\frac{dU}{dg_2}&=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_2}(g_1+g_2)+\frac{dr}{dg_2}\Bigl(k-\frac{s}{1+r}\Bigr)\right)
\end{aligned}\tag{57}
$$

**債務スワップ(内債を発行して外債を償還する)**

$$
\underbrace{\frac{dr}{dg_2}-\frac{dr}{dg_1}}_{\text{スワップの利子率効果}}=\frac{-f''(1+n)}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_1+g_2)\dfrac{\partial s}{\partial w}}\gt0\tag{58}
$$

**スワップの効用効果(3通りの表現)**

$$
\frac{dU}{dg_2}-\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left[\frac{dr}{dg_2}-\frac{dr}{dg_1}\right]\left[(g_1+g_2)+\Bigl(k-\frac{s}{1+r}\Bigr)\right]\tag{59}
$$

$$
\frac{dU}{dg_2}-\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left(\Bigl[-(r-n)+\Bigl(\frac{dr}{dg_2}-\frac{dr}{dg_1}\Bigr)g_1\Bigr]+(r-n)\Bigl[1+\Bigl(\frac{dr}{dg_2}-\frac{dr}{dg_1}\Bigr)\frac{k+g_2}{1+r}\Bigr]\right)\tag{60}
$$

$$
\frac{dU}{dg_2}-\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left[\frac{dr}{dg_2}-\frac{dr}{dg_1}\right]\left[\underbrace{\frac{(k+g_2)(r-n)}{1+r}}_{\text{要素価格の再配分}}+\underbrace{g_1}_{\text{外債の残高}}\right]\tag{61}
$$

**資本ストックへの効果(原論文脚注17)**

$$
\frac{dk}{dg_2}-\frac{dk}{dg_1}=\frac{1}{f''}\left(\frac{dr}{dg_2}-\frac{dr}{dg_1}\right)=\frac{-(1+n)}{1+n-f''\left(\dfrac{\partial s}{\partial r}-(k+g_1+g_2)\dfrac{\partial s}{\partial w}\right)}\tag{62}
$$

$$
\frac{\partial s}{\partial k}=\frac{\partial s}{\partial r}\frac{\partial r}{\partial k}+\frac{\partial s}{\partial w}\frac{\partial \hat w}{\partial r}\frac{\partial r}{\partial k}=f''\left(\frac{\partial s}{\partial r}-(k+g_1+g_2)\frac{\partial s}{\partial w}\right)\tag{63}
$$

> 式(58)の分母は安定条件(式(55))により正で、スワップは必ず利子率を上げ、資本労働比率を下げます。スワップでは税は変わらないので資本の供給側は動かず、政府の資本需要が増えるためです。式(59)は、効用変化を、税の変化に伴う部分と要素価格の変化に伴う部分に分けたものです。利子率が上がると税が上がるので効用が下がりますが、$k-s/(1+r)=\bigl((r-n)k-(1+n)g_2\bigr)/(1+r)$ と等しいため、要素価格効果の符号は一定ではありません。式(61)の符号は、効率的ケース($r\gt n$)では確実に負です。非効率ケースでは、$g_1$ と $(k+g_2)(r-n)/(1+r)$ の大小で決まります。式(62)の $-(1+n)/(1+n)=-1$ からのずれは、Modigliani (1961) が置いた「債務1単位が資本1単位を置き換え、総資産は一定」という想定からのずれを表し、式(63)は貯蓄(望ましい富)が資本ストックの減少に反応する部分です。

| 記号・項目 | 意味 |
|---|---|
| 債務スワップ | 内債を発行して外債を償還する操作(税は不変、政府の資本需要が増加) |
| $dk/dg_2-dk/dg_1$ | スワップに伴う資本労働比率の変化 |

### 1.12 代替ケース：供給曲線のほうが急な場合(原論文付録A)

**安定条件**

$$
-1\le\frac{dr_{t+1}}{dr_t}\lt0\tag{64}
$$

> 式(64)のもとでは、1.9〜1.11節の $dr/dg$ の分母が負になります(本文では正)。したがって、外債は利子率を $n$ に近づけ、内債は利子率を下げ、債務スワップも利子率を下げます。効率的ケースでは、債務の増加は追加債務の分の正の税を生む一方で、既存債務の分の税を下げるため、効用は上がることも下がることもあります。スワップは税を下げ、利子率を黄金律水準に近づけるため効用を上げます。つまり、本文とは結論が逆になります。

| 記号・項目 | 意味 |
|---|---|
| 式(64) | 代替ケース(供給曲線が需要曲線より急な右下がり)の安定条件 |

### 1.13 外債の供給曲線(原論文付録B)

**設定**

外債の供給曲線を、利子率 $\rho$ が $g_1$ の関数となる形で置きます(外国資本の供給源も $n$ で成長すると仮定)。

$$
\hat w=w-(\rho-n)g_1-(r-n)g_2\tag{65}
$$

$$
\begin{aligned}
\frac{d\hat w}{dg_1}&=-(k+g_2)\frac{dr}{dg_1}-(\rho-n)-g_1\frac{d\rho}{dg_1}\\[2mm]
\frac{d\hat w}{dg_2}&=-(k+g_2)\frac{dr}{dg_2}-(r-n)
\end{aligned}\tag{66}
$$

$$
\begin{aligned}
\frac{dU}{dg_1}&=-\frac{\partial U}{\partial e^1}\left(\rho-n+g_1\frac{d\rho}{dg_1}+\frac{dr}{dg_1}\Bigl(k+g_2-\frac{s}{1+r}\Bigr)\right)\\[2mm]
\frac{dU}{dg_2}&=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_2}\Bigl(k+g_2-\frac{s}{1+r}\Bigr)\right)
\end{aligned}\tag{67}
$$

**資本の供給が国内利子率で水平な場合のスワップ**

$$
\frac{dU}{dg_2}-\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left(\frac{dr}{dg_2}-\frac{dr}{dg_1}\right)\left(k+g_2-\frac{s}{1+r}\right)\tag{68}
$$

**均衡利子率の変化**

長期均衡の軌跡は次の式です(原論文は賃金を $w$ と書いていますが、均衡では $w=\phi(r)$ です)。

$$
r=f'\!\left(\frac{s(\phi(r)-(\rho-n)g_1-(r-n)g_2,\;r)}{1+n}-g_2\right)\tag{69}
$$

$$
\begin{aligned}
\frac{dr}{dg_1}&=\frac{-f''\dfrac{\partial s}{\partial w}\left((\rho-n)+g_1\dfrac{d\rho}{dg_1}\right)}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_2)\dfrac{\partial s}{\partial w}}\\[3mm]
\frac{dr}{dg_2}&=\frac{-f''\left(1+n+(r-n)\dfrac{\partial s}{\partial w}\right)}{1+n-f''\dfrac{\partial s}{\partial r}+f''(k+g_2)\dfrac{\partial s}{\partial w}}
\end{aligned}\tag{70}
$$

> $\rho=r$ かつ $d\rho/dg=0$(水平な供給曲線)を仮定すると、これらの導関数は本文と定性的に同じです。式(67)は、式(57)から $g_1(dr/dg)$ の項が消えたものです。式(68)の符号は、利子率と成長率の差が拡大するかどうかだけで決まります。原論文の印刷では、$dr/dg_2$ の分母第2項の偏微分が $\partial w$ と読めますが、式(50)と式(70)の第1式と整合するよう、$\partial s/\partial r$ として書いています。

| 記号・項目 | 意味 |
|---|---|
| $\rho$ | 外債の利子率($g_1$ の関数) |
| $d\rho/dg_1$ | 外債の供給曲線の傾き |

### 1.14 主要帰結

**主要式**

$$
\boxed{\begin{aligned}
r&=f'\!\left(\underbrace{\frac{s(\phi(r)-(r-n)(g_1+g_2),\,r)}{1+n}}_{\text{一人当たり貯蓄}/(1+n)}-\underbrace{g_2}_{\text{内債}}\right)\\[3mm]
\frac{dU}{dg_1}&=-\frac{\partial U}{\partial e^1}\left(\underbrace{(r-n)}_{\text{新規債務の税}}+\underbrace{\frac{dr}{dg_1}(g_1+g_2)}_{\text{既存債務の税}}+\underbrace{\frac{dr}{dg_1}\Bigl(k-\frac{s}{1+r}\Bigr)}_{\text{要素価格の変化}}\right)\\[3mm]
\frac{dU}{dg_2}&=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_2}(g_1+g_2)+\frac{dr}{dg_2}\Bigl(k-\frac{s}{1+r}\Bigr)\right)
\end{aligned}}\tag{71}
$$

**主要式の読み方**

**ひと目で言うと**：国債が定常状態の利子率と厚生に与える影響は、外債か内債かと、経済が効率的（$r\gt n$）か非効率（$r\lt n$）かで決まる。効率的な経済では、どちらの債務も、生涯効用を下げる。非効率な経済では、内債が効用を上げることがある。この効果は、「新規債務の税」「既存債務の税」「要素価格の変化」の3つに分解できる。

**① 定常状態の均衡**

$$
r=f'\!\left(\frac{s\bigl(\phi(r)-(r-n)(g_1+g_2),\,r\bigr)}{1+n}-g_2\right)
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $r$ | 利子率 | 左辺。資本の限界生産物 $f'(k)$ に等しい（競争均衡） |
| $f'(\cdot)$ | 資本労働比率 $k$ における資本の限界生産物 | $k$ が小さいほど高い |
| $s(w,r)/(1+n)$ | 労働者1人あたりの貯蓄 | $n$ は人口成長率。若年世代が $w$（賃金）と $r$ に応じて貯蓄する |
| $\phi(r)-(r-n)(g_1+g_2)$ | 税引き後の賃金 | $\phi(r)$ は要素価格フロンティア（利子率 $r$ のもとで可能な賃金）。$g_1,g_2$ は外債と内債（1人あたり）で、債務を維持するための税 $(r-n)(g_1+g_2)$ を引く |
| $-g_2$ | 内債による資本の押し出し | 貯蓄の一部が内債に使われ、資本に回る分が減る。外債は国内の貯蓄を使わないので、ここには現れない |

**意味**：定常状態の資本は、貯蓄から内債を引いた分で決まり、その資本の限界生産物が利子率に等しくなる。

**結論へのつながり**：外債 $g_1$ が増えると、利子率は $n$ から遠ざかる（$\operatorname{sign}(dr/dg_1)=\operatorname{sign}(r-n)$、式(39)）。内債 $g_2$ が増えると、利子率は上がる（$dr/dg_2\gt0$、式(48)(50)）。

**② 外債の効用への影響**

$$
\frac{dU}{dg_1}=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_1}(g_1+g_2)+\frac{dr}{dg_1}\Bigl(k-\frac{s}{1+r}\Bigr)\right)
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $\partial U/\partial e^1$ | 若年期消費の限界効用 | 効用の変化を、若年期の消費で測る換算率 |
| $(r-n)$ | 新規債務の税 | 外債を1単位増やしたときの、利払い（$r$）と人口成長（$n$）の差。$r\gt n$ なら税の負担になる |
| $\dfrac{dr}{dg_1}(g_1+g_2)$ | 既存債務の税 | 利子率が変わると、既存の債務の利払いが変わる分 |
| $\dfrac{dr}{dg_1}\Bigl(k-\dfrac{s}{1+r}\Bigr)$ | 要素価格の変化の効果 | 利子率が上がると賃金が $k$ だけ下がり（要素価格フロンティア）、貯蓄の収益が $s/(1+r)$ だけ上がる（本記事による補足） |

**意味**：外債を増やしたときの効用の変化は、税の負担（新規と既存）と、要素価格の変化の和で決まる。

**結論へのつながり**：効率的（$r\gt n$）なら3項がすべて負で、効用が下がる（式(42)(43)）。非効率（$r\lt n$）なら、税の項は効用を上げ、要素価格の効果は下げるので、先験的な結論はない。

**③ 内債の効用への影響**

$$
\frac{dU}{dg_2}=-\frac{\partial U}{\partial e^1}\left((r-n)+\frac{dr}{dg_2}(g_1+g_2)+\frac{dr}{dg_2}\Bigl(k-\frac{s}{1+r}\Bigr)\right)
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $(r-n)$ | 新規債務の税 | ②と同じ形 |
| $dr/dg_2$ | 内債の増加に伴う利子率の変化 | $dr/dg_2\gt0$。内債は資本を押し出し、利子率を上げる |
| 残りの2項 | 既存債務の税と、要素価格の変化 | ②と同じ形で、$dr/dg_1$ が $dr/dg_2$ に替わる |

**意味**：内債でも効用の変化は同じ3つの項に分けられる。違いは、内債が資本を押し出すので、利子率を必ず上げることである。

**結論へのつながり**：外債がない場合、効率的なら内債の増加で効用が下がり、非効率なら上がる（$\operatorname{sign}(dU/dg_2)=-\operatorname{sign}(r-n)$、式(52)）。内債で外債を償還する債務スワップでは、利子率が上がり、資本労働比率が下がる（式(58)(62)）。効率的ならスワップで効用が下がる。

**主要式のつながり**

```
① 均衡：外債 g1 は資本を押し出さず、内債 g2 は押し出す
② 外債の効用への影響 ＝ 新規債務の税 ＋ 既存債務の税 ＋ 要素価格の効果
③ 内債の効用への影響（同じ3項）
効率的（r>n）→ どの債務も効用を下げる／非効率（r<n）→ 内債が効用を上げうる
```

**比較静学(「正常」ケース：式(55)の安定条件と式(21)の分母が正)**

| 変化 | 結果 | 符号・式 |
|---|---|---|
| 外債 $g_1$ の増加 | 均衡利子率は $n$ から遠ざかる | $\operatorname{sign}(dr/dg_1)=\operatorname{sign}(r-n)$、式(39) |
| 外債の増加、効率的($r\gt n$) | 効用が下がる(税の2項と要素価格効果がすべて負) | 式(42)・(43) |
| 外債の増加、非効率($r\lt n$) | 税項は効用を上げ、要素価格効果は下げる。先験的な結論なし | 式(42)・(43) |
| 内債 $g_2$ の増加 | 均衡利子率は上がる | $dr/dg_2\gt0$、式(48)・(50) |
| 内債の増加(外債なし)、効率的 | 効用が下がる | $\operatorname{sign}(dU/dg_2)=-\operatorname{sign}(r-n)$、式(52) |
| 内債の増加(外債なし)、非効率 | 効用が上がる | 同上 |
| 内債の増加(外債あり)、非効率 | 効用は上がることも下がることもある | 式(57) |
| 債務スワップ(内債で外債を償還) | 利子率が上がり、資本労働比率が下がる | 式(58)・(62) |
| スワップ、効率的 | 効用が下がる | 式(61) |
| スワップ、非効率 | $g_1$ と $(k+g_2)(r-n)/(1+r)$ の大小で決まる | 式(61) |
| 内債と外債の比較(効率的) | 内債のほうが効用の低下が大きい | 式(61)の符号 |
| 供給曲線のほうが急な場合 | 結論が逆転(外債は $r$ を $n$ に近づけ、スワップは効用を上げる) | 式(64) |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 |
|---|---|
| 競争均衡の動学的非効率 | 貯蓄行動で決まる均衡利子率が人口成長率を下回りうる(コブ＝ダグラス例で、式(30)が $n$ より小さくなりうる) |
| 黄金律と競争均衡の乖離 | 黄金律は $F_K=n$ だが、競争均衡の利子率は貯蓄関数と生産関数で決まる(式(7)と式(30)) |
| 国債の長期的な負担 | 利払いのための税が生涯消費を直接減らし、貯蓄と資本ストックも減らす(外債の2つの効果、式(42)) |
| 内債による民間資本の押し出し | 家計のポートフォリオで国債が物的資本を置き換え、産出を減らす。外債の効果に上乗せされる(式(46)、式(52)) |
| 内債のほうが効用低下が大きい | 内債は外債と同じ税の効果に加え、資本の置き換えによる要素価格の悪化を伴う(式(61)) |
| 非効率な経済での国債の効用改善 | $r\lt n$ では、内債の増加は税負担を減らし利子率を $n$ に近づけるため、効用を上げうる(式(52)) |
| 先行研究の整理 | Bowen・Davis・Kopf (1960) は税の効果、Modigliani (1961) と Vickrey (1961) は資本置換の効果(資本市場の需要側)を論じており、これらは加算的(付録の論点) |

## 3. 整理している点 {#sec3}

- 国債の長期効果を、税の効果、要素価格(賃金と利子率)の変化を通じた効果、資本の置き換え効果(内債のみ)に分解し、外債・内債・スワップの違いを同じ枠組みで比較できます。
- 利子率が成長率に近づくか遠ざかるかで、効用への効果の符号が決まる、という判定基準を示しています(式(52)、式(61))。
- 資本市場の傾きの違い(「正常」ケースと付録Aのケース)によって、結論が逆転することを、2つの場合に分けて示しています。

## 4. 対象外の現象 {#sec4}

- 遺産がある場合: 国債残高の変化が遺産を変えれば、効果が変わりうると原論文は述べるのみで、扱いません。
- 移行過程と総効果: 比較は長期均衡のみで、移行期間の費用や社会厚生関数による評価は行いません。
- 債務の絶対額が固定の場合: 成長経済では漸近的に効果を持たないとして、債務・労働比率一定の場合だけを扱います。
- 満期構造・期待キャピタルゲイン: 債務はすべて1期満期で、毎期市場利子率で借り換えられます。
- 不確実性: 完全予見のみを扱います。
- 税の種類: 若年世代への一括税のみです。老年世代への課税は、若年から老年への世代間移転を伴う場合と同じとして述べるのみで、効果の完全な打ち消しは起きないと注記されています。
- 資本市場の動学理論: 資本市場の調整過程の理論はなく、需要・供給の傾きの2ケースを併記します。
- 技術進歩・資本減耗: 技術は不変、減耗はありません。
- 均衡の多重性: 安定な長期均衡は1つと仮定し、複数均衡は扱いません。
- 政府支出の側(均衡予算帰着): 4通りの組合せのうち、債務と税の代替(差分的帰着)のみを分析します。

## 5. 主要文献・関連論文 {#sec5}

- **[金字塔的論文]** Samuelson, P. A. (1958). An Exact Consumption-Loan Model of Interest with or without the Social Contrivance of Money. *Journal of Political Economy*, 66(6), 467–482.
  - **位置づけ**: 世代重複(OLG)モデルを定式化した原著論文。本モデルの、老年期の消費を支える貸借と「生物学的最適」の基礎。
- **[黄金律]** Phelps, E. S. (1961). The Golden Rule of Accumulation: A Fable for Growthmen. *American Economic Review*, 51(4), 638–643.
  - **位置づけ**: 消費を最大化する資本蓄積の黄金律($F_K=n$)を示した論文。本モデルの式(7)の出典。
- **[国債の長期効果]** Modigliani, F. (1961). Long-Run Implications of Alternative Fiscal Policies and the Burden of the National Debt. *Economic Journal*, 71(284), 730–755.
  - **位置づけ**: 集計的成長モデルで国債の長期効果(資本の置き換え)を論じた論文。Diamond (1965) が、個人の消費決定・税・産出の変化を明示して再検討した対象。
- **[リカード的な反論]** Barro, R. J. (1974). Are Government Bonds Net Wealth? *Journal of Political Economy*, 82(6), 1095–1117.
  - **位置づけ**: 世代間の遺産動機があると、国債が純資産とならない(中立性が成り立つ)ことを示した論文。本モデルの「遺産なし」の仮定との対比で重要。
- **[動学的効率性の検証]** Abel, A. B., Mankiw, N. G., Summers, L. H., & Zeckhauser, R. J. (1989). Assessing Dynamic Efficiency: Theory and Evidence. *Review of Economic Studies*, 56(1), 1–19.
  - **位置づけ**: 動学的効率性(本モデルの $r\gt n$ か $r\lt n$ か)を、実際の経済データで判定する基準を示し、検証した論文。

---

## 付録：導出手順 {#appendix}

### A.0 構造図

```
前提 (1)  人口成長
 │
 ├─ 計画経済      (2)(3)(4)(5) → (6) → 黄金律 (7)、配分 (8)
 │
 └─ 競争経済
      個人       (9)(10)(15)(16) → 間接効用 (17)
      要素価格   (11)(12)(13) → フロンティア (14)
      資本市場   (18)(19)(20) → ψ (21)
      動学       (22) → 安定条件 (23) → コブ＝ダグラス例 (24)〜(31)
 │
 国債 (32)(33)(34)
      ├─ 外債  (35)(36)(37) → (38)(39) → (40)(41)(42)(43)
      ├─ 内債  (44)(45)(46) → (47)(48) → (49)(50) → (51)(52)
      └─ 併存  (53)〜(57) → スワップ (58)〜(61) → 資本への効果 (62)(63)
 │
 逆ケース (64)、外債の供給曲線 (65)〜(70)
 │
 主要帰結 (71)
```

### A.1 使う道具

**T1 陰関数微分**

$G(x,y)=0$ のとき $dy/dx=-G_x/G_y$($G_y\ne0$)。均衡条件の全微分に使います。

**T2 ラグランジュ法と包絡線の考え方**

制約付き最大化の1階条件を、ラグランジュ乗数で表します。間接効用の微分には、予算制約の微分を併用します。

**T3 規模に関して収穫一定(オイラーの定理)**

$F(K,L)=Lf(k)$ から $F_K=f'(k)$、$F_L=f(k)-kf'(k)$。

**T4 連鎖律**

合成関数の微分。$\psi(\phi(r))$ の微分や、$r$ を通じた $w$ の変化に使います。

**T5 符号判定**

$f''\lt0$、$0\lt\partial s/\partial w\lt1$、安定条件による分母の正負の判定。

**T6 略記(付録のみ)**

$s_w\equiv\partial s/\partial w$、$s_r\equiv\partial s/\partial r$、$U_1\equiv\partial U/\partial e^1$、$U_2\equiv\partial U/\partial e^2$、$D_0\equiv1+n-f''s_r$。

### A.2 計画経済と黄金律(式(2)〜(8))

**Step 1　資源の分割**

期末の $K_t+Y_t$ を $K_{t+1}$ と $C_t$ に分け、$C_t=E^1_t+E^2_t=e^1_tL_t+e^2_tL_{t-1}$ とします。→ 式(2)

**Step 2　純投資の分離**

式(2)の両辺から $K_t$ を引くと $Y_t-(K_{t+1}-K_t)=C_t$ です。→ 式(3)

**Step 3　$k$ 一定の場合**

$k_{t+1}=k_t$ かつ $L_{t+1}=(1+n)L_t$ なので $K_{t+1}=(1+n)K_t$、すなわち $K_{t+1}-K_t=nK_t$ です。式(3)に代入します。→ 式(4)

**Step 4　一人当たり化**

式(4)を $L_t\gt0$ で割ります。$Y_t/L_t=y_t$、$K_t/L_t=k_t$、$L_{t-1}/L_t=1/(1+n)$(式(1))を使います。→ 式(5)

**Step 5　実行可能性**

消費は非負なので $y-nk\ge0$、すなわち $k\gt0$ で割って $f(k)/k\ge n$ です。

**Step 6　黄金律**

制約の高さ $f(k)-nk$ を $k$ について最大化します。1階条件は $f'(k)-n=0$、2階条件は $f''\lt0$ で最大です。→ 式(7)。この選択は $U$ の形に依存せず、消費配分とは独立です。

**Step 7　消費配分**

$\mathcal L=U(e^1,e^2)+\lambda\bigl(y-nk-e^1-e^2/(1+n)\bigr)$ とすると、1階条件は $U_1=\lambda$、$U_2=\lambda/(1+n)$ です。辺々を割って $U_1=(1+n)U_2$。→ 式(8)

**Step 8　非効率の理由**

$k\gt k^{\ast}$ なら、資本を捨てて $k^{\ast}$ に下げ、以後 $f(k^{\ast})-nk^{\ast}$ が $f(k)-nk$ を上回るので、すべての期の消費を永久に高められます。

| 入力・使う道具 | 内容 |
|---|---|
| 式(1) | $L_{t-1}/L_t=1/(1+n)$ |
| T2 | ラグランジュ法 |
| T5 | $f''\lt0$ による2階条件 |

**確認**

$n=0$ のとき、式(7)は $f'(k)=0$(消費を最大にする資本)、式(8)は $U_1=U_2$ です。

### A.3 要素価格フロンティア(式(9)〜(14))

**Step 1　オイラーの定理**

$F(K,L)=Lf(K/L)$ を微分します。$F_K=Lf'(k)\cdot(1/L)=f'(k)$。$F_L=f(k)+Lf'(k)\cdot(-K/L^2)=f(k)-kf'(k)$。

**Step 2　要素価格**

式(11)・(12)に代入して $r=f'(k)$、$w=f(k)-kf'(k)$。→ 式(13)

**Step 3　$w$ の $r$ による微分**

$dr/dk=f''$、$dw/dk=f'-f'-kf''=-kf''$。$f''\ne0$ なので $dw/dr=(dw/dk)/(dr/dk)=-k$。→ 式(14)の第1式

**Step 4　2階微分**

$d^2w/dr^2=d(-k)/dr=-1/(dr/dk)=-1/f''$。→ 式(14)の第2式

**確認**

コブ＝ダグラス($y=Ak^{\alpha}$)では $w=(1-\alpha)Ak^{\alpha}$、$r=\alpha Ak^{\alpha-1}$ なので、$dw/dr=\dfrac{\alpha}{\alpha-1}\dfrac{w}{r}=-\dfrac{\alpha}{1-\alpha}\cdot\dfrac{(1-\alpha)Ak^{\alpha}}{\alpha Ak^{\alpha-1}}=-k$ で、式(14)と一致します。

| 入力・使う道具 | 内容 |
|---|---|
| T3 | $F_K=f'$、$F_L=f-kf'$ |
| T4 | $dw/dr=(dw/dk)/(dr/dk)$ |

### A.4 個人の最適化(式(9)(10)(15)〜(17))

**Step 1　生涯予算制約**

式(9)・(10)から $s$ を消去します。$e^1=w-s$、$e^2=(1+r)s$ より $e^1+e^2/(1+r)=w$。

**Step 2　1階条件**

$\mathcal L=U+\mu\bigl(w-e^1-e^2/(1+r)\bigr)$ とすると、$U_1=\mu$、$U_2=\mu/(1+r)$。割って $U_1=(1+r)U_2$。→ 式(15)

**Step 3　貯蓄関数と正常財**

式(15)と予算制約から $e^1(w,r)$ が定まり、$s=w-e^1$。→ 式(16)。$e^1$ が正常財なら $\partial e^1/\partial w\gt0$ で $s_w=1-\partial e^1/\partial w\lt1$。$e^2=(1+r)s$ が正常財なら $s_w\gt0$。

**Step 4　$V$ の賃金微分**

$V(w,r)=U(e^1(w,r),e^2(w,r))$ なので $\partial V/\partial w=U_1\,\partial e^1/\partial w+U_2\,\partial e^2/\partial w$。$U_2=U_1/(1+r)$ を代入して $U_1\bigl[\partial e^1/\partial w+(1/(1+r))\,\partial e^2/\partial w\bigr]$。予算制約を $w$ で微分すると括弧内は1です。→ 式(17)の第1式

**Step 5　$V$ の利子率微分**

同様に $\partial V/\partial r=U_1\bigl[\partial e^1/\partial r+(1/(1+r))\,\partial e^2/\partial r\bigr]$。予算制約を $r$ で微分すると $\partial e^1/\partial r+(\partial e^2/\partial r)/(1+r)-e^2/(1+r)^2=0$ なので括弧内は $e^2/(1+r)^2$。$e^2=(1+r)s$ から $s/(1+r)$。→ 式(17)の第2式

| 入力・使う道具 | 内容 |
|---|---|
| T2 | ラグランジュ法、予算制約の微分 |
| T5 | 正常財による $0\lt s_w\lt1$ |

**確認**

対数効用(式(24))では $e^1=\beta w$($r$ に依存しない)で、$\partial V/\partial r=U_1s/(1+r)=(\beta/e^1)(1-\beta)w/(1+r)=(1-\beta)/(1+r)$ です。これは $V=\beta\log\beta w+(1-\beta)\log\bigl((1-\beta)(1+r)w\bigr)$ を $r$ で微分した値 $(1-\beta)/(1+r)$ と一致します。

### A.5 資本市場と $\psi$ 関数(式(18)〜(21))

**Step 1　供給**

世代の規模 $L_t$ に個人の貯蓄を掛けます。→ 式(18)

**Step 2　需要**

企業家の利潤最大化から、$r_{t+1}=F_K=f'(K_{t+1}/L_{t+1})$。→ 式(19)

**Step 3　均衡**

$S_t=K_{t+1}$ で、$L_{t+1}=(1+n)L_t$ を使うと $K_{t+1}/L_{t+1}=L_ts/\bigl((1+n)L_t\bigr)=s/(1+n)$。→ 式(20)

**Step 4　陰関数微分**

式(20)を $w_t$ で全微分します。$dr_{t+1}=\dfrac{f''}{1+n}\bigl(s_w\,dw_t+s_r\,dr_{t+1}\bigr)$。整理して $\bigl(1+n-f''s_r\bigr)dr_{t+1}=f''s_w\,dw_t$。→ 式(21)

**Step 5　符号**

$f''\lt0$、$s_w\gt0$ で分子は負。「正常」ケースでは分母 $D_0\gt0$ なので $\psi'\lt0$。

| 入力・使う道具 | 内容 |
|---|---|
| 式(1) | $L_{t+1}=(1+n)L_t$ |
| T1 | 陰関数微分 |
| T5 | 符号判定 |

**確認**

コブ＝ダグラス($s_r=0$、$s_w=1-\beta$)なら $\psi'=f''(1-\beta)/(1+n)$ で、式(27)を $w$ で微分した値 $\alpha(\alpha-1)A\bigl((1-\beta)/(1+n)\bigr)^{\alpha-1}w^{\alpha-2}$ と一致します($f''=\alpha(\alpha-1)Ak^{\alpha-2}$ と $k=(1-\beta)w/(1+n)$ から)。

### A.6 動学と安定性(式(22)(23))

**Step 1　合成**

$r_t$ から $w_t=\phi(r_t)$ が決まり、$r_{t+1}=\psi(w_t)$。→ 式(22)

**Step 2　連鎖律**

$dr_{t+1}/dr_t=\psi'\phi'$。式(21)と式(14)から $\psi'\phi'=\dfrac{f''s_w}{D_0}\cdot(-k)=\dfrac{-kf''s_w}{D_0}$。→ 式(23)

**Step 3　符号と安定**

$\psi'\lt0$、$\phi'=-k\lt0$ なので積は正。均衡点で傾きが1以下なら、近傍で階段状に収束します。→ 式(23)の不等式

| 入力・使う道具 | 内容 |
|---|---|
| 式(14)、式(21) | $\phi'$、$\psi'$ |
| T4 | 連鎖律 |

**確認**

コブ＝ダグラスの式(23)の値は $(1-\alpha)r(1-\beta)/(1+n)$ で、均衡($r=r^{E}$、式(30))で $\alpha$ になります。$0\lt\alpha\lt1$ なので安定条件を満たし、式(29)の $r_t^{\alpha}$ の次数とも一致します。

### A.7 コブ＝ダグラス例(式(24)〜(31))

**Step 1　貯蓄関数**

$\mathcal L=\beta\log e^1+(1-\beta)\log e^2+\mu\bigl(w-e^1-e^2/(1+r)\bigr)$。1階条件は $\beta/e^1=\mu$、$(1-\beta)/e^2=\mu/(1+r)$。よって $e^2=\dfrac{1-\beta}{\beta}(1+r)e^1$。予算制約に代入すると $e^1\bigl(1+\tfrac{1-\beta}{\beta}\bigr)=w$、すなわち $e^1=\beta w$。$s=w-e^1=(1-\beta)w$。→ 式(25)。このとき $s_r=0$、$s_w=1-\beta$。

**Step 2　$f$ の微分**

$f(k)=Ak^{\alpha}$ から $f'=\alpha Ak^{\alpha-1}$。

**Step 3　$\psi$**

式(20)に $s=(1-\beta)w_t$ を代入します。→ 式(27)

**Step 4　$\phi$**

$r=\alpha Ak^{\alpha-1}$ を $k$ について解くと $k=\bigl(r/(\alpha A)\bigr)^{1/(\alpha-1)}$。これを $w=(1-\alpha)Ak^{\alpha}$ に代入し、$A$ の指数 $1-\frac{\alpha}{\alpha-1}=\frac{1}{1-\alpha}$、$\alpha$ の指数 $-\frac{\alpha}{\alpha-1}=\frac{\alpha}{1-\alpha}$ を整理します。→ 式(28)

**Step 5　合成**

式(28)を $\alpha-1$ 乗します。$w_t^{\alpha-1}=(1-\alpha)^{\alpha-1}\alpha^{-\alpha}A^{-1}r_t^{\alpha}$。式(27)に代入すると $r_{t+1}=\alpha^{1-\alpha}\bigl[(1-\beta)(1-\alpha)/(1+n)\bigr]^{\alpha-1}r_t^{\alpha}$。→ 式(29)

**Step 6　不動点**

$r=c\,r^{\alpha}$($c$ は式(29)の係数)から $r^{1-\alpha}=c$、すなわち $r=c^{1/(1-\alpha)}$。→ 式(30)

**Step 7　黄金律との一致**

$r^{E}=n$ とおくと $\alpha(1+n)=n(1-\alpha)(1-\beta)$。$n$ について解いて $n\bigl[(1-\alpha)(1-\beta)-\alpha\bigr]=\alpha$。→ 式(31)

| 入力・使う道具 | 内容 |
|---|---|
| T2 | ラグランジュ法 |
| T3 | $f$ の形 |
| 式(20)、式(13)、式(14) | $\psi$、$\phi$ の導出 |

**確認**

$\alpha=0.3$、$\beta=0.5$ なら式(31)から $n=0.3/(0.7\cdot0.5-0.3)=6$ です。このとき式(30)は $0.3\cdot7/(0.7\cdot0.5)=6=n$ で一致します。

### A.8 国債の設定(式(32)〜(34))

**Step 1　債務比率一定**

$G_t=gL_t$ とすると $G_{t+1}=gL_{t+1}=g(1+n)L_t=(1+n)G_t$。→ 式(32)

**Step 2　政府の予算**

利払い $r_tG_t$ を、税 $T_t$ と新規発行 $G_{t+1}-G_t=nG_t$ で賄います。$T_t=r_tG_t-nG_t=(r_t-n)G_t$。$L_t$ で割ると一人当たり $\tau_t=(r_t-n)g$。→ 式(33)

**Step 3　税引後賃金**

外債の場合は $g=g_1$。賃金から税を引きます。→ 式(34)

| 入力・使う道具 | 内容 |
|---|---|
| 式(1) | $L_{t+1}=(1+n)L_t$ |

**確認**

$r=n$ なら $\tau=0$ で、追加債務が利払いをちょうど賄います(原論文脚注14)。

### A.9 外債の効果(式(35)〜(43))

**Step 1　均衡式への代入**

式(20)の賃金を税引後賃金(式(34))に置き換えます。→ 式(35)

**Step 2　安定条件**

$w_t=\phi(r_t)$ として式(35)を $r_t$ で全微分します。$D_0\,dr_{t+1}=f''s_w\bigl(\phi'-g_1\bigr)dr_t=-f''(k+g_1)s_w\,dr_t$。→ 式(36)

**Step 3　$\psi$ のシフト**

式(35)を $g_1$ で偏微分します。$\partial r_{t+1}/\partial g_1=\dfrac{f''}{1+n}\bigl(-s_w(r_t-n)+s_r\,\partial r_{t+1}/\partial g_1\bigr)$。$D_0$ でまとめて $f''(n-r_t)s_w/D_0$。→ 式(37)。$f''\lt0$ なので符号は $r_t-n$ と同じです。

**Step 4　長期均衡**

長期均衡では $r_t=r_{t+1}=r$、$w=\phi(r)$。→ 式(38)

**Step 5　$dr/dg_1$**

式(38)を $g_1$ で全微分します。$dr=\dfrac{f''}{1+n}\Bigl[s_w\bigl(-k\,dr-(r-n)\,dg_1-g_1\,dr\bigr)+s_r\,dr\Bigr]$。$dr$ の項を左辺にまとめて、$\bigl[D_0+f''(k+g_1)s_w\bigr]dr=-f''s_w(r-n)\,dg_1$。→ 式(39)

**Step 6　効用の変化**

$U=V(\hat w,r)$ を $g_1$ で微分します。→ 式(40)(式(17)を使う)

**Step 7　税引後賃金の変化**

$\hat w=\phi(r)-(r-n)g_1$ を $g_1$ で微分すると $-k\,dr/dg_1-g_1\,dr/dg_1-(r-n)$。→ 式(41)

**Step 8　代入**

式(41)を式(40)に代入します。$\dfrac{\partial U}{\partial e^1}\Bigl[-(k+g_1)\dfrac{dr}{dg_1}-(r-n)+\dfrac{s}{1+r}\dfrac{dr}{dg_1}\Bigr]$ で、符号をくくり出して整理します。→ 式(42)

**Step 9　長期均衡での書き換え**

長期均衡では $k=s/(1+n)$。$k-\dfrac{s}{1+r}=k-\dfrac{(1+n)k}{1+r}=\dfrac{k(r-n)}{1+r}$。→ 式(43)

| 入力・使う道具 | 内容 |
|---|---|
| 式(14)、式(17) | $\phi'=-k$、$V$ の微分 |
| T1、T4 | 陰関数微分、連鎖律 |
| T5 | $D_0+f''(k+g_1)s_w\gt0$(式(36)の安定条件から) |

**確認**

$g_1=0$ なら式(39)の分母は $D_0+f''ks_w$ で、安定条件(式(23))より正です。また $r=n$ なら $dr/dg_1=0$、$dU/dg_1=0$ です(式(43))。

### A.10 内債の効果(式(44)〜(52))

**Step 1　資本市場の均衡**

内債の分だけ貯蓄が政府に回ります。→ 式(44)。$L_{t+1}$ で割ります。→ 式(45)

**Step 2　$r_{t+1}$ の式**

式(45)を $k_{t+1}$ について解き、$r_{t+1}=f'(k_{t+1})$ に代入します。賃金は税引後。→ 式(46)

**Step 3　安定条件**

外債(Step 2、A.9)と同様に、$w_t=\phi(r_t)$ として全微分します。→ 式(47)

**Step 4　$\psi$ のシフト**

式(46)を $g_2$ で偏微分します。$\dfrac{\partial r_{t+1}}{\partial g_2}=f''\Bigl[\dfrac{-s_w(r-n)+s_r\,\partial r_{t+1}/\partial g_2}{1+n}-1\Bigr]$。整理すると $D_0\,\dfrac{\partial r_{t+1}}{\partial g_2}=-f''\bigl[s_w(r-n)+(1+n)\bigr]$。→ 式(48)。符号は、$s_w\lt1$ により $s_w(r-n)+(1+n)\gt r+1\gt0$ と、$D_0\gt0$ から正。

**Step 5　長期均衡**

→ 式(49)。式(49)を $g_2$ で全微分すると、$\bigl[D_0+f''(k+g_2)s_w\bigr]\dfrac{dr}{dg_2}=-f''\bigl[(r-n)s_w+(1+n)\bigr]$。→ 式(50)

**Step 6　効用**

式(40)・(41)で $g_1$ を $g_2$ に置き換えます。→ 式(51)

**Step 7　簡単化**

式(45)の長期均衡版は $s=(1+n)(k+g_2)$。$k+g_2-\dfrac{s}{1+r}=\dfrac{(k+g_2)(r-n)}{1+r}$ なので、式(51)の括弧内は $(r-n)\Bigl[1+\dfrac{k+g_2}{1+r}\dfrac{dr}{dg_2}\Bigr]$。→ 式(52)

| 入力・使う道具 | 内容 |
|---|---|
| 式(40)、式(41) | 効用変化の分解 |
| T1、T4、T5 | 陰関数微分、連鎖律、符号判定 |

**確認**

$g_2=0$ なら式(50)の分母は $D_0+f''ks_w$。$r=n$ のとき式(52)は $dU/dg_2=0$ で、$r\gt n$ で負、$r\lt n$ で正です(括弧内は $dr/dg_2\gt0$ より1より大)。

### A.11 内債・外債の併存(式(53)〜(63))

**Step 1　併存の均衡式**

税は $(g_1+g_2)$ に対してかかり、資本の需要側には内債 $g_2$ だけが入ります。→ 式(53)(54)(55)

**Step 2　利子率の変化**

式(54)を全微分します。$dr=\dfrac{f''}{1+n}\Bigl[s_w\bigl(-(k+g_1+g_2)dr-(r-n)\,d(g_1+g_2)\bigr)+s_r\,dr\Bigr]-f''\,dg_2$。$dg_1$ だけ動かすと式(56)の第1式、$dg_2$ だけ動かすと第2式です。→ 式(56)

**Step 3　効用の変化**

$\hat w=\phi(r)-(r-n)(g_1+g_2)$ より $d\hat w/dg_i=-(k+g_1+g_2)\,dr/dg_i-(r-n)$。式(40)に代入して整理します。→ 式(57)

**Step 4　スワップの利子率効果**

式(56)の2つの式を引くと、$(r-n)s_w$ の項が打ち消されて分子は $-f''(1+n)$。→ 式(58)。分母は安定条件より正で、$-f''\gt0$ なので正。

**Step 5　スワップの効用効果**

式(57)の差をとると $(r-n)$ の項が消えます。→ 式(59)。$s=(1+n)(k+g_2)$ より、括弧内を $k-\dfrac{s}{1+r}=\dfrac{(r-n)k-(1+n)g_2}{1+r}$ と書きます。さらに $g_2+k-\dfrac{s}{1+r}=\dfrac{(k+g_2)(r-n)}{1+r}$ を使うと、括弧内は $g_1+\dfrac{(k+g_2)(r-n)}{1+r}$。→ 式(61)。展開して並べ替えたものが式(60)です。

**Step 6　資本ストックの変化**

$r=f'(k)$ から $dr=f''\,dk$。式(58)を $f''$ で割ります。→ 式(62)。

**Step 7　望ましい富の反応**

$\partial s/\partial k=s_r\,\dfrac{\partial r}{\partial k}+s_w\,\dfrac{\partial\hat w}{\partial r}\dfrac{\partial r}{\partial k}$、$\partial r/\partial k=f''$、$\partial\hat w/\partial r=-(k+g_1+g_2)$。→ 式(63)

| 入力・使う道具 | 内容 |
|---|---|
| 式(40)(41)(51)(56) | 効用・利子率の変化 |
| T1、T4、T5 | 陰関数微分、連鎖律、符号判定 |

**確認**

$g_1=0$ なら式(56)の第2式は式(50)に、$g_2=0$ なら第1式は式(39)に一致します。また式(61)で効率的($r\gt n$)なら、括弧内は $g_1+(k+g_2)(r-n)/(1+r)\gt0$ で、式(58)の差が正なので、$dU/dg_2-dU/dg_1\lt0$ です。

### A.12 逆ケースと外債の供給曲線(式(64)〜(70))

**Step 1　逆ケースの符号**

式(64)の傾き $\psi'\phi'=-kf''s_w/D_0$ は分子が正なので、$\lt0$ となるには $D_0\lt0$。さらに $f''(k+g)s_w\lt0$ なので、各式の分母 $D_0+f''(k+g_1+g_2)s_w$ も負です。

**Step 2　帰結**

式(56)で、$dr/dg_1$ の符号は $-(r-n)$ の符号になり、利子率は $n$ に近づきます。$dr/dg_2$ の分子は正(A.10 Step 4)で、分母が負なので $dr/dg_2\lt0$。式(58)の差も負です。式(61)で、効率的($r\gt n$)なら括弧内が正で、差が負なので $dU/dg_2-dU/dg_1\gt0$ で、スワップは効用を上げます。

**Step 3　外債の供給曲線(式(65)〜(67))**

外債の利払いが $(\rho-n)g_1$。$\hat w$ を $g_1$ で微分すると $\rho$ も $g_1$ の関数なので $-g_1\,d\rho/dg_1$ が加わります。→ 式(65)(66)。式(40)に代入し、$g_2$ がある場合は $k+g_2-s/(1+r)$ の形になります。→ 式(67)

**Step 4　スワップ(水平な供給曲線)**

$\rho=r$、$d\rho/dg_1=0$ とすると、式(67)の $dU/dg_1$ は $-U_1\bigl[(r-n)+(dr/dg_1)(k+g_2-s/(1+r))\bigr]$ で、2式の差は $(r-n)$ の項が消えて式(68)。

**Step 5　$dr/dg$**

式(69)を $g_1$ で全微分します。$\bigl[D_0+f''(k+g_2)s_w\bigr]\dfrac{dr}{dg_1}=-f''s_w\bigl[(\rho-n)+g_1\,d\rho/dg_1\bigr]$。$g_2$ で微分すると式(50)と同じです。→ 式(70)

| 入力・使う道具 | 内容 |
|---|---|
| T1、T4、T5 | 陰関数微分、連鎖律、符号判定 |

**確認**

$\rho=r$、$d\rho/dg_1=0$ なら式(70)の第1式は $-f''s_w(r-n)/\bigl[D_0+f''(k+g_2)s_w\bigr]$ で、式(39)の $g_1$ を除いた形と一致します。

### A.13 主要帰結の符号(式(71))

**Step 1　$dr/dg$ の符号(「正常」ケース)**

分母 $D_0+f''(k+g_1+g_2)s_w\gt0$(安定条件)。式(56)の第1式の分子は $-f''s_w(r-n)$ で、符号は $r-n$。第2式の分子は $-f''[(r-n)s_w+(1+n)]\gt0$。

**Step 2　外債の効用**

式(43)で、第1・2項は $r\gt n$ なら負(効用を下げる)、第3項は $(r-n)\,dr/dg_1\gt0$ により常に負。→ 効率的なら負。$r\lt n$ では第1・2項が正で第3項が負なので、符号は不定。

**Step 3　内債の効用**

式(52)の括弧内は正。符号は $-(r-n)$。

**Step 4　スワップ**

式(61)(A.11 の確認)。

| 入力・使う道具 | 内容 |
|---|---|
| 式(39)(43)(52)(56)(61) | 符号判定の対象 |

**確認**

式(71)は式(54)・(57)をまとめたもので、$g_1=0$ なら内債の結果(式(52))、$g_2=0$ なら外債の結果(式(43))に一致します。

### A.14 著者について

**Peter A. Diamond(ピーター・A・ダイヤモンド)**

- **アカデミックな経歴**: 1940年、米国ニューヨーク生まれ。イェール大学で学士(数学)、マサチューセッツ工科大学(MIT)で経済学の博士号(1963年)を取得。カリフォルニア大学バークレー校で助教授として勤務した後(本論文の脚注に、バークレー校の助教授とある)、MITに移り、のちにMITのInstitute Professor(名誉教授)。
- **主要な研究分野**: 公共経済学(最適課税、社会保険、年金)、世代重複モデルと国債・年金、サーチ理論による労働市場分析、マクロ経済学。
- **評判・学術的貢献**: 2010年に、労働市場のサーチ摩擦に関する分析で、Dale T. Mortensen、Christopher A. Pissarides とともにノーベル経済学賞を受賞。James Mirrlees との最適課税に関する共著(1971年)でも知られる。計量経済学会(Econometric Society)およびアメリカ経済学会(AEA)の会長を務めた。

---

**原論文**: Peter A. Diamond (1965), "National Debt in a Neoclassical Growth Model," *American Economic Review*, 55(5), 1126–1150. 本記事は同論文の数理モデルを整理した解説であり、原論文の著作権は原著者・出版社に帰属します。
{% endraw %}
