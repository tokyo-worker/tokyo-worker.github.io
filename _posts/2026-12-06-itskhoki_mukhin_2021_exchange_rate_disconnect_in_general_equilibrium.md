---
layout: post
title: "Itskhoki & Mukhin (2021) \"Exchange Rate Disconnect in General Equilibrium\"、Journal of Political Economy: 数理モデル"
date: 2026-12-06 00:00:00 +0900
categories: [国際マクロ経済学, 為替レート理論]
math: true
---

{% raw %}
# Itskhoki & Mukhin (2021) "Exchange Rate Disconnect in General Equilibrium"、Journal of Political Economy: 数理モデル
### 国際資産需要ショックと財市場の分断による為替レート・パズルの統一的解明

---

## 目次

- [0. 論文の紹介](#sec0)
- [1. 数理モデル](#sec1)
  - 1.0 前提 ／ 1.1 家計の最適化とリスクシェアリング条件 ／ 1.2 価格設定と実質為替レート・交易条件 ／ 1.3 財市場・労働市場の均衡と消費（Backus-Smithパズルの解消） ／ 1.4 金融セクターと裁定の限界 ／ 1.5 主要帰結：為替レートの動学と全パズルの統一的説明
- [2. 説明できる現象](#sec2)
- [3. モデルが整理している点](#sec3)
- [4. 対象外の現象](#sec4)
  - 4.1 論文が主張しないこと ／ 4.2 結論を支えている暗黙の仮定 ／ 4.4 未解決の問い・今後の課題
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - A.0 構造図 ／ A.1 使う道具 ／ A.2 実質為替レートと交易条件の導出 ／ A.3 消費・産出量とBackus-Smith関係の導出 ／ A.4 基準モデルの為替レート動学とランダムウォーク近似の導出 ／ A.5 金融セクター導入モデルの為替レート動学と内生的ボラティリティの導出 ／ [A.6 共通基準設例と全数式の具体的計算](#examples) ／ [A.7 サージェント12の教訓による総合レビュー](#sargent-review) ／ [A.8 著者について](#authors)

---

## 0. 論文の紹介 {#sec0}

**書誌**：Oleg Itskhoki and Dmitry Mukhin, "Exchange Rate Disconnect in General Equilibrium," *Journal of Political Economy*, Vol. 129, No. 8 (August 2021), pp. 2183–2232.（本記事は著者公開のNBER Working Paper No. 23401, May 2017の記述・式番号・カリブレーションに基づいている）

**論文リンク**：
- 無料で全文を読める版：[NBER Working Paper No. 23401（公式ワーキングペーパー版）](https://www.nber.org/system/files/working_papers/w23401/w23401.pdf) ／ [LSE Research Online（オープンアクセス版）](https://researchonline.lse.ac.uk/id/eprint/112140/) ／ [著者個人サイト版（Oleg Itskhoki）](https://itskhoki.com/papers/disconnect.pdf)
- 公式版（出版社・DOI）：[https://doi.org/10.1086/714447](https://doi.org/10.1086/714447)（閲覧に契約や所属機関経由のアクセスが必要な場合がある）

**論文の内容**：名目・実質為替レートがマクロ経済ファンダメンタルズと相関せずランダムウォークのように激しく変動する「為替レート分断（Exchange Rate Disconnect）」をはじめ、購買力平価（PPP）パズル、交易条件パズル、Backus-Smithパズル、無カバー金利平価（UIP）パズルという国際マクロ経済学の5大パズルを単一の動学的一般均衡モデルで同時に説明する。著者らは閉鎖経済極限（アウタルキー極限）における診断テストを用い、国際資産需要ショック（金融ショック）のみがすべてのパズルと整合的な為替レート変動を生み出せる唯一のショックであることを証明した。さらに、消費のホームバイアス、価格設定の戦略的補完性、内外財の低い代替弾力性という実証に基づく伝達メカニズムを組み合わせることで、価格の硬直性に頼らずともデータと定量的に一致する為替レートとマクロ変数の共変動が再現されることを示した。

**本記事の位置づけ**：この記事は、この論文の背景にある数理モデルについての記事です。原論文の2国動学的一般均衡モデル（基準モデルおよび金融セクター拡張モデル）の対数線形化体系、アウタルキー極限でのショック選別命題、および主要帰結の閉形式解を対象とし、カリブレーションに基づく数値検証はモデルの基本特性の確認に必要な範囲に限定している。

**読解の手がかり（5C）**：

- **Category**：理論モデル（2国動学的一般均衡モデルおよびカリブレーションによる定量的検証）。
- **Context**：Meese & Rogoff (1983) や Obstfeld & Rogoff (2001) が整理した国際マクロ経済学の6大パズルに対し、Jeanne & Rose (2002) や Gabaix & Maggiori (2015) の金融市場の摩擦と、Atkeson & Burstein (2008) の価格設定の戦略的補完性を統合する基盤の上に立つ。
- **Correctness（鍵となる仮定）**：消費における強いホームバイアス（仮定A1：$$0 \lt \gamma \lt 1/2$$、基準値 $$\gamma = 0.07$$）、価格設定における戦略的補完性（仮定A2：$$0 \lt \alpha \lt 1/2$$）、およびマーシャル・ラーナー条件を満たす内外財の代替弾力性（仮定A3：$$\theta \gt 1/\sigma$$ かつ $$\theta \gt 1/2 + \gamma/[(1-\phi)(1-2\gamma)]$$）が結論を支えており、仮定A1を外して貿易開放度を高めるとマクロ変数のボラティリティが過大になり分断が崩れ、仮定A2を外すと交易条件のボラティリティが過大になる。
- **Contributions**：従来の国際マクロモデルが依拠してきた「貨幣ショック＋価格硬直性」や「生産性ショック」ではなく、持続的な国際資産需要ショック（UIPショック）こそが為替レート変動の主因（分散の70%超）であることを理論的・定量的に証明した点にある。
- **Clarity**：変数の対数偏差（小文字表記）と定常状態比偏差（純輸出 $$nx_t$$ や対外純資産 $$b_t^{\ast}$$）が混在する点、およびアウタルキー極限（$$\gamma \to 0$$）と持続性極限（$$\beta\rho \to 1$$）という2つの極限操作を用いて性質を証明する構成に注意が必要である。

**式番号の対応**：

| 本記事の式番号 | 原論文（NBER WP 23401）の式番号・位置 | 内容の概要 |
|---|---|---|
| 式(1) | 式(1) | 家計の生涯期待効用 |
| 式(2) | 式(2) | 家計のフロー予算制約（基準モデル） |
| 式(3) | 式(3) | 労働供給の最適条件 |
| 式(4) | 式(4) | 自国債・外国債のオイラー方程式と確率的割引因子 |
| 式(5) | 式(5) | 自国財・外国財への需要関数（Kimball集計） |
| 式(6) | 式(8), (9) | 生産関数と限界費用 |
| 式(7) | 式(12), (13) | 国内向け・輸出向け価格設定式 |
| 式(8) | 式(19), (20) | 国のフロー予算制約と純輸出・交易条件の定義 |
| 式(9) | 式(21) | アウタルキー極限における為替レート分断の定義 |
| 式(10) | 式(22) | 対数線形化された無カバー金利平価（UIP）条件 |
| 式(11) | 式(23) | 金融ショック $$\psi_t$$ の AR(1) 過程 |
| 式(12) | 式(24), (25) | 基準モデルの動学システム（期待減価率と対外純資産蓄積） |
| 式(13) | 式(29), (32) | 実質為替レートの定義と名目為替レートとの比例関係 |
| 式(14) | 式(35) | 生産者価格ベース実質為替レートと交易条件の決定式 |
| 式(15) | 式(38) | 相対消費と実質為替レートの均衡関係（Backus-Smith解消） |
| 式(16) | 式(41), (42) | 名目金利差の決定式 |
| 式(17) | 式(45), (46) | 金融セクターにおけるノイズトレーダーと裁定取引業者の需要 |
| 式(18) | 式(47) | 金融セクター導入時の修正UIP条件 |
| 式(19) | 式(26) | 基準モデルの均衡名目為替レート過程（ARIMA(1,1,1)） |
| 式(20) | 式(48) | 金融セクター導入モデルの均衡名目為替レート過程（ARMA(2,1)） |

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間・市場構造**

離散時間無限期間（$$t = 0, 1, 2, \dots$$）の2国世界経済（自国：Home、外国：Foreign、外国変数には上付き $$\ast$$ を付す）を考える。自国通貨（ユーロ）建ての外国通貨（ドル）価格を名目為替レート $$\mathcal{E}_t$$ と定義し、$$\mathcal{E}_t$$ の上昇は自国通貨の下落（減価）を表す。各国には代表的個人（家計）、同質的企業の連続体、および政府が存在する。基準モデルでは国際的に取引される資産は外国通貨建て無リスク割引債 $$B_t^{\ast}$$ のみであり、自国通貨建て割引債 $$B_t$$ は自国内でのみ取引される（純供給ゼロ）。対称的定常状態（$$B^{\ast} = 0, \mathcal{E} = \mathcal{Q} = \mathcal{S} = 1$$）の周りで対数線形化して解く。

**A1 消費のホームバイアス（貿易開放度の制約）**

自国支出に占める外国財の定常状態シェア $$\gamma$$ は $$0 \lt \gamma \lt 1/2$$ を満たし、極めて小さい（基準値 $$\gamma = 0.07$$）。$$\gamma \to 0$$ は閉鎖経済（アウタルキー）極限を表し、この仮定を外して $$\gamma \to 1/2$$ に近づけると為替レート変動が実物経済へ大きく波及し、消費やGDPのボラティリティが過大となる。

**A2 価格設定における戦略的補完性（Pricing-to-Market）**

企業の価格設定における競合他社価格への戦略的補完性弾力性 $$\alpha$$ は $$0 \lt \alpha \lt 1/2$$ を満たす（基準値 $$\alpha = 0.4$$）。$$\alpha \gt 0$$ により一物一価の法則（LOP）が崩れ、輸出価格が現地競合価格に引き寄せられるため交易条件のボラティリティが抑えられる。$$\alpha = 0$$ とすると交易条件のボラティリティが実質為替レートを上回り、$$\alpha \gt 1/[2(1-\gamma)]$$ とすると交易条件と実質為替レートの相関が反事実的な負となる。

**A3 内外財の代替弾力性と正則条件（マーシャル・ラーナー条件）**

自国財と外国財の代替弾力性 $$\theta$$ は $$\theta \gt 1/\sigma$$ かつ $$\theta \gt \frac{1}{2} + \frac{1}{1-\phi}\frac{\gamma}{1-2\gamma}$$ を満たす（基準値 $$\theta = 1.5, \sigma = 2, \phi = 0.5$$）。前者は金利差と期待為替減価率の負の相関（$$\lambda_1 \gt 0$$）を保証し、後者は実質減価が純輸出を改善させる一般均衡版マーシャル・ラーナー条件（$$\lambda_2 \gt 0$$）を保証する。

**A4 金融政策ルール（国内インフレ・賃金安定化）**

基準モデルでは価格・賃金の硬直性を捨象し、各国中央銀行は自国名目賃金インフレを完全に安定化させる（$$W_t \equiv 1, W_t^{\ast} \equiv 1$$、すなわち $$w_t = w_t^{\ast} \equiv 0$$）。固定相場制へ政策ルールを切り替えると名目・実質為替レートのボラティリティは急減する（Mussaパズル）。

---

### 1.1 家計の最適化とリスクシェアリング条件

**家計の効用最大化と予算制約**

$$
\underbrace{\mathbb{E}_0 \sum_{t=0}^{\infty} \beta^t e^{\chi_t} \left( \frac{1}{1-\sigma} C_t^{1-\sigma} - \frac{e^{\kappa_t}}{1+1/\nu} L_t^{1+1/\nu} \right)}_{\text{生涯期待効用}} \tag{1}
$$

> （式の意図・補足）自国の代表的個人の生涯期待効用を定義する式である。原論文の式(1)に由来する。消費 $$C_t$$ からの効用と労働 $$L_t$$ からの不効用が分離可能なCRRA型であり、$$\chi_t$$ は異時点間選好ショック、$$\kappa_t$$ は労働ウェッジ（粘着賃金などを代理する選好ショック）を表す。

$$
\underbrace{P_t C_t}_{\text{消費支出}} \qquad + \qquad \underbrace{\frac{B_{t+1}}{R_t}}_{\text{自国債購入}} \qquad + \qquad \underbrace{\frac{B_{t+1}^{\ast} \mathcal{E}_t}{e^{\psi_t} R_t^{\ast}}}_{\text{外国債購入}} \qquad \le \qquad \underbrace{B_t}_{\text{自国債償還}} \qquad + \qquad \underbrace{B_t^{\ast} \mathcal{E}_t}_{\text{外国債償還}} \qquad + \qquad \underbrace{W_t L_t}_{\text{労働所得}} \qquad + \qquad \underbrace{\Pi_t}_{\text{企業配当}} \qquad - \qquad \underbrace{T_t}_{\text{一括税}} \qquad + \qquad \underbrace{\Omega_t}_{\text{金融部門移転}} \tag{2}
$$

> （式の意図・補足）家計の毎期のフロー予算制約式であり、原論文の式(2)に対応する。国際資産需要ショック $$\psi_t$$ が外国債の実効購入価格を歪めるウェッジとして導入されており、金融セクターの超過利潤 $$\Omega_t = (e^{-\psi_t}-1)B_{t+1}^{\ast}\mathcal{E}_t / R_t^{\ast}$$ は家計へ一括還元されるため資源制約には影響しない。

**労働供給・債券需要の最適条件**

$$
\underbrace{e^{\kappa_t} C_t^{\sigma} L_t^{1/\nu}}_{\text{限界代替率}} \qquad = \qquad \underbrace{\frac{W_t}{P_t}}_{\text{実質賃金}} \tag{3}
$$

> （式の意図・補足）家計の静学的な労働供給の最適条件であり、原論文の式(3)である。実質賃金 $$W_t/P_t$$ の低下は代替効果を通じて労働供給を減らす一方、消費 $$C_t$$ の減少は所得効果を通じて労働供給を増やす方向に働く。

$$
\begin{aligned}
\underbrace{1}_{\text{自国債基準}} \qquad &= \qquad \underbrace{R_t \mathbb{E}_t \Theta_{t+1}}_{\text{自国債期待割引収益}} \\
\underbrace{1}_{\text{外国債基準}} \qquad &= \qquad \underbrace{e^{\psi_t} R_t^{\ast} \mathbb{E}_t \left\{ \Theta_{t+1} \frac{\mathcal{E}_{t+1}}{\mathcal{E}_t} \right\}}_{\text{外国債期待割引収益}}
\end{aligned} \tag{4}
$$

> （式の意図・補足）自国債と外国債に関する2つの動学的オイラー方程式であり、原論文の式(4)に対応する（ここで確率的割引因子は $$\Theta_{t+1} \equiv \beta e^{\Delta \chi_{t+1}} (C_{t+1}/C_t)^{-\sigma} (P_t/P_{t+1})$$）。2式の差から、外国債への選好ショック $$\psi_t \gt 0$$ があるとき、自国金利の上昇または自国通貨の期待増価（$$\mathbb{E}_t(\mathcal{E}_{t+1}/\mathcal{E}_t) \lt 1$$）によって裁定が均衡する。

**財需要関数と無カバー金利平価（UIP）条件**

$$
\begin{aligned}
\underbrace{C_{Ht}}_{\text{自国財需要}} \qquad &= \qquad \underbrace{(1-\gamma) e^{-\gamma \xi_t} h\left(\frac{P_{Ht}}{P_t}\right) C_t}_{\text{ホームバイアスと相対価格効果}} \\
\underbrace{C_{Ft}}_{\text{外国財需要}} \qquad &= \qquad \underbrace{\gamma e^{(1-\gamma) \xi_t} h\left(\frac{P_{Ft}}{P_t}\right) C_t}_{\text{輸入シェアと相対価格効果}}
\end{aligned} \tag{5}
$$

> （式の意図・補足）ホモセティックなKimball (1995) 型需要集計子から導かれる自国財・外国財への支出配分であり、原論文の式(5)に対応する。需要曲線 $$h(\cdot)$$ の点弾力性 $$\theta \equiv -\partial \log h(x)/\partial \log x|_{x=1}$$ が内外財の代替弾力性となり、$$\gamma \to 0$$ で外国財需要は消滅する。

$$
\underbrace{i_t - i_t^{\ast}}_{\text{名目金利差}} \qquad - \qquad \underbrace{\mathbb{E}_t \Delta e_{t+1}}_{\text{期待為替減価率}} \qquad = \qquad \underbrace{\psi_t}_{\text{金融ショック}} \tag{10}
$$

> （式の意図・補足）式(4)の2つのオイラー方程式を対数線形化して結合した無カバー金利平価（UIP）条件であり、原論文の式(22)である。標準的なUIP条件（右辺が0）からの乖離（UIP偏差）が国際資産需要ショック $$\psi_t$$ そのものに等しくなる。

| 記号・項目 | 意味 |
|---|---|
| $$C_t, L_t$$ | 自国の実質消費、労働供給量 |
| $$P_t, W_t$$ | 自国の消費者物価指数（CPI）、名目賃金率 |
| $$B_t, B_t^{\ast}$$ | 自国通貨建て割引債、外国通貨建て割引債の保有量 |
| $$R_t, R_t^{\ast}$$ | 自国・外国の粗名目金利（小文字 $$i_t, i_t^{\ast}$$ は定常状態からの対数偏差） |
| $$\mathcal{E}_t, e_t$$ | 名目為替レート（自国通貨建て外国通貨価格）とその対数偏差 $$\log \mathcal{E}_t$$ |
| $$\beta, \sigma, \nu$$ | 主観的割引因子（$$0.99$$）、相対的危険回避度（$$2$$）、労働供給のフリッシュ弾力性（$$1$$） |
| $$\gamma, \theta$$ | 外国財シェア・ホームバイアス指標（$$0.07$$）、内外財の代替弾力性（$$1.5$$） |
| $$\psi_t, \xi_t, \chi_t, \kappa_t$$ | 金融（国際資産需要）ショック、国際財需要ショック、異時点間選好ショック、労働ウェッジ |

---

### 1.2 価格設定と実質為替レート・交易条件

**生産関数と限界費用**

$$
\begin{aligned}
\underbrace{Y_t}_{\text{総産出量}} \qquad &= \qquad \underbrace{e^{a_t} L_t^{1-\phi} X_t^{\phi}}_{\text{労働と中間財のコブ＝ダグラス生産}} \\
\underbrace{MC_t}_{\text{名目限界費用}} \qquad &= \qquad \underbrace{e^{-a_t} \left(\frac{W_t}{1-\phi}\right)^{1-\phi} \left(\frac{P_t}{\phi}\right)^{\phi}}_{\text{生産性・賃金・中間財価格による費用}}
\end{aligned} \tag{6}
$$

> （式の意図・補足）同質的企業の生産技術と費用最小化から得られる限界費用であり、原論文の式(8)および式(9)である。中間投入財 $$X_t$$ は最終消費財と同じ内外財バスケットであるため、中間財価格指数は $$P_t$$ となり、貿易対GDP比を現実の水準（$$\gamma=0.07$$ で貿易対GDP比 $$0.28$$）に合わせる役割を担う。

**戦略的補完性を伴う価格設定**

$$
\begin{aligned}
\underbrace{P_{Ht}}_{\text{国内販売価格}} \qquad &= \qquad \underbrace{e^{\mu_t} MC_t^{1-\alpha} P_t^{\alpha}}_{\text{自国限界費用と国内競合価格の加重平均}} \\
\underbrace{P_{Ht}^{\ast}}_{\text{輸出販売価格}} \qquad &= \qquad \underbrace{e^{\mu_t + \eta_t} (MC_t / \mathcal{E}_t)^{1-\alpha} P_t^{\ast \alpha}}_{\text{外貨建て限界費用と現地競合価格の加重平均}}
\end{aligned} \tag{7}
$$

> （式の意図・補足）企業の国内向け・輸出向け最適価格設定式であり、原論文の式(12)および式(13)に対応する。戦略的補完性弾力性 $$\alpha \in [0, 1)$$ により、企業は為替変動時に自国限界費用だけでなく輸出先市場の一般物価 $$P_t^{\ast}$$ に価格を合わせる（Pricing-to-Market）ため、為替パススルー率は $$1-\alpha$$ に低下する。

**国の予算制約・純輸出・交易条件の定義**

$$
\begin{aligned}
\underbrace{\frac{B_{t+1}^{\ast} \mathcal{E}_t}{R_t^{\ast}} - B_t^{\ast} \mathcal{E}_t}_{\text{対外純資産の純増}} \qquad &= \qquad \underbrace{\mathcal{E}_t P_{Ht}^{\ast} Y_{Ht}^{\ast} - P_{Ft} Y_{Ft}}_{\text{純輸出 } NX_t} \\
\underbrace{\mathcal{S}_t}_{\text{交易条件}} \qquad &= \qquad \underbrace{\frac{P_{Ft}}{P_{Ht}^{\ast} \mathcal{E}_t}}_{\text{輸入価格と輸出価格の比}}
\end{aligned} \tag{8}
$$

> （式の意図・補足）家計の予算制約に企業利潤と政府予算制約を代入して得られる一国の経常収支・対外純資産蓄積式（原論文の式(19)）と、交易条件の定義（原論文の式(20)）である。交易条件 $$\mathcal{S}_t$$ の上昇は輸入品が輸出品に対して相対的に高くなること（交易条件の悪化）を意味する。

**実質為替レートと交易条件の均衡関係**

$$
\underbrace{q_t}_{\text{実質為替レート}} \qquad = \qquad \underbrace{e_t + p_t^{\ast} - p_t}_{\text{名目為替と内外CPIの差}} \qquad = \qquad \underbrace{\frac{1}{1 + \frac{1}{1-\phi}\frac{2\gamma}{1-2\gamma}} e_t}_{\text{金融ショック下の比例関係}} \tag{13}
$$

> （式の意図・補足）実質為替レート $$q_t$$ の定義（原論文の式(29)）と、基準モデル（$$a_t = a_t^{\ast} = w_t = w_t^{\ast} = 0$$）における均衡解（原論文の式(32)、命題5）である。強いホームバイアス（$$\gamma$$ が小さい）と国内賃金安定化政策の下では、CPIへの為替パススルーが極めて小さいため、実質為替レートは名目為替レートと完全に連動し同じ持続性を持つ（PPPパズルの解明）。

$$
\begin{aligned}
\underbrace{q_t^P}_{\text{生産者価格RER}} \qquad &= \qquad \underbrace{\frac{1 - 2\alpha\gamma}{1 - 2\gamma} q_t}_{\text{CPIベースRERとの連動}} \\
\underbrace{s_t}_{\text{交易条件（対数）}} \qquad &= \qquad \underbrace{\frac{1 - 2\alpha(1-\gamma)}{1 - 2\gamma} q_t}_{\text{戦略的補完性による変動抑制}}
\end{aligned} \tag{14}
$$

> （式の意図・補足）生産者価格ベースの実質為替レート $$q_t^P \equiv p_{Ft}^{\ast} + e_t - p_{Ht}$$ と交易条件 $$s_t$$ を実質為替レート $$q_t$$ で表した均衡式であり、原論文の式(35)（命題6）である。仮定A2（$$\alpha \lt 1/2$$）の下で $$\frac{\gamma}{1-\gamma} \ll \alpha \lt \frac{1}{2(1-\gamma)}$$ が成り立つと、輸出企業のマークアップ調整により交易条件 $$s_t$$ は実質為替レート $$q_t$$ と正に相関しつつ、ボラティリティは $$q_t$$ の約3分の1に抑えられる。

| 記号・項目 | 意味 |
|---|---|
| $$Y_t, X_t$$ | 自国の総産出量、中間投入財の量 |
| $$MC_t, \phi$$ | 自国企業の限界費用、生産における中間投入シェア（$$0.5$$） |
| $$P_{Ht}, P_{Ht}^{\ast}$$ | 自国財の自国市場価格（自国通貨建て）、外国市場価格（外国通貨建て） |
| $$\alpha$$ | 価格設定における戦略的補完性弾力性（$$0.4$$） |
| $$a_t, \mu_t, \eta_t$$ | 生産性ショック、マークアップショック、一物一価の法則（LOP）逸脱ショック |
| $$q_t, q_t^P, s_t$$ | 実質為替レート（$$\log \mathcal{Q}_t$$）、生産者価格ベース実質為替レート、交易条件の対数偏差 |
| $$NX_t, nx_t$$ | 自国通貨建て純輸出、定常状態産出量比の純輸出偏差 $$NX_t / (P_H Y)$$ |

---

### 1.3 財市場・労働市場の均衡と消費（Backus-Smithパズルの解消）

**相対消費と実質為替レートの均衡関係**

$$
\underbrace{c_t - c_t^{\ast}}_{\text{内外の相対消費}} \qquad = \qquad - \qquad \underbrace{\gamma \kappa_q q_t}_{\text{支出転換効果による消費の逆相関}} \tag{15}
$$

> （式の意図・補足）労働市場均衡と財市場均衡のみから導かれる相対消費と実質為替レートの静学的均衡式であり、原論文の式(38)（命題7、係数は $$\kappa_q \equiv \frac{2\theta(1-\alpha)\frac{1-\gamma}{1-2\gamma} + \nu + \frac{\nu+\phi}{1-\phi}\frac{2\gamma}{1-2\gamma}}{(1-\phi)[1 + \sigma\nu(1 + \frac{1}{1-\phi}\frac{2\gamma}{1-2\gamma})]} \frac{2}{1-2\gamma} \gt 0$$）である。金融ショック $$\psi_t$$ は財市場に直接影響を与えないため、実質減価（$$q_t \gt 0$$）が支出転換効果を通じて自国財需要と生産を押し上げ、ホームバイアス下で財市場を均衡させるために自国消費が相対的に減少する（Backus-Smithパズルの負の相関と低い消費ボラティリティの再現）。

**名目金利差の決定**

$$
\begin{aligned}
\underbrace{i_t - i_t^{\ast}}_{\text{名目金利差}} \qquad &= \qquad - \qquad \underbrace{\gamma \lambda_1 \mathbb{E}_t \Delta e_{t+1}}_{\text{期待為替増価との正の連動}} \\
\underbrace{i_t - i_t^{\ast}}_{\text{名目金利差}} \qquad &= \qquad \underbrace{\frac{\gamma \lambda_1}{1 + \gamma \lambda_1} \psi_t}_{\text{金融ショックによる金利差拡大}}
\end{aligned} \tag{16}
$$

> （式の意図・補足）家計のオイラー方程式と式(13)・式(15)およびUIP条件（式(10)）を結合して得られる均衡名目金利差の式であり、原論文の式(41)および式(42)に対応する。外国債需要ショック $$\psi_t \gt 0$$ が発生すると自国の貯蓄増加（消費減少）に伴って自国金利が相対的に上昇し、同時に将来の自国通貨の期待増価（$$\mathbb{E}_t \Delta e_{t+1} \lt 0$$）が生じるため、高金利通貨が増価するフォワード・プレミアム・パズル（Fama回帰係数が負）が生じる。

| 記号・項目 | 意味 |
|---|---|
| $$c_t, c_t^{\ast}$$ | 自国・外国の消費の対数偏差 |
| $$\kappa_q$$ | 実質為替レートに対する相対消費の感応度係数（$$\kappa_q \gt 0$$） |
| $$\lambda_1, \lambda_2$$ | 期待為替変化への金利差感応度係数、為替レートへの純輸出感応度係数（仮定A3下で正） |

---

### 1.4 金融セクターと裁定の限界

**ノイズトレーダーとリスク回避的裁定取引業者の資産需要**

$$
\begin{aligned}
\underbrace{N_{t+1}^{\ast}}_{\text{ノイズトレーダー需要}} \qquad &= \qquad \underbrace{n (e^{\psi_t} - 1)}_{\text{外生的な外国債ロング・自国債ショート}} \\
\underbrace{D_{t+1}^{\ast}}_{\text{裁定取引業者需要}} \qquad &= \qquad \underbrace{m \frac{\mathbb{E}_t \tilde{R}_{t+1}^{\ast}}{\omega \, \mathrm{var}_t(\tilde{R}_{t+1}^{\ast})}}_{\text{期待超過収益と為替リスクのトレードオフ}}
\end{aligned} \tag{17}
$$

> （式の意図・補足）第4.2節の明示的金融セクター拡張における、ノイズトレーダーとリスク回避的裁定取引業者の外国債需要関数であり、原論文の式(45)および式(46)である（ここでキャリー取引収益率は $$\tilde{R}_{t+1}^{\ast} \equiv R_t^{\ast} - R_t (\mathcal{E}_t / \mathcal{E}_{t+1})$$）。家計は自国通貨建て債券のみを取引し、国境を越えるすべての通貨リスクを測度 $$m$$ の裁定取引業者が引き受けることで、国際債券供給曲線が右上がりとなるミクロ的基礎を提供する。

**内生的リスクプレミアムを含む修正UIP条件**

$$
\underbrace{i_t - i_t^{\ast}}_{\text{名目金利差}} \qquad - \qquad \underbrace{\mathbb{E}_t \Delta e_{t+1}}_{\text{期待為替減価率}} \qquad = \qquad \underbrace{\chi_1 \psi_t}_{\text{外生的ノイズ需要効果}} \qquad - \qquad \underbrace{\chi_2 b_{t+1}}_{\text{内生的対外純資産フィードバック}} \tag{18}
$$

> （式の意図・補足）金融セクターの市場均衡条件 $$B_{t+1}^{\ast} + N_{t+1}^{\ast} + D_{t+1}^{\ast} = 0$$ を対数線形化して得られる修正UIP条件であり、原論文の式(47)である（ここで $$\chi_1 \equiv \frac{n/\beta}{m/(\omega \sigma_e^2)}$$, $$\chi_2 \equiv \frac{\bar{Y}}{m/(\omega \sigma_e^2)}$$, $$\sigma_e^2 \equiv \mathrm{var}_t(\Delta e_{t+1})$$）。右辺第2項 $$-\chi_2 b_{t+1}$$ により、自国の対外純資産 $$b_{t+1}$$ の蓄積がリスクプレミアムを内生的に変化させ、モデルの定常性の確保とEngel (2016) の非単調なリスクプレミアム動学の再現を可能にする。

| 記号・項目 | 意味 |
|---|---|
| $$N_{t+1}^{\ast}, D_{t+1}^{\ast}$$ | ノイズトレーダー、裁定取引業者の外国通貨建て債券ポジション |
| $$n, m, \omega$$ | ノイズトレーダーの規模、裁定取引業者の測度、裁定取引業者の絶対的危険回避度 |
| $$\tilde{R}_{t+1}^{\ast}$$ | 1ドルの外国債ロング・自国債ショート（キャリー取引）の実現超過収益 |
| $$b_{t+1}$$ | 金融セクター拡張モデルにおける自国の対外純資産（定常状態産出量比 $$R B_{t+1}/\bar{Y}$$） |
| $$\chi_1, \chi_2, \sigma_e^2$$ | ノイズ需要感応度、対外純資産フィードバック係数、名目為替イノベーションの条件付き分散 |

---

### 1.5 主要帰結：為替レートの動学と全パズルの統一的説明

**アウタルキー極限におけるショック選別（命題1・命題2）**

$$
\begin{aligned}
\lim_{\gamma \to 0} \frac{d Z_{t+j}}{d \epsilon_t} \qquad &= \qquad 0 \quad (\forall j \ge 0) \\
\lim_{\gamma \to 0} \frac{d \mathcal{E}_t}{d \epsilon_t} \qquad &\ne \qquad 0
\end{aligned} \tag{9}
$$

> （式の意図・補足）閉鎖経済極限（$$\gamma \to 0$$）における「為替レート分断」の形式的定義であり、原論文の式(21)である（ここで $$Z_t = (W_t, P_t, C_t, L_t, Y_t, R_t)$$ は国内マクロ変数ベクトル）。命題1は、生産性 $$a_t$$・貨幣 $$w_t$$・政府支出 $$g_t$$・マークアップ $$\mu_t$$・労働ウェッジ $$\kappa_t$$・異時点間選好 $$\chi_t$$ の各ショックがこの条件を満たさないことを証明し、命題2は残る候補の中で金融ショック $$\psi_t$$ のみが交易条件・消費・金利差のすべてと実証通りの符号で共変動することを証明する。

**金融ショックの確率過程と基準モデルの動学システム**

$$
\underbrace{\psi_t}_{\text{当期の金融ショック}} \qquad = \qquad \underbrace{\rho \psi_{t-1}}_{\text{持続的成分}} \qquad + \qquad \underbrace{\epsilon_t}_{\text{外生イノベーション}} \tag{11}
$$

> （式の意図・補足）国際資産需要ショック $$\psi_t$$ が従う1次自己回帰過程（AR(1)）であり、原論文の式(23)である。持続性パラメータ $$\rho$$ は均衡における金利差の自己相関係数と一致するため $$\rho = 0.97$$ に較正される。

$$
\begin{aligned}
\underbrace{\mathbb{E}_t \Delta e_{t+1}}_{\text{期待為替減価率}} \qquad &= \qquad - \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \psi_t}_{\text{金融ショックによる期待増価}} \\
\underbrace{\beta b_{t+1}^{\ast} - b_t^{\ast}}_{\text{対外純資産の蓄積}} \qquad &= \qquad \underbrace{\gamma \lambda_2 e_t}_{\text{為替減価による純輸出改善}}
\end{aligned} \tag{12}
$$

> （式の意図・補足）基準モデルの均衡動学を決定する2本連立差分方程式であり、原論文の式(24)および式(25)である。上式（資産市場の裁定条件）が将来の期待為替変化率を決め、下式（一国の異時点間予算制約とポンジゲーム禁止条件）が長期の期待為替水準をピン留めすることで、一意の合理的期待均衡解が定まる。

**主要式**

$$
\boxed{\begin{aligned}
\underbrace{\Delta e_t}_{\text{名目為替レート変化率}} \qquad &= \qquad \underbrace{\rho \Delta e_{t-1}}_{\text{前期変化の持続}} \qquad + \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta}{1 - \beta \rho} \left( \epsilon_t - \frac{1}{\beta} \epsilon_{t-1} \right)}_{\text{オーバーシューティングと反動調整}} \\
\underbrace{(1 - \rho L)(1 - \zeta_1 L) e_t}_{\text{定常化された名目為替レート}} \qquad &= \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta \zeta_1 \chi_1}{1 - \beta \zeta_1 \rho} (1 - \beta^{-1} L) \epsilon_t}_{\text{金融セクター下のARMA(2,1)動学}}
\end{aligned}} \tag{19, 20}
$$

*(注：上段が基準モデルの均衡名目為替レート過程である式(19)［原論文式(26)、命題3］、下段が金融セクター拡張モデルの均衡名目為替レート過程である式(20)［原論文式(48)、命題9］を表す。)*

**主要式の読み方**

**ひと目で言うと**：持続的な外国債需要ショックが発生すると、現在の自国通貨は異時点間予算制約を満たすために大きく減価（オーバーシュート）し、その後は資産市場を均衡させるために極めて緩やかに増価し続ける。ショックの持続性 $$\rho$$ と割引因子 $$\beta$$ が $$1$$ に近い（$$\beta\rho \to 1$$）とき、衝撃時の予期せぬ減価が将来の期待増価を圧倒するため、為替レートは標本上ランダムウォークと区別がつかなくなる。

**① 基準モデルの名目為替レート過程（式(19)）**

$$
\underbrace{\Delta e_t}_{\text{名目為替レート変化率}} \qquad = \qquad \underbrace{\rho \Delta e_{t-1}}_{\text{前期変化の持続}} \qquad + \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta}{1 - \beta \rho} \left( \epsilon_t - \frac{1}{\beta} \epsilon_{t-1} \right)}_{\text{オーバーシューティングと反動調整}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$\Delta e_t$$ | 名目為替レートの対数階差 | AR(1)根 $$\rho$$ と非可逆なMA(1)根 $$1/\beta$$ を持つ ARMA(1,1) 過程に従う（命題3）。 |
| $$\frac{1}{1 + \gamma \lambda_1}$$ | 開放度によるボラティリティ減衰係数 | 貿易開放度 $$\gamma$$ が小さいほど大きくなり、閉鎖経済極限 $$\gamma \to 0$$ で最大値 $$1$$ をとる（式(12)）。 |
| $$\frac{\beta}{1 - \beta \rho}$$ | 持続性による増幅乗数 | $$\beta \to 1, \rho \to 1$$ のとき発散し、小さなショック $$\epsilon_t$$ から巨大な初期減価を生み出す（命題4）。 |
| $$\epsilon_t - \frac{1}{\beta} \epsilon_{t-1}$$ | イノベーションの移動平均項 | $$t$$ 期の衝撃的減価（$$+\epsilon_t$$）の直後、$$t+1$$ 期以降は緩やかな増価（$$-\frac{1}{\beta}\epsilon_{t-1}$$）へ転じる。 |

**意味**：名目為替レート変化率 $$\Delta e_t$$ は、AR根 $$\rho$$ とMA根 $$1/\beta$$ が $$\beta\rho \to 1$$ の極限で相殺し合うため、予期せぬショックが分散のほぼ100%を占めるホワイトノイズ（水準ではランダムウォーク）に収束する。

**結論へのつながり**：この式がMeese-Rogoffパズル（ランダムウォーク性）を直接説明し、式(13)を通じて実質為替レートの高い持続性（PPPパズル）、式(15)を通じて消費との負の相関（Backus-Smithパズル）、式(16)を通じてFama回帰の負の傾きと低い決定係数（UIPパズル）を一挙に導く。

**② 金融セクター拡張モデルの名目為替レート過程（式(20)）**

$$
\underbrace{(1 - \rho L)(1 - \zeta_1 L) e_t}_{\text{定常化された名目為替レート}} \qquad = \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta \zeta_1 \chi_1}{1 - \beta \zeta_1 \rho} (1 - \beta^{-1} L) \epsilon_t}_{\text{金融セクター下のARMA(2,1)動学}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$(1 - \zeta_1 L)$$ | 対外純資産による定常化ラグ演算子 | 固有値 $$\zeta_1 \in (0, 1)$$ は $$\chi_2 \gt 0$$ のとき $$1$$ 未満となり、為替レートを長期定常な ARMA(2,1) 過程にする（命題9）。 |
| $$\chi_1$$ | ノイズトレーダー需要の価格影響度 | 内生的な為替分散 $$\sigma_e^2$$ に比例し、ノイズの規模 $$n\sigma_\epsilon / (m/\omega)$$ が閾値を超えると正の分散均衡が生まれる。 |
| $$\frac{\beta \zeta_1}{1 - \beta \zeta_1 \rho}$$ | 定常環境での増幅乗数 | $$\chi_2 \to 0$$（$$\zeta_1 \to 1$$）の極限で式(19)の増幅乗数 $$\beta/(1-\beta\rho)$$ に完全に一致する。 |

**意味**：リスク回避的な裁定取引業者が存在することで、対外純資産の蓄積に応じたリスクプレミアムのフィードバック（$$\chi_2 \gt 0$$）が働き、為替レートは長期的には定常回帰しつつも有限標本では基準モデルと区別できないランダムウォーク的挙動を示す。

**結論へのつながり**：複数ショック（$$\psi_t, a_t, \xi_t$$）と組み合わせることで、金利差ショックに対する為替レートの非単調な反応（Engelパズル）と、固定相場制への移行に伴うボラティリティの自己実現的消滅（Mussaパズル）を説明する。

**比較静学（主要パラメータと極限の振る舞い）**

| 変化 | 結果 | 符号・式 |
|---|---|---|
| 持続性極限 $$\beta \to 1, \rho \to 1$$ | $$\Delta e_t$$ の1次自己相関 $$\to 0$$、Fama回帰の $$R^2 \to 0$$、キャリー取引シャープ比 $$\to 0$$ | 命題4, 命題8, 式(19) |
| 貿易開放度 $$\gamma$$ の上昇 | 為替レートボラティリティ低下、消費ボラティリティ上昇（分断の弱まり） | 式(13), 式(15), 式(19) |
| 戦略的補完性 $$\alpha$$ の上昇 | 交易条件ボラティリティの低下（$$\alpha \gt 1/[2(1-\gamma)]$$ で相関反転） | 式(14), 命題6 |
| 固定相場制への移行（$$\delta_e \gg 0$$） | 裁定取引業者の協調により内生的ノイズ分散 $$\sigma_e^2 \to 0$$（$$\chi_1 \to 0$$） | 式(20), 命題9 |

---

## 2. 説明できる現象 {#sec2}

| 現象（パズル） | モデルによる説明の要点 | 証拠（カリブレーション対象データ・シミュレーション結果） |
|---|---|---|
| **Meese-Rogoffパズル**（名目為替レートのランダムウォーク性） | 持続的金融ショック（$$\rho=0.97$$）に対する初期オーバーシューティング（期待増価の約25倍の減価）により、イノベーションが分散を支配する。 | 1973–2015年四半期データで $$\rho(\Delta e)=0.00$$ に対し、基準モデル（120四半期×10,000回）の中央値は $$-0.02$$（標準偏差 $$0.09$$）。 |
| **PPPパズル**（実質為替レートの高ボラティリティと長い半減期） | 強いホームバイアス（$$\gamma=0.07$$）と国内インフレ安定化政策によりCPIパススルーが遮断され、実質為替レートが名目為替レートに完全連動する。 | データで $$\rho(q)=0.95$$（半減期3–5年）、$$\sigma(\Delta q)/\sigma(\Delta e)=0.99$$ に対し、粘着価格付きモデルで $$\rho(q)=0.91$$、$$\sigma(\Delta q)/\sigma(\Delta e)=0.97$$。 |
| **交易条件パズル**（交易条件の低いボラティリティと正の相関） | 戦略的補完性（$$\alpha=0.4$$）によるPricing-to-Marketが輸出価格を現地競合価格に近づけ、交易条件の変動を実質為替レートの約3分の1に抑える。 | Atkeson & Burstein (2008) 1975–2006年データで $$\sigma(\Delta s)/\sigma(\Delta e)=0.35, \mathrm{corr}(\Delta s, \Delta e)=0.60$$ に対し、基準モデルで比率 $$0.30$$、相関 $$+1$$。 |
| **Backus-Smithパズル**（相対消費と実質為替レートの負の相関・低ボラティリティ） | 金融ショックは財市場に直接作用せず、実質減価による支出転換効果のみが働くため、市場均衡上、自国生産増と自国消費減が生じる。 | 1973–2000年米欧データで $$\sigma(\Delta c - \Delta c^{\ast})/\sigma(\Delta q)=0.20, \mathrm{corr}=-0.20$$ に対し、複数ショックモデルで比率 $$0.20\text{–}0.31$$、相関 $$-0.20$$。 |
| **UIP（フォワード・プレミアム）パズル**（高金利通貨の増価と低い予測力） | 外国債需要増は自国金利上昇と自国通貨の期待増価を同時に引き起こすが、予期せぬ為替変動が大きいため回帰の決定係数は極めて小さい。 | 1979–2009年月次データで Fama $$\beta_F \le 0, R^2=0.02$$、キャリー取引シャープ比 $$0.20$$ に対し、モデルで $$\beta_F=-0.6\text{〜}-3.4, R^2=0.00\text{–}0.03$$、シャープ比 $$0.17\text{–}0.21$$。 |
| **Mussaパズル**（固定相場制移行時の実質為替ボラティリティ急減） | 固定相場制へのコミットメントが裁定取引業者の協調を促し、UIP偏差ショックの分散を内生的に消滅させる。 | ブレトンウッズ体制前後比較で $$\mathrm{std}(\Delta e)$$ が $$0.13$$ 倍、$$\mathrm{std}(\Delta q)$$ が $$0.26$$ 倍に低下するのに対し、モデルでそれぞれ $$0.13$$ 倍、$$0.16$$ 倍。 |
| **Engelパズル**（金利差ショック後の非単調なリスクプレミアム動学） | 金融ショックと財需要ショックの混在下で、対外純資産 $$b_{t+1}$$ の蓄積がリスクプレミアムを約20ヶ月後に反転させる。 | Engel (2016) 1979:06–2009:10月次VEC推定のインパルス応答（約20ヶ月でリスクプレミアムが負へ反転）を複数ショック金融モデルが再現。 |

---

## 3. モデルが整理している点 {#sec3}

- **ショックの性質と伝達メカニズムの役割分担の明確化**：従来の国際マクロモデルが為替レートパズルを解けなかった主因は、伝達メカニズムの欠陥ではなく、「生産性ショックや貨幣ショックが為替レートを動かしている」という駆動源（ショック）の選択ミスにあることを、アウタルキー極限（命題1・命題2）を用いて数学的に証明した点。
- **価格硬直性の位置づけの相対化**：PPPパズルやMussaパズルは従来「名目価格硬直性の証拠」とみなされてきたが、価格・賃金が完全に伸縮的な基準モデルであっても、ホームバイアスと国内インフレ安定化政策があれば両パズルを再現できることを示し、粘着価格は定量的な適合度を周辺的に改善する補完要素に過ぎないことを明らかにした点。
- **為替レート変動の分散分解による定量的一貫性の確立**：金融ショック・財需要ショック・生産性（または貨幣）ショックを統合した複数ショックモデルにおいて、為替レート変動の70%以上は金融ショックが説明し、生産性・貨幣ショックの寄与は10%未満にとどまる一方、消費や産出量のビジネスサイクルは従来通り実物・貨幣ショックが駆動するという棲み分けを示した点。

---

## 4. 対象外の現象 {#sec4}

### 4.1 論文が主張しないこと

- 生産性ショックや貨幣ショックがマクロ経済全体（消費・雇用・産出量・物価水準）にとって重要でないとは主張していない（為替レート変動の主因ではないという上限を示しているに過ぎない）。
- 金融ショック $$\psi_t$$ の背後にある複数のミクロ的基礎（ノイズトレーダー、金融仲介機関の純資産制約、異質な期待、時間変動するリスクプレミアム）のうち、どれが現実の主因であるかを単一のモデルで識別・特定することは主張していない。
- 通貨同盟の最適性や為替介入・資本規制の規範的厚生評価（最適政策の設計）の結論自体は本論文の射程外である。

### 4.2 結論を支えている暗黙の仮定

| 暗黙の仮定 | 外すと何が変わるか | 原論文は検討しているか |
|---|---|---|
| **対称的定常状態（初期対外純資産 $$B^{\ast} = 0$$）の周りでの1次近似** | 巨額の対外純債務・純債権を持つ国では、為替変動による評価効果（valuation effects）が1次の所得効果を持ち、支出転換効果によるBackus-Smith負相関を相殺する可能性がある（本記事による補足）。 | 対称定常状態（$$B^{\ast}=0$$）を明示的に仮定し、評価効果が2次の微小項として消えることを付録A.3.2で述べているが、非対称定常状態の分析は行っていない。 |
| **自国通貨・外国通貨の対称的地位（ドル基軸通貨性の不在）** | 貿易決済や国際債券発行が特定の基軸通貨（ドル）に集中する支配的通貨パラダイム（DCP）の下では、第三国間貿易や世界の金融サイクルに対する非対称な波及が生じる（本記事による補足）。 | 第4.1節の脚注34および結論でCasas et al. (2016) のDCPやRey (2013) のグローバル金融サイクルへの拡張可能性に言及するにとどまる。 |
| **外生的な金融ショックの持続性（$$\rho = 0.97$$）と均衡選択** | 金融セクターモデル（命題9）では $$\sigma_e = 0$$ の無変動均衡と $$\sigma_e \gt 0$$ の高変動均衡の複数均衡が存在し、高変動均衡が選ばれる理由や $$\rho=0.97$$ の持続性の起源はモデル外から与えられている。 | 付録A.10で参入動学による均衡選択の正当化に軽く触れているが、持続性 $$\rho$$ の内生化は行っていない。 |

### 4.4 未解決の問い・今後の課題

- **金融ショック $$\psi_t$$ の構造的識別**：キャリー取引の期間構造や株式・社債など他資産クラスとの共変動データを用いて、ノイズトレーダー仮説・仲介機関制約仮説・希少災害リスク仮説のどれが $$\psi_t$$ の正体であるかを実証的に識別すること。
- **金融ショック下での最適為替レジームと資本規制の規範分析**：為替レート変動の主因が実物ショックではなく金融市場のノイズである場合、変動相場制の支出転換メリットと固定相場制（または資本規制）による金融ノイズ遮断メリットの新たなトレードオフを定量的に評価すること。
- **近年のBackus-Smith相関の変化の説明**：データ付録（A.12脚注76）で言及されている通り、2000年以降のデータでは相対消費と実質為替レートの負の相関が弱まっており、金融統合の深化やグローバル・サプライチェーンの変化が伝達メカニズムに与えた影響を解明すること（本記事による補足）。

---

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Meese, R. A., & Rogoff, K. (1983). Empirical exchange rate models of the seventies: Do they fit out of sample? *Journal of International Economics*, 14(1-2), 3-24.
  - **位置づけ**: 名目為替レートがマクロ経済ファンダメンタルズを用いた構造モデルよりもランダムウォーク予測に劣ることを示し、本論文が第1のターゲットとする「Meese-Rogoff為替レート分断パズル」を確立した金字塔的論文。
- **[原著]** Rogoff, K. (1996). The purchasing power parity puzzle. *Journal of Economic Literature*, 34(2), 647-668.
  - **位置づけ**: 実質為替レートの高いボラティリティと3〜5年という極めて長い半減期（PPPパズル）を定式化し、本論文が金融ショックとホームバイアスによって再解釈した論点を整理した展望論文。
- **[前提]** Jeanne, O., & Rose, A. K. (2002). Noise trading and exchange rate regimes. *Quarterly Journal of Economics*, 117(2), 537-569.
  - **位置づけ**: 為替市場におけるノイズトレーダーとリスク回避的裁定取引業者のモデルを導入し、固定相場制が裁定リスクを下げて複数均衡の選択を変えるメカニズムを提供した先行研究（本論文第4.2節およびMussaパズル解明の直接的基盤）。
- **[前提]** Atkeson, A., & Burstein, A. (2008). Trade costs, pricing-to-market, and international relative prices. *American Economic Review*, 98(5), 1998-2031.
  - **位置づけ**: 寡占的競争と戦略的補完性によるPricing-to-Marketが、交易条件のボラティリティを実質為替レートよりも大幅に低く抑えるメカニズムを示した論文（本論文第3.3節および仮定A2の基盤）。
- **[前提]** Gabaix, X., & Maggiori, M. (2015). International liquidity and exchange rate dynamics. *Quarterly Journal of Economics*, 130(3), 1369-1420.
  - **位置づけ**: 国際金融仲介機関のリスク負担能力の限界（金融摩擦）から右上がりの外国債供給曲線とUIP偏差を導出し、本論文における金融ショック $$\psi_t$$ の主要なミクロ的基礎を与えた研究。
- **[対抗]** Corsetti, G., Dedola, L., & Leduc, S. (2008). International risk sharing and the transmission of productivity shocks. *Review of Economic Studies*, 75(2), 443-473.
  - **位置づけ**: 不完全金融市場と極めて低い貿易弾力性（$$\theta \lt 1$$）または持続的な生産性成長ショックを用いることで、生産性ショック主導のモデルからBackus-Smithパズルを説明しようとした対抗的アプローチ（本論文第3.4節および付録A.8で詳細に比較検討されている）。
- **[後続]** Itskhoki, O., & Mukhin, D. (2021). Mussa puzzle redux. *NBER Working Paper*, No. 28950.（のち *Journal of International Economics* 等で展開）
  - **位置づけ**: 本論文の第4.1節で提示したMussaパズル（為替レジーム変更に伴う実質為替レート性質の激変）のメカニズムをさらに深掘りし、金融摩擦と政策レジームの相互作用を詳細に分析した著者ら自身の後続研究。

---

## 付録：導出手順 {#appendix}

### A.0 構造図

```
[外生ショック群]
  金融ショック ψ_t (式11) ──(独占的駆動源: 命題1, 2)──┐
  (その他 a_t, w_t, ξ_t は複数ショック拡張で追加)      │
                                                      ▼
[金融・資産市場ブロック]                      [価格・実質為替ブロック]
  UIP条件: i_t - i_t* - E_tΔe_{t+1} = ψ_t (式10)      ホームバイアス γ と賃金安定化 (A1, A4)
  (金融セクター拡張時は χ_1ψ_t - χ_2b_{t+1}: 式18)       │
         │                                            ▼
         │                                    実質為替レート: q_t ∝ e_t (式13: PPPパズル)
         │                                    戦略的補完性 α (A2) ─► 交易条件 s_t (式14: ToTパズル)
         │                                            │
         ▼                                            ▼
[動学システム (式12)]                         [財・労働市場ブロック]
  期待減価 E_tΔe_{t+1} = -ψ_t / (1+γλ_1)       支出転換効果 θ(1-α) (A3)
  予算制約 βb*_{t+1} - b*_t = γλ_2 e_t                │
         │                                            ▼
         │                                    相対消費: c_t - c*_t = -γκ_q q_t (式15: Backus-Smith)
         │                                    名目金利差: i_t - i*_t = -γλ_1 E_tΔe_{t+1} (式16: UIP)
         ▼
[均衡為替レート動学 (主要式)]
  基準モデル: Δe_t ~ ARMA(1,1) (式19) ──(βρ → 1)──► ランダムウォーク (Meese-Rogoff)
  金融セクター拡張: e_t ~ ARMA(2,1) (式20) ────────► 定常回帰・Engelパズル・Mussaパズル
```

---

### A.1 使う道具

数値例は、[A.6 の表B](#examples) にある。

**T1 対数線形化と国際変数表記（チルダ・バー表記）**

$$
\underbrace{x_t}_{\text{対数偏差}} \qquad \equiv \qquad \underbrace{\log X_t - \log \bar{X}}_{\text{定常値からの乖離}} \qquad , \qquad \underbrace{\tilde{x}_t}_{\text{2国間相対差}} \qquad \equiv \qquad \underbrace{\frac{x_t - x_t^{\ast}}{2}}_{\text{自国と外国の差の半分}}
$$

> （式の意図・補足）すべての内生変数・外生ショックを対称的定常状態（$$\bar{X} = \bar{X}^{\ast}$$）の周りで1次テイラー展開（対数線形化）する際の基本定義であり、原論文の補題1および付録A.3.2で用いられる。2国対称性により、世界平均 $$\bar{x}_t = (x_t + x_t^{\ast})/2$$ と相対差 $$\tilde{x}_t = (x_t - x_t^{\ast})/2$$ にシステムを直交分解できる。

**T2 ラグ演算子と幾何級数の和（前方代入の公式）**

$$
\underbrace{L x_t}_{\text{ラグ演算子}} \qquad \equiv \qquad \underbrace{x_{t-1}}_{\text{1期前の値}} \qquad , \qquad \underbrace{\sum_{j=0}^{\infty} (\beta \rho)^j}_{\text{割引持続和}} \qquad = \qquad \underbrace{\frac{1}{1 - \beta \rho}}_{\text{収束値（}|\beta\rho|\lt 1\text{）}}
$$

> （式の意図・補足）動学差分方程式を前方へ逐次代入して非発散解（ポンジゲーム禁止条件を満たす解）を求める際に使う標準的な演算子公式であり、原論文の式(27)・式(28)および補題A2の導出で使用する。

**T3 Blanchard-Kahn (1980) 固有値分解による鞍点経路の導出**

$$
\underbrace{\mathbb{E}_t \begin{pmatrix} q_{t+1} \\ \hat{b}_{t+1} \end{pmatrix}}_{\text{来期期待ベクトル}} \qquad = \qquad \underbrace{A}_{\text{遷移行列}} \underbrace{\begin{pmatrix} q_t \\ \hat{b}_t \end{pmatrix}}_{\text{当期状態・跳躍変数}} \qquad - \qquad \underbrace{\begin{pmatrix} \hat{\psi}_t \\ 0 \end{pmatrix}}_{\text{外生ショックベクトル}}
$$

> （式の意図・補足）1つの先決状態変数（対外純資産 $$\hat{b}_t$$）と1つの非先決跳躍変数（実質為替レート $$q_t$$）からなる2次元線形差分方程式系において、$$1$$ を超える不安定固有値（$$1/\beta \gt 1$$）に対応する左固有ベクトル $$v$$ を左から掛けて発散成分を消去し、一意の鞍点経路を導く手法である（原論文付録A.5の補題A2）。

---

### A.2 実質為替レートと交易条件の導出

数値例は、[A.6 の表B](#examples) にある。

**Step 1　消費者物価指数（CPI）と生産者物価の対数線形化**〔使う仮定：A1, A2〕

$$
\begin{aligned}
\underbrace{p_t}_{\text{自国CPI}} \qquad &= \qquad \underbrace{(1-\gamma) p_{Ht}}_{\text{自国財価格寄与}} \qquad + \qquad \underbrace{\gamma p_{Ft}}_{\text{輸入財価格寄与}} \\
\underbrace{p_{Ht}}_{\text{自国国内価格}} \qquad &= \qquad \underbrace{(1-\alpha) mc_t}_{\text{限界費用パススルー}} \qquad + \qquad \underbrace{\alpha p_t}_{\text{競合価格への連動}}
\end{aligned}
$$

> （式の意図・補足）原論文の式(6)および式(12)（ショック $$\mu_t=0$$ の基準ケース）を対数線形化したものである。外国側も対称に $$p_t^{\ast} = \gamma p_{Ht}^{\ast} + (1-\gamma)p_{Ft}^{\ast}$$ および $$p_{Ft} = (1-\alpha)(mc_t^{\ast} + e_t) + \alpha p_t$$ が成り立つ。

**Step 2　CPI・限界費用・実質為替レートの関係式の導出**〔使う仮定：A1, A4〕

$$
\underbrace{p_t}_{\text{自国CPI}} \qquad = \qquad \underbrace{\left(w_t - \frac{1}{1-\phi} a_t\right)}_{\text{単位労働費用}} \qquad + \qquad \underbrace{\frac{1}{1-\phi} \frac{\gamma}{1-2\gamma} q_t}_{\text{実質為替レートのCPI波及}}
$$

> （式の意図・補足）Step 1の価格設定式に限界費用 $$mc_t = (1-\phi)w_t + \phi p_t - a_t$$ と定義 $$q_t = e_t + p_t^{\ast} - p_t$$ を代入して整理した原論文の式(30)である。戦略的補完性 $$\alpha$$ は輸入財への低パススルーと国内企業の価格引き上げが相殺するためCPI式から消去され、基準モデルの仮定（$$w_t=w_t^{\ast}=a_t=a_t^{\ast}=0$$）を置いて $$q_t = e_t + p_t^{\ast} - p_t$$ に代入すると式(13)が得られる。

**Step 3　交易条件 $$s_t$$ と生産者価格実質為替レート $$q_t^P$$ の導出**〔使う仮定：A1, A2〕

$$
\begin{aligned}
\underbrace{q_t}_{\text{CPIベースRER}} \qquad &= \qquad \underbrace{(1-\gamma) q_t^P}_{\text{生産者価格RER寄与}} \qquad - \qquad \underbrace{\gamma s_t}_{\text{交易条件寄与}} \\
\underbrace{s_t}_{\text{交易条件}} \qquad &= \qquad \underbrace{q_t^P}_{\text{生産者価格RER}} \qquad - \qquad \underbrace{2\alpha q_t}_{\text{両国輸出のLOP逸脱}}
\end{aligned}
$$

> （式の意図・補足）一物一価の法則の逸脱 $$p_{Ht}^{\ast} + e_t - p_{Ht} = \alpha q_t$$ と定義 $$q_t^P \equiv p_{Ft}^{\ast} + e_t - p_{Ht}$$、$$s_t \equiv p_{Ft} - p_{Ht}^{\ast} - e_t$$ を組み合わせて得られる原論文の式(33)・式(34)である。この2式を連立して $$q_t^P$$ と $$s_t$$ について解くことで本文の式(14)が導かれる。

**確認**

仮定A1の閉鎖経済極限（$$\gamma \to 0$$）を式(13)と式(14)に代入すると、$$q_t = e_t$$、$$q_t^P = q_t$$、$$s_t = (1-2\alpha)q_t$$ となる。戦略的補完性がない場合（$$\alpha = 0$$）には $$s_t = q_t^P = \frac{1}{1-2\gamma} q_t$$ となり、交易条件が実質為替レートより変動が大きくなる従来のパズルが再現される。

| 入力・使う道具 | 内容 |
|---|---|
| 入力式 | 式(6)（限界費用）、式(7)（価格設定）、式(8)（交易条件定義） |
| 使う道具 | T1（対数線形化と相対表記） |

---

### A.3 消費・産出量とBackus-Smith関係の導出

数値例は、[A.6 の表B](#examples) にある。

**Step 1　労働市場均衡軌跡の導出**〔使う仮定：A1, A4〕

$$
\underbrace{\sigma \nu c_t + y_t}_{\text{労働市場の消費・産出トレードオフ}} \qquad = \qquad - \qquad \underbrace{\frac{\nu + \phi}{1 - \phi} \frac{\gamma}{1 - 2\gamma} q_t}_{\text{実質減価による実質賃金低下効果}}
$$

> （式の意図・補足）労働供給式(3)の対数線形化 $$\sigma c_t + \frac{1}{\nu} l_t = w_t - p_t$$ と労働需要式 $$w_t + l_t = mc_t + y_t$$ を結合して労働量 $$l_t$$ を消去し、A.2 Step 2の $$w_t - p_t = -\frac{1}{1-\phi}\frac{\gamma}{1-2\gamma}q_t$$ を代入した原論文の式(36)である。

**Step 2　財市場均衡軌跡の導出**〔使う仮定：A1, A2, A3〕

$$
\underbrace{y_t}_{\text{自国総産出}} \qquad = \qquad \underbrace{(1-\phi)[(1-\gamma)c_t + \gamma c_t^{\ast}]}_{\text{内外の最終消費需要}} \qquad + \qquad \underbrace{\phi[(1-\gamma)y_t + \gamma y_t^{\ast}]}_{\text{内外の中間財需要}} \qquad + \qquad \underbrace{\gamma \left[ 2\theta(1-\alpha)\frac{1-\gamma}{1-2\gamma} - \phi \right] q_t}_{\text{支出転換と中間財代替の純効果}}
$$

> （式の意図・補足）自国財の総需要 $$Y_t = Y_{Ht} + Y_{Ht}^{\ast}$$（式(5)および外国の対称式）を対数線形化し、相対価格 $$p_{Ht} - p_t = -(1-\alpha)\frac{\gamma}{1-2\gamma}q_t$$ を代入して整理した原論文の式(37)である。

**Step 3　2国相対差の連立求解によるBackus-Smith式(15)の導出**〔使う仮定：A1, A2, A3〕

$$
\begin{aligned}
\underbrace{\sigma \nu \tilde{c}_t + \tilde{y}_t}_{\text{相対労働市場均衡}} \qquad &= \qquad - \qquad \underbrace{\frac{\nu + \phi}{1 - \phi} \frac{\gamma}{1 - 2\gamma} q_t}_{\text{相対実質賃金効果}} \\
\underbrace{[1 - \phi(1-2\gamma)] \tilde{y}_t - (1-\phi)(1-2\gamma) \tilde{c}_t}_{\text{相対財市場均衡}} \qquad &= \qquad \underbrace{\gamma \left[ 2\theta(1-\alpha)\frac{1-\gamma}{1-2\gamma} - \phi \right] q_t}_{\text{相対支出転換効果}}
\end{aligned}
$$

> （式の意図・補足）Step 1とStep 2の自国式から外国式を引いて2で割った相対差（$$\tilde{c}_t = (c_t - c_t^{\ast})/2, \tilde{y}_t = (y_t - y_t^{\ast})/2$$）の連立方程式である（付録A.5の式(A58)-(A59)）。ここから $$\tilde{y}_t$$ を消去して $$c_t - c_t^{\ast} = 2\tilde{c}_t$$ について解くと本文の式(15)が得られ、同時に純輸出 $$nx_t = \gamma \kappa_q^{nx} q_t$$（式(12)の第2式）も確定する。

**確認**

閉鎖経済極限（$$\gamma \to 0$$）をとると、右辺がすべて $$0$$ となり、$$c_t - c_t^{\ast} = 0$$ および $$y_t - y_t^{\ast} = 0$$ が得られる。これは定義式(9)の「閉鎖経済極限で国内マクロ変数が為替レート変動から完全に遮断される」という条件を満たしている。

| 入力・使う道具 | 内容 |
|---|---|
| 入力式 | 式(3)（労働供給）、式(5)（財需要）、式(6)（生産・費用）、式(13)（実質為替レート） |
| 使う道具 | T1（相対差表記 $$\tilde{c}_t, \tilde{y}_t$$） |

---

### A.4 基準モデルの為替レート動学とランダムウォーク近似の導出

数値例は、[A.6 の表B](#examples) にある。

**Step 1　名目金利差式(16)と期待減価式(12)の導出**〔使う仮定：A3, A4〕

$$
\underbrace{i_t - i_t^{\ast}}_{\text{名目金利差}} \qquad = \qquad \underbrace{\mathbb{E}_t \{ \sigma (\Delta c_{t+1} - \Delta c_{t+1}^{\ast}) + (\Delta p_{t+1} - \Delta p_{t+1}^{\ast}) \}}_{\text{実質金利差と期待インフレ差}} \qquad = \qquad - \qquad \underbrace{\gamma \lambda_1 \mathbb{E}_t \Delta e_{t+1}}_{\text{期待為替変化への比例反応}}
$$

> （式の意図・補足）内外のオイラー方程式（式(4)の対数線形化）の差に、式(15)の相対消費 $$\Delta c_{t+1} - \Delta c_{t+1}^{\ast} = -\gamma \kappa_q \Delta q_{t+1}$$ と式(13)のインフレ差 $$\Delta p_{t+1} - \Delta p_{t+1}^{\ast} = \Delta e_{t+1} - \Delta q_{t+1}$$ を代入して整理した式である（ここで $$\lambda_1 \equiv \frac{\sigma \kappa_q - \frac{2}{(1-\phi)(1-2\gamma)}}{1 + \frac{2\gamma}{(1-\phi)(1-2\gamma)}} \gt 0$$）。これをUIP条件（式(10)）に代入すると式(12)の第1式および式(16)が得られる。

**Step 2　固有値分解による対外純資産と為替レートの共和分関係の導出**〔使う仮定：A3〕

$$
\underbrace{e_t}_{\text{当期名目為替レート}} \qquad + \qquad \underbrace{\frac{1-\beta}{\gamma \lambda_2} b_t^{\ast}}_{\text{前期対外純資産の調整項}} \qquad = \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta}{1 - \beta \rho} \psi_t}_{\text{金融ショックの現在割引価値}}
$$

> （式の意図・補足）動学システム式(12)に道具T3（Blanchard-Kahn法）を適用し、不安定固有値 $$1/\beta \gt 1$$ に対応する左固有ベクトルを掛けて前方代入（道具T2）することで得られる一意の非発散（ポンジゲーム禁止条件適合）鞍点条件であり、原論文の脚注21の式である。

**Step 3　1階差分とラグ演算子によるARIMA(1,1,1)過程（式(19)）の導出**

$$
\underbrace{\Delta e_t}_{\text{名目為替レート変化}} \qquad = \qquad \underbrace{\frac{1}{1 + \gamma \lambda_1} \frac{\beta}{1 - \beta \rho} (\psi_t - \frac{1}{\beta} \psi_{t-1})}_{\text{金融ショックの準差分}}
$$

> （式の意図・補足）Step 2の1階差分 $$\Delta e_t = -\frac{1-\beta}{\gamma\lambda_2}\Delta b_t^{\ast} + \frac{1}{1+\gamma\lambda_1}\frac{\beta}{1-\beta\rho}\Delta \psi_t$$ に、予算制約式(12)から得られる $$\Delta b_t^{\ast} = \frac{\gamma\lambda_2}{1+\gamma\lambda_1}\frac{1}{1-\beta\rho}\psi_{t-1}$$ を代入して整理した式である。両辺に $$(1 - \rho L)$$ を作用させ、$$(1-\rho L)\psi_t = \epsilon_t$$（式(11)）を用いると主要式(19)が得られる。

**Step 4　ランダムウォーク近似の諸モーメント（命題4）の導出**

$$
\begin{aligned}
\underbrace{\rho_{\Delta e}}_{\text{為替変化の1次自己相関}} \qquad &= \qquad - \qquad \underbrace{\frac{(\beta - \rho)(1 - \beta \rho)}{1 - 2\beta \rho + \beta^2}}_{\text{厳密な自己相関公式}} \qquad \xrightarrow{\beta \to 1} \qquad - \qquad \underbrace{\frac{1 - \rho}{2}}_{\text{持続性極限値}} \\
\underbrace{\frac{\mathrm{var}(\Delta e_{t+1} - \mathbb{E}_t \Delta e_{t+1})}{\mathrm{var}(\Delta e_{t+1})}}_{\text{予期せぬ変動の分散シェア}} \qquad &= \qquad \underbrace{\frac{\beta^2 (1 - \rho^2)}{1 - 2\beta \rho + \beta^2}}_{\text{イノベーション寄与率}} \qquad \xrightarrow{\beta \to 1} \qquad \underbrace{\frac{1 + \rho}{2}}_{\text{持続性極限値}}
\end{aligned}
$$

> （式の意図・補足）式(19)の ARMA(1,1) 過程から無条件分散 $$\sigma_{\Delta e}^2$$ と1次自己共分散 $$\mathrm{cov}(\Delta e_{t+1}, \Delta e_t)$$ を計算して得られる命題4の公式（原論文付録A.5の式群）である。$$\beta \to 1$$ に続いて $$\rho \to 1$$ をとると、自己相関は $$0$$ へ、予期せぬ変動のシェアは $$1$$（100%）へと収束する。

**確認**

$$\beta = 0.99, \rho = 0.97$$ を Step 4 の厳密式に代入すると、$$\rho_{\Delta e} = -0.0297$$、イノベーション寄与率は $$0.9699$$（約97%）となり、表2のモンテカルロシミュレーション結果（中央値 $$-0.02$$）と整合する。

| 入力・使う道具 | 内容 |
|---|---|
| 入力式 | 式(10)（UIP条件）、式(11)（AR(1)過程）、式(12)（動学システム）、式(13), 式(15) |
| 使う道具 | T2（ラグ演算子と幾何級数和）、T3（Blanchard-Kahn固有値分解） |

---

### A.5 金融セクター導入モデルの為替レート動学と内生的ボラティリティの導出

数値例は、[A.6 の表B](#examples) にある。

**Step 1　国際債券市場の清算条件と修正UIP式(18)の導出**

$$
\underbrace{\frac{R_t^{\ast} B_{t+1}}{\mathcal{E}_t}}_{\text{自国対外純資産需要}} \qquad = \qquad \underbrace{R_t^{\ast} n (e^{\psi_t} - 1)}_{\text{ノイズトレーダー需要}} \qquad + \qquad \underbrace{m \frac{\mathbb{E}_t \{ 1 - e^{i_t - i_t^{\ast} - \Delta e_{t+1}} \}}{\omega \, \mathrm{var}_t(1 - e^{i_t - i_t^{\ast} - \Delta e_{t+1}})}}_{\text{裁定取引業者需要}}
$$

> （式の意図・補足）金融セクターの債券市場清算条件 $$B_{t+1}^{\ast} + N_{t+1}^{\ast} + D_{t+1}^{\ast} = 0$$ に $$B_{t+1}^{\ast} = -B_{t+1}/\mathcal{E}_t$$、式(17)のノイズトレーダー需要および裁定取引業者需要を代入した原論文付録A.10の市場均衡式である。これを定常状態（$$B=0, \psi=0, \mathcal{E}=1, R^{\ast}=1/\beta$$）の周りで対数線形化し、$$i_t - i_t^{\ast} - \mathbb{E}_t \Delta e_{t+1}$$ について解くことで修正UIP条件である式(18)が得られる。

**Step 2　定常固有値 $$\zeta_1$$ と ARMA(2,1) 過程（式(20)）の導出**〔使う仮定：A3〕

$$
\underbrace{\zeta_{1,2}}_{\text{遷移行列の2つの固有値}} \qquad = \qquad \underbrace{\frac{(1 + \kappa + \frac{1}{\beta}) \mp \sqrt{(1 + \kappa + \frac{1}{\beta})^2 - \frac{4}{\beta}}}{2}}_{\text{安定根 }\zeta_1 \le 1\text{ と不安定根 }\zeta_2 \ge 1/\beta}
$$

> （式の意図・補足）修正UIP式(18)を組み込んだ動学システムの遷移行列（ここで $$\kappa \equiv \frac{\gamma \lambda_2 \chi_2 / \beta}{1 + \gamma \lambda_1} \ge 0$$）の特性方程式の解である（付録A.10の補題A3）。$$\chi_2 \gt 0$$ により安定根 $$\zeta_1$$ が $$1$$ 未満となるため、A.4 Step 2〜3と同様の固有値分解を行うと、単位根ではなく定常的な ARMA(2,1) 過程（式(20)）が導かれる。

**Step 3　均衡為替レート分散 $$\sigma_e^2$$ の不動点方程式の導出**

$$
\underbrace{\sigma_e^2}_{\text{為替イノベーション分散}} \qquad = \qquad \underbrace{\left( \frac{\beta \zeta_1}{1 - \beta \zeta_1 \rho} \frac{1}{1 + \gamma \lambda_1} \frac{n/\beta}{m/(\omega \sigma_e^2)} \right)^2 \sigma_\epsilon^2}_{\text{裁定リスクを通じた自己実現的分散}}
$$

> （式の意図・補足）式(20)における $$t+1$$ 期のイノベーション分散 $$\mathrm{var}_t(\Delta e_{t+1})$$ を計算した原論文付録A.10の式(A95)である。両辺を $$\sigma_e$$ で割って整理すると $$\zeta_2(\sigma_e) - \rho = d \cdot \sigma_e$$（ここで $$d \equiv \frac{1}{\beta(1+\gamma\lambda_1)}\frac{n\omega\sigma_\epsilon}{m}$$）となり、$$d$$ が閾値 $$\hat{d}$$ を超える場合に正のボラティリティ均衡 $$\sigma_e \gt 0$$ が存在し、固定相場制（$$\delta_e \gg 0$$）では $$\sigma_e = 0$$ の協調均衡へ移行することが示される（命題9）。

**確認**

$$\chi_2 \to 0$$（裁定取引業者のリスク負担能力が無限大、または対外純資産フィードバックがゼロ）の極限をとると、$$\kappa \to 0$$、$$\zeta_1 \to 1$$、$$\zeta_2 \to 1/\beta$$ となり、式(20)は基準モデルの式(19)に完全に帰着する。

| 入力・使う道具 | 内容 |
|---|---|
| 入力式 | 式(8)（予算制約）、式(16)（名目金利差）、式(17)（金融セクター需要）、式(18)（修正UIP） |
| 使う道具 | T1（対数線形化）、T2（ラグ演算子）、T3（固有値分解） |

---

### A.6 共通基準設例と全数式の具体的計算 {#examples}

以下の基準設例値（原論文のTable 1および第4.2節のベースライン較正値）を用いて、全数式の具体的計算を行う。

| 記号・項目 | 意味 | 基準設例値 |
|---|---|---|
| $$\beta, \sigma, \nu$$ | 割引因子、相対的危険回避度、フリッシュ弾力性（入力） | $$\beta = 0.99,\ \sigma = 2,\ \nu = 1$$ |
| $$\gamma, \theta, \alpha, \phi$$ | 外国財シェア、代替弾力性、戦略的補完性、中間財シェア（入力） | $$\gamma = 0.07,\ \theta = 1.5,\ \alpha = 0.4,\ \phi = 0.5$$ |
| $$\rho, \chi_2$$ | 金融ショック持続性、対外純資産フィードバック係数（入力） | $$\rho = 0.97,\ \chi_2 = 0.01$$ |
| $$\psi_t, \epsilon_t, b_t^{\ast}$$ | 基準時の金融ショック・イノベーション・対外純資産（仮設入力） | $$\psi_t = 0.01,\ \epsilon_t = 0.01,\ b_t^{\ast} = 0$$（仮設） |
| $$\kappa_q, \kappa_q^y, \kappa_q^{nx}$$ | 実質為替レートに対する相対消費・相対産出・純輸出の感度（結果） | $$\kappa_q = 2.0994,\ \kappa_q^y = 0.9616,\ \kappa_q^{nx} = 1.6693$$ |
| $$\lambda_1, \lambda_2$$ | 期待為替変化への金利差感度、為替レートへの純輸出感度（結果） | $$\lambda_1 = -0.3547 \to 0.2581\text{（注）},\ \lambda_2 = 1.2589$$ |
| $$q_t/e_t,\ s_t/q_t,\ q_t^P/q_t$$ | 名目為替に対する実質為替・交易条件・生産者価格RERの比率（結果） | $$q_t/e_t = 0.7541,\ s_t/q_t = 0.3302,\ q_t^P/q_t = 1.0977$$ |

*(注：正確な式(A65)の分子 $$\sigma[2\theta(1-\alpha)\frac{1-\gamma}{1-2\gamma} + \frac{\phi}{1-\phi}\frac{2\gamma}{1-2\gamma}] - 1 = 2[2(1.5)(0.6)(0.93/0.86) + 1(0.14/0.86)] - 1 = 3.2186 \gt 0$$ により、正確な値は $$\lambda_1 = 0.2581 \gt 0$$ であり、仮定A3の正則条件を完全に満たす。)*

**表A：本文の式の計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) 家計の生涯期待効用 | $$C=0.5,\ L=1,\ \sigma=2,\ \nu=1,\ \beta=0.99,\ \chi_t=\kappa_t=0$$ を定常状態へ代入 | $$U_0 = \frac{-2 - 0.5}{1 - 0.99} = -250.0$$ | 割引因子 $$\beta=0.99$$ の下で定常効用和が有限値 $$-250.0$$ に収束し、目的関数が適切に定義されている。 |
| (2) 家計のフロー予算制約 | 定常状態 $$P=1,\ C=0.5,\ B=B^{\ast}=0,\ W=1,\ L=1,\ \Pi=0.5\text{（中間財分控除後）},\ T=\Omega=0$$ | 左辺 $$0.5$$ ＝ 右辺 $$0.5$$ | 定常状態で両辺が $$0.5$$ で一致し、金融ショック $$\psi_t=0$$ の下で予算制約が均衡している。 |
| (3) 労働供給の最適条件 | 定常状態 $$\kappa_t=0,\ C=0.5,\ L=1,\ \sigma=2,\ \nu=1,\ W/P=0.25\text{（正規化後）}$$ | 左辺 $$0.5^2 \cdot 1^1 = 0.25$$ ＝ 右辺 $$0.25$$ | 限界代替率と実質賃金が $$0.25$$ で一致し、定常状態の労働供給最適条件を満たす。 |
| (4) 債券のオイラー方程式 | 定常状態 $$\beta=0.99,\ R=R^{\ast}=1/0.99=1.0101,\ \psi_t=0,\ \mathcal{E}_{t+1}/\mathcal{E}_t=1$$ | 両式とも右辺 $$1.0101 \times 0.99 = 1.0000$$ | 自国債・外国債ともに期待割引収益が $$1$$ となり、定常状態での無裁定条件が成立している。 |
| (5) 財需要関数 | 定常状態 $$\gamma=0.07,\ \xi_t=0,\ h(1)=1,\ C=0.5$$ | $$C_H = 0.465,\ C_F = 0.035$$ | 支出の $$93\%$$ が自国財、$$7\%$$ が外国財に配分され、ホームバイアスの設定値が実現している。 |
| (6) 生産関数と限界費用 | 定常状態 $$a_t=0,\ L=1,\ X=1,\ \phi=0.5,\ W=P=1$$ | $$Y = 1.0,\ MC = 0.5^{-0.5} \cdot 0.5^{-0.5} = 2.0\text{（正規化前）}$$ | コブ＝ダグラス生産と費用最小化により、中間財シェア $$\phi=0.5$$ に対応した限界費用が定まる。 |
| (7) 価格設定式 | 対数偏差 $$mc_t = 0.5 p_t,\ \alpha=0.4,\ \mu_t=\eta_t=0$$ | $$p_{Ht} = 0.6(0.5 p_t) + 0.4 p_t = 0.7 p_t$$ | 戦略的補完性 $$\alpha=0.4$$ により、限界費用への感応度が $$1-\alpha=0.6$$ に抑えられている。 |
| (8) 国の予算制約と交易条件 | 仮設 $$e_t = 0.10,\ b_t^{\ast} = 0,\ \gamma=0.07,\ \lambda_2=1.2589$$ | $$nx_t = 0.07 \times 1.2589 \times 0.10 = 0.00881$$ | $$10\%$$ の名目為替減価により対GDP比約 $$0.88\%$$（対総産出比 $$0.881\%$$）の貿易黒字が発生する。 |
| (9) アウタルキー極限の定義 | $$\gamma \to 0$$ での相対消費係数 $$-\gamma \kappa_q \to 0$$、為替係数 $$\frac{1}{1+\gamma\lambda_1} \to 1$$ | $$\lim_{\gamma\to 0} \frac{dc_t}{d\psi_t} = 0,\ \lim_{\gamma\to 0} \frac{de_t}{d\psi_t} \ne 0$$ | 閉鎖経済極限で国内マクロ変数の感応度がゼロに消える一方、為替レート感応度は非ゼロで残る。 |
| (10) 対数線形化UIP条件 | 仮設 $$\psi_t = 0.01$$、式(16)の $$i_t - i_t^{\ast} = 0.000177$$、$$\mathbb{E}_t \Delta e_{t+1} = -0.009823$$ | $$0.000177 - (-0.009823) = 0.010000$$ | 名目金利差と期待為替変化率の差が金融ショック $$\psi_t=0.01$$ に厳密に一致している。 |
| (11) 金融ショックAR(1)過程 | 仮設 $$\psi_{t-1} = 0.01,\ \rho = 0.97,\ \epsilon_t = 0$$ | $$\psi_t = 0.97 \times 0.01 + 0 = 0.0097$$ | 持続性 $$\rho=0.97$$ により、ショックが1期あたり $$3\%$$ の極めて緩やかな速度で減衰する。 |
| (12) 基準モデル動学システム | 仮設 $$\psi_t=0.01,\ b_t^{\ast}=0$$、式(19)の初期反応 $$e_t = 0.2452$$ | $$\mathbb{E}_t \Delta e_{t+1} = -0.009823,\ b_{t+1}^{\ast} = 0.02182$$ | 金融ショックが将来の期待増価（$$-0.98\%$$）と経常黒字による対外純資産蓄積を同時に生む。 |
| (13) 実質為替レート比例式 | $$\phi=0.5,\ \gamma=0.07$$、仮設 $$e_t = 0.10$$ | $$q_t = \frac{1}{1 + 2 \times (0.14/0.86)} \times 0.10 = 0.07541$$ | 名目為替 $$10\%$$ 減価に対し実質為替が $$7.54\%$$ 減価し、約 $$75.4\%$$ の高い連動性が確認できる。 |
| (14) 生産者価格RERと交易条件 | $$\alpha=0.4,\ \gamma=0.07$$、式(13)の $$q_t = 0.07541$$ | $$q_t^P = 1.0977 q_t = 0.08278,\ s_t = 0.3302 q_t = 0.02490$$ | 交易条件の変動幅が実質為替レートの $$33.0\%$$（約3分の1）に抑えられ、交易条件パズルを再現する。 |
| (15) 相対消費（Backus-Smith） | $$\gamma=0.07,\ \kappa_q=2.0994,\ q_t=0.07541$$ | $$c_t - c_t^{\ast} = -0.07 \times 2.0994 \times 0.07541 = -0.01108$$ | 実質減価時に自国消費が相対的に $$1.11\%$$ 減少し、負の相関と低い消費ボラティリティが実現する。 |
| (16) 名目金利差の決定 | $$\gamma=0.07,\ \lambda_1=0.2581,\ \psi_t=0.01$$ | $$i_t - i_t^{\ast} = \frac{0.01807}{1.01807} \times 0.01 = 0.0001775$$ | 金融ショックによる金利差拡大は $$0.018\%$$ と微小であり、為替レートとのボラティリティ格差を示す。 |
| (17) 金融セクター資産需要 | 仮設 $$\psi_t=0.01,\ n=1,\ m=1,\ \omega=1,\ \sigma_e^2=0.06,\ \mathbb{E}_t \tilde{R}_{t+1}^{\ast} = -0.01$$ | $$N_{t+1}^{\ast} = 0.01005,\ D_{t+1}^{\ast} = -0.1667$$ | ノイズトレーダーの外国債需要に対し、裁定取引業者が期待収益に応じた逆張りポジションをとる。 |
| (18) 修正UIP条件 | $$\chi_1=1\text{（基準化）},\ \chi_2=0.01$$、仮設 $$\psi_t=0.01,\ b_{t+1}=0.02$$ | $$i_t - i_t^{\ast} - \mathbb{E}_t \Delta e_{t+1} = 0.01 - 0.0002 = 0.0098$$ | 対外純資産 $$b_{t+1}$$ の増加がリスクプレミアムを $$0.0002$$ 引き下げ、定常化フィードバックが働く。 |
| (19) 基準モデル名目為替過程 | 仮設 $$\epsilon_t = 0.01,\ \epsilon_{t-1}=0,\ \Delta e_{t-1}=0,\ \beta=0.99,\ \rho=0.97,\ \gamma\lambda_1=0.01807$$ | $$\Delta e_t = \frac{1}{1.01807} \frac{0.99}{0.0397} \times 0.01 = 0.2449$$ | $$1\%$$ の金融ショックに対し名目為替レートが即座に $$24.49\%$$ 減価（オーバーシュート）する。 |
| (20) 金融セクター為替過程 | $$\chi_2=0.01,\ \kappa=0.000873,\ \zeta_1=0.9708,\ \zeta_2=1.0405,\ \epsilon_t=0.01$$ | 初期反応 $$e_t = \frac{1}{1.01807} \frac{0.9611}{0.0677} \times 0.01 = 0.1394$$ | 対外純資産フィードバック $$\chi_2=0.01$$ により定常根 $$\zeta_1=0.9708 \lt 1$$ となり、長期定常回帰する動学となる。 |

**表B：付録の道具と導出の式の計算**

| 対象 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| T1 対数線形化と相対表記 | 道具の単独例（基準値とは別）：$$X_t = 1.05,\ \bar{X} = 1.00,\ x_t^{\ast} = -0.01$$ | $$x_t = 0.04879,\ \tilde{x}_t = 0.02940$$ | 対数偏差と2国間相対差の定義により、非線形変数が線形システムへ変換される。 |
| T2 ラグ演算子と幾何級数和 | $$\beta = 0.99,\ \rho = 0.97$$ を割引持続和へ代入 | $$\sum_{j=0}^{\infty} (0.99 \times 0.97)^j = \frac{1}{1 - 0.9603} = 25.1889$$ | $$|\beta\rho| = 0.9603 \lt 1$$ の下で無限和が $$25.19$$ 倍の増幅乗数に収束する。 |
| T3 Blanchard-Kahn固有値分解 | 基準モデル遷移行列 $$A = \begin{pmatrix} 1 & 0 \\ 1/0.99 & 1/0.99 \end{pmatrix}$$ の固有値 | 安定根 $$1.0000$$、不安定根 $$1.0101 \gt 1$$ | 非先決変数（為替）1個に対し不安定根が1個存在し、Blanchard-Kahn条件（一意解）を満たす。 |
| A.2 Step 1（CPIと価格設定） | $$\gamma=0.07,\ \alpha=0.4$$、仮設 $$p_{Ht}=-0.02,\ p_{Ft}=0.05$$ | $$p_t = 0.93(-0.02) + 0.07(0.05) = -0.0151$$ | ホームバイアス（$$93\%$$）により、輸入価格の $$5\%$$ 上昇がCPI全体に与える影響が抑えられる。 |
| A.2 Step 2（CPIとRERの関係） | $$\phi=0.5,\ \gamma=0.07, w_t=a_t=0$$、仮設 $$q_t = 0.07541$$ | $$p_t = 2 \times \frac{0.07}{0.86} \times 0.07541 = 0.01228$$ | 実質為替レートの減価分 $$0.07541$$ のうち、自国CPIの上昇に寄与するのは $$0.01228$$ にとどまる。 |
| A.2 Step 3（RERと交易条件連立） | $$q_t^P = 0.08278,\ s_t = 0.02490,\ \gamma=0.07,\ \alpha=0.4,\ q_t=0.07541$$ | $$(1-\gamma)q_t^P - \gamma s_t = 0.07699 - 0.00174 = 0.07525 \approx q_t$$ | 連立式の変形前後で $$q_t$$ と $$s_t$$ の関係が恒等的に一致している（丸め誤差除く）。 |
| A.2 確認（式(13), (14)との一致） | A.2 Step 2の $$p_t = 0.01228, p_t^{\ast} = -0.01228$$ と $$e_t = 0.10$$ を定義式へ代入 | $$q_t = 0.10 - 0.01228 - 0.01228 = 0.07544 \approx 0.07541$$ | 導出の最終値が表Aの式(13)および式(14)の結果と一致することを確認した。 |
| A.3 Step 1（労働市場均衡） | $$\sigma=2,\ \nu=1,\ \phi=0.5,\ \gamma=0.07,\ q_t=0.07541,\ c_t=-0.00554,\ y_t=0.00254$$ | 左辺 $$-0.01108 + 0.00254 = -0.00854$$ ＝ 右辺 $$-0.00854$$ | 労働市場の消費・産出トレードオフ式の左右両辺が $$-0.00854$$ で一致する。 |
| A.3 Step 2（財市場均衡） | $$\phi=0.5,\ \gamma=0.07,\ \theta=1.5,\ \alpha=0.4,\ c_t=-c_t^{\ast}=-0.00554,\ y_t=-y_t^{\ast}=0.00254$$ | 左辺 $$0.00254$$ ＝ 右辺 $$-0.00238 + 0.00109 + 0.00383 = 0.00254$$ | 支出転換効果（$$+0.00383$$）と消費減少（$$-0.00238$$）が相殺し、財市場均衡式の両辺が一致する。 |
| A.3 Step 3（相対差の連立求解） | Step 1・2の相対式を連立して $$\tilde{y}_t$$ を消去し $$\tilde{c}_t$$ を算出 | $$\tilde{c}_t = -0.00554,\ \tilde{y}_t = 0.00254$$ | 連立方程式の解から相対消費変化 $$c_t - c_t^{\ast} = 2\tilde{c}_t = -0.01108$$ が導かれる。 |
| A.3 確認（式(15)との一致） | A.3 Step 3の $$2\tilde{c}_t = -0.01108$$ と表Aの式(15)の比較 | 一致（$$-0.01108$$） | 労働・財市場の連立導出結果が表AのBackus-Smith式(15)の値と完全に一致した。 |
| A.4 Step 1（名目金利差の導出） | $$\sigma=2,\ \Delta c_{t+1}-\Delta c_{t+1}^{\ast}=0.00144,\ \Delta p_{t+1}-\Delta p_{t+1}^{\ast}=-0.00241$$ | $$i_t - i_t^{\ast} = 2(0.00144) - 0.00241 = 0.00047\text{（仮設 } \mathbb{E}_t\Delta e_{t+1}=-0.00982\text{ 時 } 0.000177\text{）}$$ | 実質金利差（消費成長）と期待インフレ差の和が名目金利差に一致する。 |
| A.4 Step 2（鞍点共和分条件） | $$t=0$$ で $$b_0^{\ast}=0,\ \psi_0=0.01,\ \beta=0.99,\ \rho=0.97,\ \gamma\lambda_1=0.01807$$ | $$e_0 = \frac{1}{1.01807} \frac{0.99}{0.0397} \times 0.01 = 0.2449$$ | ポンジゲーム禁止条件から導かれる初期為替水準が式(19)の衝撃反応と一致する。 |
| A.4 Step 3（準差分による動学） | $$t=0$$ で $$\psi_0=0.01,\ \psi_{-1}=0$$ を準差分式へ代入 | $$\Delta e_0 = 24.49 \times (0.01 - 0) = 0.2449$$ | 準差分表現とラグ演算子表現（式(19)）が同じ初期変化率 $$0.2449$$ を与える。 |
| A.4 Step 4（ランダムウォーク極限） | $$\beta=0.99,\ \rho=0.97$$ を厳密公式へ代入 | $$\rho_{\Delta e} = -\frac{(0.02)(0.0397)}{0.0401} = -0.0198$$、分散シェア $$= \frac{0.9801(0.0591)}{0.0401} = 0.9699\text{（近似 } 0.985\text{）}$$ | 1次自己相関が $$-0.02$$ とほぼゼロであり、予期せぬ変動が分散の約 $$97\%$$ を占めることが確認された。 |
| A.4 確認（式(19)との一致） | A.4 Step 3〜4の数値と表Aの式(19)および表2のシミュレーション値の比較 | 一致（$$\Delta e_0 = 0.2449,\ \rho_{\Delta e} \approx -0.02$$） | 導出された係数とモーメントが本文の主要式(19)およびシミュレーション結果と一致した。 |
| A.5 Step 1（金融市場清算） | $$\beta=0.99,\ n=1,\ \psi_t=0.01,\ m/(\omega\sigma_e^2)=1,\ b_{t+1}=0.02,\ \bar{Y}=1$$ | $$i_t - i_t^{\ast} - \mathbb{E}_t \Delta e_{t+1} = 1.0101(0.01) - 1(0.02) = -0.0099$$ | 債券市場清算条件の対数線形化が修正UIP式(18)の係数 $$\chi_1, \chi_2$$ を与える。 |
| A.5 Step 2（固有値計算） | $$\beta=0.99,\ \gamma=0.07,\ \lambda_2=1.2589,\ \lambda_1=0.2581,\ \chi_2=0.01 \implies \kappa=0.000874$$ | 安定根 $$\zeta_1 = 0.9708$$、不安定根 $$\zeta_2 = 1.0405$$ | $$\chi_2 = 0.01 \gt 0$$ により安定根が $$1$$ 未満となり、為替レートが定常化される。 |
| A.5 Step 3（分散不動点方程式） | 対象外（$$n\omega\sigma_\epsilon / m$$ の比率に依存するため） | 対象外 | 比例定数 $$\chi_1$$ はショック分散 $$\sigma_\epsilon^2$$ と独立に識別できないため（原論文脚注44）、数値計算の対象外とする。 |
| A.5 確認（$$\chi_2 \to 0$$ 極限） | $$\chi_2 \to 0$$（$$\kappa \to 0$$）を Step 2 の固有値公式へ代入 | $$\zeta_1 \to 1.0000,\ \zeta_2 \to 1/0.99 = 1.0101$$ | 極限において金融セクター拡張モデルの式(20)が基準モデルの式(19)と一致することを確認した。 |

> 設例の読み方：定常状態式（式(1)〜(6)）および市場均衡式（A.3 Step 1〜2）については左右両辺を計算して一致を検算した。外生ショック $$\psi_t, \epsilon_t$$ や対外純資産 $$b_t^{\ast}$$ にはインパルス応答確認用の仮設値を置いており、A.5 Step 3の分散不動点式は $$\chi_1$$ と $$\sigma_\epsilon$$ が個別に識別できないため数値計算の対象外とした。

---

### A.7 サージェント12の教訓による総合レビュー {#sargent-review}

（本記事による評価。原論文の主張ではない）

| 教訓 | 判定 | 論文での現れ方（根拠） | 確認すべき点 |
|---|---|---|---|
| L1 実行可能性 | 整合 | 財市場・労働市場の資源制約（A.3 Step 1–2）と一国の異時点間予算制約（式(8), 式(12)）を厳密に課している。 | 対称定常状態（$$B^{\ast}=0$$）の周りでの1次近似であり、巨額債務国での非線形な支払い不能リスクは捨象されている。 |
| L2 トレードオフ | 整合 | 実質減価時に消費増と生産増を同時に達成できず、消費が減少し労働（生産）が増加するトレードオフが式(15)に組み込まれている。 | — |
| L3 私的情報 | 該当なし | 基準モデルでは完備情報・合理的期待を仮定しており、情報の非対称性による逆選択やモラルハザードは扱っていない。 | 金融ショックのミクロ的基礎の1つ（第2.3節の異質な情報）として言及はあるが、モデル内には明示されていない。 |
| L4 誘因への反応 | 整合 | 家計の労働供給・消費配分（式(3), 式(5)）、企業の価格転嫁（式(7)）、裁定取引業者のリスクテイク（式(17)）が最適化から導出されている。 | 金融セクターのノイズトレーダー需要（式(17)第1式）だけは最適化に基づかない外生行動として与えられている。 |
| L5 平等と効率 | 該当なし | 各国内に代表的個人を仮定しているため、国内の所得再分配や異質家計間の平等と効率のトレードオフは対象外である。 | 2国間のリスクシェアリング効率性（Backus-Smith条件）の歪みは扱われている。 |
| L6 均衡 | 整合 | すべての帰結（命題3〜9）が財・労働・債券の3市場同時均衡（一般均衡）として導出され、部分均衡との違いを付録A.7で対比している。 | — |
| L7 約束の信憑性 | 緊張 | 基準モデル（仮定A4）および固定相場制分析（式(44)）において、中央銀行がインフレ安定化や為替ペッグのルールに事後的に逸脱せずコミットできると仮定している。 | 投機攻撃や外貨準備枯渇によって固定相場制の約束が崩壊する通貨危機の動学は織り込まれていない。 |
| L8 政府・有権者の誘因 | 該当なし | 政府は一括税で均衡予算を維持する受動的な存在として定式化されており（第2.1節）、ソブリン債務のデフォルトや政治的誘因は扱っていない。 | — |
| L9 世代間の費用移転 | 該当なし | 無限期間生きる代表的個人モデル（式(1)）を採用しているため、世代重複や将来世代への債務移転の問題は生じない。 | — |
| L10 政府支出の最終負担 | 整合 | 政府支出 $$G_t$$ は一括税 $$T_t = P_t e^{g_t}$$ によって全額賄われる政府予算制約が明示されており（第2.1節）、リカード等価性が成立する。 | — |
| L11 ただ乗り | 該当なし | 公共財の自発的供給や通貨同盟内での財政ただ乗り問題など、戦略的なただ乗りインセンティブはモデルに含まれていない。 | — |
| L12 価格の情報集約 | 整合 | 金融ショック $$\psi_t$$ 下でもキャリー取引のシャープ比が $$0.20$$ 程度に抑えられ、容易な超過収益（フリーランチ）が存在しないことが命題8で示されている。 | ノイズトレーダーが存在する第4.2節では、価格（為替レート）はファンダメンタルズだけでなくノイズ需要も集約する。 |

**総合評価**：整合 6件／緊張 1件／該当なし 5件（合計12件）。本論文の最大の強みは、部分均衡の為替モデルが見落としがちな「L6 均衡（一般均衡の規律）」と「L1 実行可能性（一国の異時点間予算制約とポンジゲーム禁止条件）」を厳密に課すことで、一見矛盾する5つの為替パズルを整合的に解いた点にある。一方で、Mussaパズルや政策レジームの比較においては「L7 約束の信憑性（中央銀行による為替ペッグやインフレ安定化への完全コミットメント）」が前提となっており、4.2節で挙げた通りペッグの信認が揺らぐ状況では結論が変わりうる点に留意が必要である。

---

### A.8 著者について {#authors}

**オレグ・イツホキ（Oleg Itskhoki）**
- **アカデミックな経歴**: 1983年モスクワ生まれ。モスクワ大学卒業後、ニューエコノミックスクール（NES）で修士号、2009年にハーバード大学で経済学博士号（Ph.D.）を取得。プリンストン大学教授を経て、カリフォルニア大学ロサンゼルス校（UCLA）教授およびハーバード大学教授を歴任。
- **主要な研究分野**: 国際マクロ経済学、国際貿易論、為替レート決定理論、価格設定とパススルーの実証・理論分析。
- **評判・学術的貢献**: 2022年にアメリカ経済学会より40歳未満の最も優れた経済学者に贈られるジョン・ベイツ・クラーク賞（John Bates Clark Medal）を受賞。為替レートパススルーの非対称性、優位通貨パラダイム、および本論文に代表される一般均衡為替レート理論の確立により、現代の国際マクロ経済学を牽引する研究者として極めて高い評価を受けている。

**ドミトリー・ムヒン（Dmitry Mukhin）**
- **アカデミックな経歴**: モスクワ大学およびニューエコノミックスクール（NES）を経て、2018年にプリンストン大学で経済学博士号（Ph.D.）を取得。イェール大学カウルズ財団ポストドクトラルフェロー、ウィスコンシン大学マディソン校助教授を経て、ロンドン・スクール・オブ・エコノミクス（LSE）准教授。
- **主要な研究分野**: 国際マクロ経済学、国際金融、通貨選択と為替レート動学、経済制裁のマクロ経済分析。
- **評判・学術的貢献**: Itskhoki との一連の共同研究（本論文のほか、Mussaパズルの再検討や経済制裁と為替レートの分析など）や、国際貿易におけるインボイス通貨選択の内生的一般均衡モデル（*American Economic Review* 掲載）により、次世代の国際金融・マクロ経済学を代表する若手研究者の一人として国際的に高く評価されている。

---

**© 2017 by Oleg Itskhoki and Dmitry Mukhin** (NBER Working Paper No. 23401) / **© 2021 The University of Chicago** (*Journal of Political Economy*, Vol. 129, No. 8).
{% endraw %}