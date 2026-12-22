---
layout: post
title: "Pan & Singleton (2008) \"Default and Recovery Implicit in the Term Structure of Sovereign CDS Spreads\"、Journal of Finance: 数理モデル"
date: 2026-12-05 00:00:00 +0900
categories: [金融工学・信用リスク, ソブリンCDS・期間構造]
math: true
catalog:
  type: "単一論文・書籍解説"
  authors: "Jun Pan, Kenneth J. Singleton"
  year: 2008
  title: "Default and Recovery Implicit in the Term Structure of Sovereign CDS Spreads"
  source: "The Journal of Finance (Vol. 63, No. 5, pp. 2345?2384)"
  tag: "期間構造・債券"
---

{% raw %}
# Pan & Singleton (2008) "Default and Recovery Implicit in the Term Structure of Sovereign CDS Spreads"、Journal of Finance: 数理モデル
### 信用イベント到達強度・損失率の識別と対数正規1ファクター・リスクプレミアムモデル

---

## 目次

- [0. 論文の紹介](#sec0)
- [1. 数理モデル](#sec1)
  - 1.0 前提 ／ 1.1 CDS価格付け・複数イベント・対数正規測度変換 ／ 1.2 RMVとRFVの識別と対数正規分解 ／ 1.3 疑似スプレッドとクレジット・リスクプレミアム（CRP） ／ 1.4 主要帰結：CDS期間構造から到達強度と損失率・リスクプレミアムを識別できる
- [2. 説明できる現象](#sec2)
- [3. 整理している点](#sec3)
- [4. 対象外の現象](#sec4)（4.1 論文が主張しないこと／4.2 結論を支えている暗黙の仮定／4.4 未解決の問い・今後の課題）
- [5. 主要文献・関連論文](#sec5)
- [付録：導出手順](#appendix)
  - [A.0 構造図](#a0)
  - [A.1 使う道具](#a1)
  - [A.2 CDS価格付け・複数イベント・測度変換（式(1)〜(6)）の導出](#a2)
  - [A.3 RMVとRFVの識別・対数正規変換・CRP（式(7)〜(11)）の導出](#a3)
  - [A.4 共通基準設例と全数式の具体的計算](#examples)
  - [A.5 サージェント12の教訓による総合レビュー](#sargent-review)
  - [A.6 著者について](#a6)

---

## 0. 論文の紹介 {#sec0}

**書誌**：Jun Pan and Kenneth J. Singleton, "Default and Recovery Implicit in the Term Structure of Sovereign CDS Spreads," *The Journal of Finance*, Vol. 63, No. 5 (October 2008), pp. 2345–2384.

**論文リンク**：
- 無料で全文を読める版：[MIT（Jun Pan 個人ページ・ワーキングペーパー版 `sovrev.pdf`）](https://www.mit.edu/~junpan/sovrev.pdf)（非公式のコピー／ドラフト版であり、掲載誌の最終版と細部が異なる場合や公開状況が変わる場合がある）
- 公式版（出版社・DOI・JSTORなど）：[EconPapers / DOI: 10.1111/j.1540-6261.2008.01399.x](https://econpapers.repec.org/RePEc:bla:jfinan:v:63:y:2008:i:5:p:2345-2384)（閲覧に契約や所属機関経由のアクセスが必要な場合がある）

**論文の内容**：本研究は、ソブリンCDSスプレッドの期間構造から信用イベントの到達強度と損失率をどの程度識別できるかを理論・数値・実証の三面から検討する。額面比例回収（RFV）のCDS価格付けと対数正規1ファクターモデルをメキシコ・トルコ・韓国（2001年〜2006年）に適用した結果、1ファクター対数正規モデルがスプレッド期間構造の変動の大部分を捉え、リスク中立測度（$$\mathbb{Q}$$）と物理測度（$$\mathbb{P}$$）の乖離から導かれるクレジット・リスクプレミアム（CRP）が経済的に大きく、VIXや米国スプレッド、通貨オプションボラティリティと強く連動することが示される。

**本記事の位置づけ**：この記事は、この論文の背景にある数理モデルについての記事です。原論文の価格付け・測度変換・識別分析・リスクプレミアム定義の数式を忠実に整理し、実証の数値はモデルの挙動確認に必要な範囲にとどめて扱います。

**読解の手がかり（5C）**：

- **Category**：金融市場データを用いた理論・識別分析と実証・モデリングの複合研究である。
- **Context**：縮約型クレジット・リスクのDuffie & Singleton (1999)やLando (1998)、CDS価格付けのDuffie & Singleton (2003)、ソブリンCDSのZhang (2003)およびCarr & Wu (2007)の上に立つ。
- **Correctness（鍵となる仮定）**：A1（RFVと定数$$L^{\mathbb{Q}}$$）、A3（$$r_t$$と$$\lambda^{\mathbb{Q}}$$の独立性）、A5（対数正規OU過程とアフィン市場価格のリスク）を置くため、回収率の景気循環変動や金利・到達強度の相関を外すと期間構造やCRPの数値が変わる。
- **Contributions**：額面比例回収（RFV）のCDS期間構造では到達強度$$\lambda^{\mathbb{Q}}$$と損失率$$L^{\mathbb{Q}}$$が乗法分離されて識別可能であることを示し、$$\mathbb{Q}$$測度下の高い持続性・爆発性と$$\mathbb{P}$$測度下の平均回帰の差からソブリンCDSのグローバルなリスクプレミアムを抽出した点が新しい。
- **Clarity**：$$\lambda^{\mathbb{Q}}$$という記号が$$\mathbb{Q}$$測度だけでなく$$\mathbb{P}$$測度下の確率過程としても追跡される点と、1年物スプレッドの流動性要因や半期払い・経過プレミアム実装上の微調整に注意が必要である。

**式番号の対応**：

| 本記事の式番号 | 原論文の式番号 | 内容 |
|---|---|---|
| (1) | (1) | 半期払いソブリンCDSの無裁定価格付け式 |
| (2) | (2) | 4種信用イベントの総リスク中立到達強度 |
| (3) | (3) | 4種信用イベントの条件付き加重平均損失率 |
| (4) | (4) | $$\mathbb{P}$$測度下での$$\ln\lambda_t^{\mathbb{Q}}$$の対数正規拡散過程 |
| (5) | (5) | $$\ln\lambda_t^{\mathbb{Q}}$$のアフィン市場価格のリスク$$\eta_t$$ |
| (6) | (6) | $$\mathbb{Q}$$測度下での$$\ln\lambda_t^{\mathbb{Q}}$$の対数正規拡散過程 |
| (7) | (7) | RMV枠組みでのスプレッド関数（$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}}$$の対称依存） |
| (8) | (8) | RFV枠組みでのCDSスプレッドの線形分離形 |
| (9) | (9) | 対数変換状態$$X_t=\ln\lambda_t^{\mathbb{Q}}$$と$$Y_t=\ln(L^{\mathbb{Q}}\lambda_t^{\mathbb{Q}})$$の動学 |
| (10) | (10) | $$\mathbb{P}$$期待値に置き換えた疑似CDSスプレッド$$CDS_t^{\mathbb{P}}(M)$$ |
| (11) | (11) | クレジット・リスクプレミアム比率$$CRP_t(M)$$の定義 |

---

## 1. 数理モデル {#sec1}

### 1.0 前提

**主体・時間・情報構造**

プロテクション買い手（信用イベント発生時に元本損失の補填を受け、生存中に半期ごとのスプレッド支払いを行う）と売り手（信用イベント発生時に損失分を支払う）が連続時間$$t \ge 0$$で取引する。満期$$M$$は年単位で測り、リスク中立測度$$\mathbb{Q}$$と歴史的・物理測度$$\mathbb{P}$$の双方が定義された確率空間上で、情報フィルトレーションに沿って状態変数が推移する。

**A1 額面比例回収（RFV）と定数リスク中立損失率**

原債券の額面を$$\$1$$に正規化し、信用イベント時の期待損失率（額面に対する比率）を一定パラメータ$$L^{\mathbb{Q}} = 1 - R^{\mathbb{Q}}$$とする（回収率リスクプレミアムなし$$L^{\mathbb{Q}} = L^{\mathbb{P}}$$）。外すと、RMV枠組みのように$$\lambda_t^{\mathbb{Q}}$$と$$L^{\mathbb{Q}}$$の積だけが効いて単独識別が弱まり、回収率の景気循環・状態依存変動も捉えられなくなる。

**A2 二重確率過程（Cox過程）と4種ソブリン信用イベント**

ソブリンCDSの信用イベントを、債務加速（$$\text{acc}$$）、不履行（$$\text{fail}$$）、リストラクチャリング（$$\text{rest}$$）、否認・モラトリアム（$$\text{repud}$$）の4種類とし、強度経路を所与とすれば同時発生確率はゼロとする。外すと、イベント種別ごとの到達強度や条件付き損失重みの分解が曖昧になる。

**A3 無リスク金利$$r_t$$と到達強度$$\lambda^{\mathbb{Q}}$$の独立性（および実装上の定数$$r_t$$仮定）**

CDS価格付けにおいて無リスク金利過程$$r_t$$と信用イベント到達強度$$\lambda^{\mathbb{Q}}$$は独立とみなし、数値実装や最尤推定では基準として$$r_t$$を一定とする。外すと、生存確率と無リスク割引債価格の期待値が積に分離できず、金利リスクと信用強度の連動が価格に入る。

**A4 対数正規Ornstein-Uhlenbeck過程とアフィン市場価格のリスク**

$$\ln\lambda_t^{\mathbb{Q}}$$は$$\mathbb{P}$$測度下で平均回帰する対数正規（ガウスOU）過程に従い、$$\mathbb{P}$$から$$\mathbb{Q}$$への測度変換を司る市場価格のリスク$$\eta_t$$は$$\ln\lambda_t^{\mathbb{Q}}$$のアフィン関数とする。外すと、両測度下での対数正規性の保存や、パラメータの解析的対応関係が崩れる。

**A5 5年物CDSの無誤差観測と他満期スプレッドのビッド・アスク比例誤差**

最尤推定では、流動性の高い5年物CDSスプレッドは誤差なく観測されて$$\lambda_t^{\mathbb{Q}}$$の反転に用いられ、1・2・3・10年物の価格誤差は平均ゼロで標準偏差$$\sigma_{\epsilon}(M)|Bid_t(M)-Ask_t(M)|$$の正規分布に従うとする（$$\sigma_{\epsilon}(M)$$は満期依存の定数）。外すと、市場ストレス時のビッド・アスク拡大に伴う誤差分散の変化や、流動性・需給要因の明示的モデリングが必要になる。

**正則条件・パラメータ領域**

対数正規拡散過程のボラティリティは正であり、$$\mathbb{P}$$測度下の平均回帰速度は定常性の観点から$$\kappa^{\mathbb{P}} \gt 0$$が想定される一方、$$\mathbb{Q}$$測度下では$$\kappa^{\mathbb{Q}} \lt 0$$となり得る。式(9)の対数変換パラメータは$$\sigma_{\lambda^{\mathbb{Q}}} \gt 0$$、$$L^{\mathbb{Q}} \in (0, 1]$$、$$\lambda_t^{\mathbb{Q}} \gt 0$$のもとで次を満たす。

$$
\kappa_y = \kappa_x, \qquad \sigma_y = \sigma_{\lambda^{\mathbb{Q}}}, \qquad \theta_y = \theta_x + \ln(L^{\mathbb{Q}})
$$

### 1.1 CDS価格付け・複数イベント・対数正規測度変換

**半期払いソブリンCDSの無裁定価格付け式**

$$
\underbrace{\frac{1}{2}CDS_t(M)\sum_{j=1}^{2M}E_t^{\mathbb{Q}}\left[e^{-\int_t^{t+0.5j}(r_s+\lambda_s^{\mathbb{Q}})ds}\right]}_{\text{生存条件付きプレミアム現価}}\qquad=\qquad\underbrace{(1-R^{\mathbb{Q}})\int_t^{t+M}E_t^{\mathbb{Q}}\left[\lambda_u^{\mathbb{Q}}e^{-\int_t^u(r_s+\lambda_s^{\mathbb{Q}})ds}\right]du}_{\text{偶発損失支払い期待現価}}\tag{1}
$$

> （式の意図・補足）発行時点における満期$$M$$年の半期払いソブリンCDSスプレッド$$CDS_t(M)$$を、プレミアム支払い現価と信用イベント時損失支払い現価の等価性から定める式である。Duffie & Singleton (2003)およびLando (1998)の縮小形価格付け（原論文式(1)）に基づき、割引率を$$r_s+\lambda_s^{\mathbb{Q}}$$として生存確率を織り込む（実装では中間期イベント時の経過プレミアム調整も加える）。左辺の割引プレミアム和が大きいほど同一スプレッドに対する現価が高く、右辺の$$\lambda_u^{\mathbb{Q}}$$や$$1-R^{\mathbb{Q}}$$が大きいほど均衡スプレッド$$CDS_t(M)$$は高くなる。

**4種信用イベントの総リスク中立到達強度**

$$
\underbrace{\lambda_t^{\mathbb{Q}}}_{\text{総リスク中立強度}}\qquad=\qquad\underbrace{\lambda_{\text{acc},t}^{\mathbb{Q}}}_{\text{加速イベント強度}}\qquad+\qquad\underbrace{\lambda_{\text{fail},t}^{\mathbb{Q}}}_{\text{不履行強度}}\qquad+\qquad\underbrace{\lambda_{\text{rest},t}^{\mathbb{Q}}}_{\text{再編イベント強度}}\qquad+\qquad\underbrace{\lambda_{\text{repud},t}^{\mathbb{Q}}}_{\text{否認強度}}\tag{2}
$$

> （式の意図・補足）ソブリンCDSのタームシートにある4つの信用イベントを二重確率（Cox）過程の独立な要素強度として合算し、最初の信用イベントが起きる総強度$$\lambda_t^{\mathbb{Q}}$$を定義する式である。A2およびDuffie, Pedersen & Singleton (2003)（原論文式(2)）から導かれ、同時発生確率ゼロのもとで合算が成り立つ。各イベント強度が正で増えるほど最初の信用イベント発生確率が高まり、式(1)の割引率と偶発支払い積分を押し上げる。

**4種信用イベントの条件付き加重平均損失率**

$$
\begin{aligned}
\underbrace{L_t^{\mathbb{Q}}}_{\text{加重平均損失率}}\qquad&=\qquad\underbrace{\frac{\lambda_{\text{acc},t}^{\mathbb{Q}}}{\lambda_t^{\mathbb{Q}}}L_{\text{acc},t}^{\mathbb{Q}}}_{\text{加速の期待損失寄与}}\qquad+\qquad\underbrace{\frac{\lambda_{\text{fail},t}^{\mathbb{Q}}}{\lambda_t^{\mathbb{Q}}}L_{\text{fail},t}^{\mathbb{Q}}}_{\text{不履行の期待損失寄与}} \\
&\qquad+\qquad\underbrace{\frac{\lambda_{\text{rest},t}^{\mathbb{Q}}}{\lambda_t^{\mathbb{Q}}}L_{\text{rest},t}^{\mathbb{Q}}}_{\text{再編の期待損失寄与}}\qquad+\qquad\underbrace{\frac{\lambda_{\text{repud},t}^{\mathbb{Q}}}{\lambda_t^{\mathbb{Q}}}L_{\text{repud},t}^{\mathbb{Q}}}_{\text{否認の期待損失寄与}}
\end{aligned}\tag{3}
$$

> （式の意図・補足）何らかの信用イベントが発生したという条件のもとで、イベント種別ごとの発生比率$$\lambda_{i,t}^{\mathbb{Q}}/\lambda_t^{\mathbb{Q}}$$によって各損失率$$L_{i,t}^{\mathbb{Q}}$$を重み付け平均し、等価なリスク中立損失率を定義する式である。式(2)の総強度と条件付き確率の定義（原論文式(3)）から成り立つ。重み$$\lambda_{i,t}^{\mathbb{Q}}/\lambda_t^{\mathbb{Q}}$$は合計1となり、損失率の高いイベントの相対強度が上がると全体の平均損失率$$L_t^{\mathbb{Q}}$$が上昇する。

**$$\mathbb{P}$$測度下での$$\ln\lambda_t^{\mathbb{Q}}$$の対数正規拡散過程**

$$
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\text{対数強度の微小変化}}\qquad=\qquad\underbrace{\kappa^{\mathbb{P}}(\theta^{\mathbb{P}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{P}\text{平均回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{P}}}_{\mathbb{P}\text{拡散ショック}}\tag{4}
$$

> （式の意図・補足）リスク中立到達強度$$\lambda_t^{\mathbb{Q}}$$の対数が、物理測度$$\mathbb{P}$$のもとでOrnstein-Uhlenbeck（対数正規）過程として平均回帰することを定める式である。A4に基づく定式化（原論文式(4)）であり、$$\ln\lambda_t^{\mathbb{Q}}$$の条件付き正規性を保って最尤推定を可能にする。$$\kappa^{\mathbb{P}} \gt 0$$のとき$$\ln\lambda_t^{\mathbb{Q}}$$は長期平均$$\theta^{\mathbb{P}}$$へ回帰し、$$\sigma_{\lambda^{\mathbb{Q}}}$$が大きいほど対数強度の変動幅が広がる。

**$$\ln\lambda_t^{\mathbb{Q}}$$のアフィン市場価格のリスク**

$$
\underbrace{\eta_t}_{\text{市場価格のリスク}}\qquad=\qquad\underbrace{\delta_0}_{\text{定数リスク価格}}\qquad+\qquad\underbrace{\delta_1\ln\lambda_t^{\mathbb{Q}}}_{\text{状態比例リスク価格}}\tag{5}
$$

> （式の意図・補足）物理測度$$\mathbb{P}$$からリスク中立測度$$\mathbb{Q}$$へ測度変換する際の市場価格のリスク$$\eta_t$$を、状態変数$$\ln\lambda_t^{\mathbb{Q}}$$の線形（アフィン）関数として表す式である。A4（原論文式(5)）により、測度変換後も$$\ln\lambda_t^{\mathbb{Q}}$$がガウスOU過程にとどまるようにする。$$\delta_0$$は水準シフト、$$\delta_1$$は現在の対数強度に応じたリスクプレミアムの傾きを担い、負の値は$$\mathbb{Q}$$測度下でのドリフト上方シフト・持続性上昇につながる。

**$$\mathbb{Q}$$測度下での$$\ln\lambda_t^{\mathbb{Q}}$$の対数正規拡散過程**

$$
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{Q}\text{対数強度の変化}}\qquad=\qquad\underbrace{\kappa^{\mathbb{Q}}(\theta^{\mathbb{Q}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{Q}\text{平均回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{拡散ショック}}\tag{6}
$$

> （式の意図・補足）市場価格のリスク$$\eta_t$$による測度変換後のリスク中立測度$$\mathbb{Q}$$において、$$\ln\lambda_t^{\mathbb{Q}}$$が従う対数正規拡散過程を示す式である。式(4)と式(5)を組み合わせ、$$\kappa^{\mathbb{Q}} = \kappa^{\mathbb{P}} + \delta_1\sigma_{\lambda^{\mathbb{Q}}}$$かつ$$\kappa^{\mathbb{Q}}\theta^{\mathbb{Q}} = \kappa^{\mathbb{P}}\theta^{\mathbb{P}} - \delta_0\sigma_{\lambda^{\mathbb{Q}}}$$というパラメータ関係（原論文式(6)）から導かれる。$$\kappa^{\mathbb{Q}} \lt 0$$となるとき$$\ln\lambda_t^{\mathbb{Q}}$$は$$\mathbb{Q}$$測度下で爆発的（非定常・発散的）となり、悪材料が長引くリスクプレミアムを反映する。

| 記号・項目 | 意味 |
|---|---|
| $$M$$ | ソブリンCDS契約の満期（年単位） |
| $$CDS_t(M)$$ | 時点$$t$$における満期$$M$$年の年率換算CDSスプレッド |
| $$R^{\mathbb{Q}}$$ | 信用イベント時の額面に対する一定のリスク中立回収率 |
| $$L^{\mathbb{Q}}$$ | 信用イベント時の一定のリスク中立損失率（$$1-R^{\mathbb{Q}}$$） |
| $$\lambda_t^{\mathbb{Q}}$$ | 時点$$t$$における信用イベントの総リスク中立到達強度 |
| $$r_t,\ r_s$$ | 時点$$t,\ s$$におけるCDS価格付け用の無リスク金利 |
| $$E_t^{\mathbb{Q}}[\cdot]$$ | 時点$$t$$の情報に基づくリスク中立測度$$\mathbb{Q}$$下の条件付き期待値 |
| $$\lambda_{\text{acc},t}^{\mathbb{Q}},\,\lambda_{\text{fail},t}^{\mathbb{Q}},\,\lambda_{\text{rest},t}^{\mathbb{Q}},\,\lambda_{\text{repud},t}^{\mathbb{Q}}$$ | 加速・不履行・再編・否認の各信用イベントのリスク中立到達強度 |
| $$L_{\text{acc},t}^{\mathbb{Q}},\,L_{\text{fail},t}^{\mathbb{Q}},\,L_{\text{rest},t}^{\mathbb{Q}},\,L_{\text{repud},t}^{\mathbb{Q}}$$ | 加速・不履行・再編・否認の各信用イベント発生時の損失率 |
| $$L_t^{\mathbb{Q}}$$ | 4種イベントの到達強度比率で加重平均した条件付き損失率 |
| $$\kappa^{\mathbb{P}},\,\theta^{\mathbb{P}}$$ | 物理測度$$\mathbb{P}$$下での$$\ln\lambda_t^{\mathbb{Q}}$$の平均回帰速度と長期平均水準 |
| $$\sigma_{\lambda^{\mathbb{Q}}}$$ | $$\ln\lambda_t^{\mathbb{Q}}$$の拡散ボラティリティパラメータ（$$\mathbb{P}$$・$$\mathbb{Q}$$共通） |
| $$B_t^{\mathbb{P}},\,B_t^{\mathbb{Q}}$$ | 物理測度$$\mathbb{P}$$およびリスク中立測度$$\mathbb{Q}$$下の標準ブラウン運動 |
| $$\eta_t$$ | 時点$$t$$における$$\ln\lambda_t^{\mathbb{Q}}$$の市場価格のリスク |
| $$\delta_0,\,\delta_1$$ | 市場価格のリスク$$\eta_t$$の切片パラメータと$$\ln\lambda_t^{\mathbb{Q}}$$に対する傾きパラメータ |
| $$\kappa^{\mathbb{Q}},\,\theta^{\mathbb{Q}}$$ | リスク中立測度$$\mathbb{Q}$$下での$$\ln\lambda_t^{\mathbb{Q}}$$の平均回帰速度と長期平均パラメータ |

### 1.2 RMVとRFVの識別と対数正規分解

**RMV枠組みでのスプレッド関数**

$$
\underbrace{CDS_t^{\text{RMV}}}_{\text{RMVスプレッド}}\qquad=\qquad\underbrace{g(\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}})}_{\text{積の非線形関数}}\tag{7}
$$

> （式の意図・補足）市場価値比例回収（RMV）の伝統的枠組みでは、スプレッドが到達強度と損失率の積$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}}$$のみを通じて決まることを示す式である。Duffie & Singleton (1999)に基づく定式化（原論文式(7)）であり、$$\lambda_t^{\mathbb{Q}}$$と$$L^{\mathbb{Q}}$$が対称的に積に入るため単独識別が困難になるベンチマークとなる。$$\lambda_t^{\mathbb{Q}}$$と$$L^{\mathbb{Q}}$$を逆比例的に動かして積を一定に保つと、このスプレッドは変化しない。

**RFV枠組みでのCDSスプレッドの線形分離形**

$$
\underbrace{CDS_t}_{\text{RFVのCDSスプレッド}}\qquad=\qquad\underbrace{L^{\mathbb{Q}}}_{\text{損失率の線形倍率}}\qquad\underbrace{f(\lambda_t^{\mathbb{Q}})}_{\text{強度依存スプレッド関数}}\tag{8}
$$

> （式の意図・補足）額面比例回収（RFV）のCDS価格付けでは、損失率$$L^{\mathbb{Q}}$$がスプレッド全体の線形倍率として外に出ることを示す式である。式(1)とA1（原論文式(8)）から導かれ、RMVの積の識別問題が解消される根拠となる。満期間のスプレッド比率を取ると$$L^{\mathbb{Q}}$$が約分されて消える一方、満期ごとの$$\partial CDS/\partial L^{\mathbb{Q}}\big|_y$$の感度の違いから$$L^{\mathbb{Q}}$$と$$\lambda^{\mathbb{Q}}$$のパラメータを分離できる。

**対数変換状態$$X_t = \ln(\lambda^{\mathbb{Q}})$$と$$Y_t = \ln(y_t)$$の動学**

$$
\begin{aligned}
\underbrace{dX_t}_{\text{対数強度の変化}} &= \underbrace{\kappa_x(\theta_x - X_t)dt}_{\text{対数強度の回帰ドリフト}} + \underbrace{\sigma_x dB_t}_{\text{対数強度の拡散項}} \\
\underbrace{dY_t}_{\text{対数積の変化}} &= \underbrace{\kappa_y(\theta_y - Y_t)dt}_{\text{対数積の回帰ドリフト}} + \underbrace{\sigma_y dB_t}_{\text{対数積の拡散項}}
\end{aligned}\tag{9}
$$

> （式の意図・補足）$$\lambda^{\mathbb{Q}}$$が対数正規過程に従うとき、積$$y_t = L^{\mathbb{Q}}\lambda_t^{\mathbb{Q}}$$の対数$$Y_t = X_t + \ln(L^{\mathbb{Q}})$$も同一のボラティリティ・平均回帰速度を持つ対数正規過程になることを示す連立式である。式(6)の対数正規拡散とA1（原論文式(9)）から導かれ、$$y_t$$とそのパラメータ$$(\kappa_y, \theta_y, \sigma_y)$$を固定したまま$$L^{\mathbb{Q}}$$を動かしたときの感度分析の土台となる。$$\kappa_y = \kappa_x$$、$$\sigma_y = \sigma_x$$、$$\theta_y = \theta_x + \ln(L^{\mathbb{Q}})$$が成り立つため、$$y_t$$を固定すると$$L^{\mathbb{Q}}$$の上昇は$$\theta_x = \theta_y - \ln(L^{\mathbb{Q}})$$の低下（$$\lambda^{\mathbb{Q}}$$の低下）と結びつく。

| 記号・項目 | 意味 |
|---|---|
| $$CDS_t^{\text{RMV}}$$ | 市場価値比例回収（RMV）枠組みにおける時点$$t$$のスプレッド |
| $$g(\cdot)$$ | 積$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}}$$を引数とするスプレッド関数 |
| $$CDS_t$$ | 額面比例回収（RFV）枠組みにおける時点$$t$$のCDSスプレッド |
| $$f(\cdot)$$ | 信用イベント到達強度$$\lambda_t^{\mathbb{Q}}$$に依存するCDS価格付け関数 |
| $$X_t$$ | 対数到達強度$$\ln(\lambda^{\mathbb{Q}})$$を表す状態変数（分析の文脈で$$\lambda^{\mathbb{Q}}$$に対応） |
| $$Y_t$$ | 対数損失・強度積$$\ln(y_t) = \ln(L^{\mathbb{Q}}\lambda_t^{\mathbb{Q}})$$を表す状態変数 |
| $$y_t,\ y$$ | 損失率と到達強度の積$$L^{\mathbb{Q}}\lambda_t^{\mathbb{Q}}$$（および感度分析で固定する水準） |
| $$\kappa_x,\,\theta_x,\,\sigma_x$$ | $$X_t$$の拡散過程における平均回帰速度・長期平均・ボラティリティ |
| $$\kappa_y,\,\theta_y,\,\sigma_y$$ | $$Y_t$$の拡散過程における平均回帰速度・長期平均・ボラティリティ |
| $$B_t$$ | 識別分析におけるブラウン運動 |

### 1.3 疑似スプレッドとクレジット・リスクプレミアム（CRP）

**$$\mathbb{P}$$期待値に置き換えた疑似CDSスプレッド$$CDS_t^{\mathbb{P}}(M)$$**

$$
\underbrace{CDS_t^{\mathbb{P}}(M)}_{\text{疑似CDSスプレッド}}\qquad=\qquad\underbrace{\frac{2(1-R^{\mathbb{Q}})\int_t^{t+M}E_t^{\mathbb{P}}\left[\lambda_u^{\mathbb{Q}}e^{-\int_t^u(r_s+\lambda_s^{\mathbb{Q}})ds}\right]du}{\sum_{j=1}^{2M}E_t^{\mathbb{P}}\left[e^{-\int_t^{t+0.5j}(r_s+\lambda_s^{\mathbb{Q}})ds}\right]}}_{\mathbb{P}\text{測度期待値による価格付け比率}}\tag{10}
$$

> （式の意図・補足）式(1)の価格付け式におけるすべての期待値演算子をリスク中立測度$$E_t^{\mathbb{Q}}$$から物理測度$$E_t^{\mathbb{P}}$$へ置き換え、投資家が$$\lambda^{\mathbb{Q}}$$の時間変動リスクに対して中立である場合の仮想的スプレッドを定義する式である。式(1)の変形（原論文式(10)）であり、実際の市場・モデル価格$$CDS_t(M)$$と比較する基準線を与える（原論文の表記上の添字の揺れは数学的意味に合わせて整理している）。$$CDS_t^{\mathbb{P}}(M)$$が低いほど、実際のスプレッド$$CDS_t(M)$$に含まれるリスクプレミアムの割合が大きくなる。

**クレジット・リスクプレミアム比率$$CRP_t(M)$$の定義**

$$
\underbrace{CRP_t(M)}_{\text{CRP比率}}\qquad\equiv\qquad\underbrace{\frac{CDS_t(M) - CDS_t^{\mathbb{P}}(M)}{CDS_t^{\mathbb{P}}(M)}}_{\text{疑似スプレッドに対する超過率}}\tag{11}
$$

> （式の意図・補足）実際のCDSスプレッド$$CDS_t(M)$$が物理測度ベースの疑似スプレッド$$CDS_t^{\mathbb{P}}(M)$$を何パーセント上回っているかを測り、$$\lambda^{\mathbb{Q}}$$の将来変動リスクに対するプレミアムの大きさを定量化する式である。式(1)と式(10)の差を比率化（原論文式(11)）して定義する。$$CRP_t(M) \gt 0$$は買い手がプレミアムを支払い・売り手がプレミアムを要求する状態を示し、満期$$M$$が長くなるほど累積リスクの増大に伴って大きくなりやすい。

| 記号・項目 | 意味 |
|---|---|
| $$CDS_t^{\mathbb{P}}(M)$$ | 期待値を物理測度$$\mathbb{P}$$に置き換えた満期$$M$$年の疑似CDSスプレッド |
| $$E_t^{\mathbb{P}}[\cdot]$$ | 時点$$t$$の情報に基づく物理測度$$\mathbb{P}$$下の条件付き期待値 |
| $$CRP_t(M)$$ | 満期$$M$$年のクレジット・リスクプレミアム比率（$$(CDS_t(M)-CDS_t^{\mathbb{P}}(M))/CDS_t^{\mathbb{P}}(M)$$） |

### 1.4 主要帰結：CDS期間構造から到達強度と損失率・リスクプレミアムを識別できる

**主要式**

$$
\boxed{\begin{aligned}\underbrace{CDS_t}_{\text{RFVスプレッド}} &= \underbrace{L^{\mathbb{Q}}}_{\text{損失率倍率}}\qquad\underbrace{f(\lambda_t^{\mathbb{Q}})}_{\text{到達強度関数}} \\ \underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{Q}\text{対数強度変化}} &= \underbrace{\kappa^{\mathbb{Q}}(\theta^{\mathbb{Q}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{Q}\text{回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{拡散項}} \\ \underbrace{CRP_t(M)}_{\text{CRP比率}} &= \underbrace{\frac{CDS_t(M)-CDS_t^{\mathbb{P}}(M)}{CDS_t^{\mathbb{P}}(M)}}_{\text{疑似スプレッド超過率}}\end{aligned}}\tag{12}
$$

**主要式の読み方**

**ひと目で言うと**：RFVのCDSスプレッドでは損失率$$L^{\mathbb{Q}}$$が到達強度関数$$f(\lambda_t^{\mathbb{Q}})$$の外に線形分離されるため、満期ごとの感度差や時系列情報を通じて$$\lambda^{\mathbb{Q}}$$のパラメータと$$L^{\mathbb{Q}}$$を別々に識別できる。さらに、$$\mathbb{Q}$$測度下の高い持続性・爆発性と$$\mathbb{P}$$測度下の平均回帰の差から生じる$$CRP_t(M)$$は大きく、グローバルなリスク選好や米国金融環境と強く連動する。

**① RFVスプレッドの線形分離形**

$$
\underbrace{CDS_t}_{\text{RFVのCDSスプレッド}}\qquad=\qquad\underbrace{L^{\mathbb{Q}}}_{\text{損失率の線形倍率}}\qquad\underbrace{f(\lambda_t^{\mathbb{Q}})}_{\text{強度依存スプレッド関数}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$CDS_t$$ | 額面比例回収枠組みでのCDSスプレッド | 式(1)から導かれる観測・モデルスプレッドであり、RMVの式(7)と対比される（式(8)）。 |
| $$L^{\mathbb{Q}}$$ | 一定のリスク中立損失率 | 乗法の外に出て満期間のスプレッド比率から消え、満期ごとに異なる$$\partial CDS/\partial L^{\mathbb{Q}}\big|_y$$の感度が識別の手掛かりとなる（A1、式(9)）。 |
| $$f(\lambda_t^{\mathbb{Q}})$$ | 到達強度に依存するスプレッド成分 | 生存割引と信用イベント発生率の期待値から決まり、期間構造の傾きや水準を形作る。 |

**意味**：RFVのもとではCDSスプレッドが損失率$$L^{\mathbb{Q}}$$と到達強度依存部分$$f(\lambda_t^{\mathbb{Q}})$$の積に分解されるため、RMVのように積$$\lambda_t^{\mathbb{Q}}L^{\mathbb{Q}}$$だけに閉じ込められない。

**結論へのつながり**：期間構造の複数満期スプレッドの時系列から$$L^{\mathbb{Q}}$$と$$\lambda^{\mathbb{Q}}$$の動学パラメータを個別に推定できるという、本論文の識別主張の核となる（式(8)、式(9)、式(12)）。

**② リスク中立対数強度の拡散過程**

$$
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{Q}\text{対数強度の変化}}\qquad=\qquad\underbrace{\kappa^{\mathbb{Q}}(\theta^{\mathbb{Q}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{Q}\text{平均回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{拡散ショック}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$d\ln\lambda_t^{\mathbb{Q}}$$ | $$\mathbb{Q}$$測度下での対数到達強度の微小変化 | 対数正規性を保つことで解析的・数値的な期間構造計算と最尤推定を可能にする（式(6)）。 |
| $$\kappa^{\mathbb{Q}}(\theta^{\mathbb{Q}}-\ln\lambda_t^{\mathbb{Q}})dt$$ | $$\mathbb{Q}$$測度下のドリフト項 | $$\kappa^{\mathbb{Q}} = \kappa^{\mathbb{P}} + \delta_1\sigma_{\lambda^{\mathbb{Q}}}$$となり、負の$$\delta_1$$や小さい$$\kappa^{\mathbb{Q}}$$は$$\mathbb{Q}$$測度下での高い持続性や爆発性を生む（式(4)、式(5)）。 |
| $$\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}$$ | $$\mathbb{Q}$$測度下のランダムショック項 | ボラティリティ$$\sigma_{\lambda^{\mathbb{Q}}}$$が大きいほど将来の強度不確実性が増し、長期満期や損失率感度に効く。 |

**意味**：リスク中立測度$$\mathbb{Q}$$のもとでの対数到達強度のドリフトと拡散を記述し、物理測度$$\mathbb{P}$$との違いが投資家のリスクプレミアムを映し出す。

**結論へのつながり**：$$\mathbb{Q}$$測度では平均回帰が弱く時に爆発的（$$\kappa^{\mathbb{Q}} \lt 0$$）である一方、$$\mathbb{P}$$測度では定常回帰（$$\kappa^{\mathbb{P}} \gt 0$$）することから、将来強度変動リスクが価格付けられていることを示す（式(4)、式(6)、式(12)）。

**③ クレジット・リスクプレミアム比率**

$$
\underbrace{CRP_t(M)}_{\text{CRP比率}}\qquad\equiv\qquad\underbrace{\frac{CDS_t(M) - CDS_t^{\mathbb{P}}(M)}{CDS_t^{\mathbb{P}}(M)}}_{\text{疑似スプレッドに対する超過率}}
$$

| 項 | 何か | モデルでの役割・性質 |
|---|---|---|
| $$CRP_t(M)$$ | 満期$$M$$年のクレジット・リスクプレミアム比率 | 実際のスプレッドと物理測度ベース疑似スプレッドの乖離率として測度差を数値化する（式(11)）。 |
| $$CDS_t(M) - CDS_t^{\mathbb{P}}(M)$$ | 実際のスプレッドと疑似スプレッドの差額 | 式(1)の$$\mathbb{Q}$$期待値と式(10)の$$\mathbb{P}$$期待値の差から生じ、$$\lambda^{\mathbb{Q}}$$の変動リスクに対するプレミアム水準を表す。 |
| $$CDS_t^{\mathbb{P}}(M)$$ | 物理測度期待値に基づく疑似スプレッド | $$\lambda^{\mathbb{Q}}$$の将来変動に対するリスクプレミアムがない場合の仮想的スプレッド水準を与える（式(10)）。 |

**意味**：リスク中立測度と物理測度の差が、満期$$M$$年のCDSスプレッドをリスク中立・リスク中立仮想水準に対して何割押し上げているかを表す。

**結論へのつながり**：$$CRP_t(M)$$が経済的に大きく、満期とともに高まり、各国間でVIXや米国スプレッド、通貨ボラティリティと連動して動くという実証・経済解釈の結論に直結する（式(10)、式(11)、式(12)）。

**主要式のつながり**

```
式(1)[CDS価格付け] ──→ 式(8)[RFV線形分離] ──→ 識別・推定
        │                     │
        ▼                     ▼
式(4),(5) ──→ 式(6)[Q対数正規] ──→ 式(10) ──→ 式(11)[CRP比率]
```

**比較静学・主要実証パターン**

| 変化・条件 | 結果（モデル・推定・実証） | 符号・式・数値の目安 |
|---|---|---|
| 信用イベント強度の増加（$$\lambda_t^{\mathbb{Q}}$$の上昇） | 生存割引が強まり偶発損失現価が増えるためCDSスプレッドが上昇 | $$\partial CDS_t(M)/\partial\lambda_t^{\mathbb{Q}} \gt 0$$（式(1)） |
| 損失率$$L^{\mathbb{Q}}$$の上昇（$$y_t = L^{\mathbb{Q}}\lambda_t^{\mathbb{Q}}$$固定の感度分析） | RFVでは満期ごとに異なる正の感度を示し、長期満期ほど感度が大きい | $$\partial CDS/\partial L^{\mathbb{Q}}\big|_y \gt 0$$（式(8)、式(9)） |
| 市場価格のリスクの負の傾き（$$\delta_1 \lt 0$$、$$\delta_0 \lt 0$$） | $$\mathbb{Q}$$測度下でのドリフトと持続性が$$\mathbb{P}$$測度より高まり$$CRP_t(M)$$が拡大 | $$\kappa^{\mathbb{Q}} = \kappa^{\mathbb{P}}+\delta_1\sigma_{\lambda^{\mathbb{Q}}}$$\lt$$\kappa^{\mathbb{P}}$$（式(5)、式(6)、式(11)） |
| 契約満期$$M$$の長期化（例：1年物から5年・10年物へ） | 累積リスクとプレミアム寄与の比率$$CRP_t(M)$$が拡大しやすい | 1年物より5年・10年物で$$CRP_t(M)$$がより高水準（式(11)） |

---

## 2. 説明できる現象 {#sec2}

| 現象 | モデルによる説明の要点 | 証拠（実証を含む論文のみ：データ・期間／方法／主要な数値と不確実性） |
|---|---|---|
| 各国CDS期間構造の高い連動性と水準ファクター支配 | 単一の対数正規到達強度$$\lambda^{\mathbb{Q}}$$がスプレッド期間構造の「水準」を牽引し、1・3・5・10年物の大半を説明する（式(1)、式(6)） | メキシコ・トルコ・韓国の日次CDS（1〜5・10年物、2001年3月〜2006年8月）；主成分分析と$$\lambda^{\mathbb{Q}}$$のPC1回帰；3年以上でPC1寄与率97%以上、$$\lambda^{\mathbb{Q}}$$対PC1の$$R^2$$は99.0%・98.6%・98.7%（標準誤差・信頼区間は主成分・回帰表で非記載） |
| $$\mathbb{Q}$$測度下の高い持続性・爆発性と$$\mathbb{P}$$測度下の平均回帰 | 負の市場価格のリスクパラメータ（$$\delta_0, \delta_1 \lt 0$$）により$$\kappa^{\mathbb{Q}} \lt \kappa^{\mathbb{P}}$$となり、$$\mathbb{Q}$$では長期化・爆発、$$\mathbb{P}$$では平均回帰する（式(4)〜(6)） | 上記3カ国日次データ（1,357・1,377・1,308観測）；5年物無誤差＋他満期ビッド・アスク比例誤差の最尤推定；$$\kappa^{\mathbb{Q}}$$はメキシコ固定$$L^{\mathbb{Q}}$$で$$-0.0638$$（SE $$0.0015$$）、トルコ非制約で$$-0.0351$$（SE $$0.0012$$）、$$\kappa^{\mathbb{P}}$$は0.28〜1.40（SE 0.31〜1.15） |
| 非制約推定での損失率$$L^{\mathbb{Q}}$$と期間構造からの識別 | RFVの線形分離（式(8)）と満期ごとの感度差により、時間とともに$$L^{\mathbb{Q}}$$と$$\lambda^{\mathbb{Q}}$$のパラメータを推定できる（式(8)、式(9)） | モンテカルロ100回（爆発・定常ケース）と3カ国最尤推定；非制約$$L^{\mathbb{Q}}$$はメキシコ$$0.231$$（SE $$0.010$$）、トルコ$$0.236$$（SE $$0.004$$）、韓国$$0.833$$（SE $$0.129$$）、後半標本メキシコで$$0.781$$（SE $$0.18$$） |
| クレジット・リスクプレミアム（CRP）の各国間連動とマクロ・市場連動 | 実際のスプレッドと$$\mathbb{P}$$疑似スプレッドの差率$$CRP_t(M)$$が、グローバルなリスク選好や米国金利・景気・通貨変動と連動する（式(10)、式(11)） | 3カ国日次データ（2001〜2006年）；1年物$$CRP$$相関88.0%〜93.6%、CRP-PC1対VIX相関90.79%・対USスプレッド85.37%；OLS回帰（Newey-West 50ラグ$$t$$値）で全期間$$R^2$$はメキシコ最大92.18%、トルコ83.84%、韓国79.32% |
| 1年物CDSの局所的ミスプライシングと流動性要因 | 1ファクターモデルでは1年物スプレッドの価格誤差が他満期より大きく、PC2や流動性・需給の影響を受ける（A5、式(1)） | 3カ国日次データとビッド・アスク主成分回帰；1年物価格誤差のPC2説明力$$R^2$$はメキシコ67.6%・トルコ45.9%・韓国65.1%；5年物ビッド・アスク中央値は全期間(10, 30, 10)bpsから後半(5, 12, 8)bpsへ低下 |

---

## 3. モデルが整理している点 {#sec3}

- **回収率慣行（75%）と推定値・複数イベントの整理**：ソブリンCDSの4種信用イベントを総強度$$\lambda_t^{\mathbb{Q}}$$と加重平均損失率$$L_t^{\mathbb{Q}}$$に集約しつつ、市場慣行の$$L^{\mathbb{Q}}=0.75$$と非制約最尤推定値（メキシコ・トルコで約0.23、韓国で約0.83）の違いを整理している。
- **測度変換パラメータとリスクプレミアムの分離**：$$\ln\lambda_t^{\mathbb{Q}}$$の$$\mathbb{P}$$過程とアフィン市場価格のリスク$$\eta_t$$から$$\mathbb{Q}$$過程を導き、$$CDS_t(M)$$と$$CDS_t^{\mathbb{P}}(M)$$の比較によって$$\lambda^{\mathbb{Q}}$$の変動リスクに対するプレミアム$$CRP_t(M)$$を定義している。
- **代替拡散仕様・金利・誤差相関に対するロバスト性の位置づけ**：対数正規モデルを平方根（アフィン）モデルや3/2乗モデル、確率的金利、系列相関する価格誤差と比較し、対数正規1ファクター枠組みの有効範囲と限界を整理している。

---

## 4. 対象外の現象 {#sec4}

### 4.1 論文が主張しないこと

- **原債券のRMVモデル単体での到達強度と損失率の完全分離**：市場価値比例回収（RMV）で積$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}}$$のみに依存するスプレッド（式(7)）から、$$\lambda_t^{\mathbb{Q}}$$と$$L^{\mathbb{Q}}$$を単独で識別できるとは主張していない。
- **CDS・債券スプレッドのみからの物理的デフォルト強度$$\lambda^{\mathbb{P}}$$の直接抽出**：スプレッドデータのみから物理測度下の実際のデフォルト到着強度$$\lambda^{\mathbb{P}}$$そのものを抽出できるとは主張していない（脚注20でJarrow, Lando & Yu (2005)やYu (2002)に言及）。
- **1年物CDSの局所的ミスプライシングやビッド・アスク変動の完全な構造的説明**：1ファクターモデルでは1年物契約のミスプライシングが残ることや、流動性・需給要因の詳細は今後の課題としている。
- **サンプル外・他新興国や2006年8月以降への無条件の一般化**：分析対象はメキシコ・トルコ・韓国の2001年3月〜2006年8月であり、他国や別時期でも同一のパラメータや相関が成り立つとまでは主張していない。

### 4.2 結論を支えている暗黙の仮定

| 暗黙の仮定 | 外すと何が変わるか | 原論文は検討しているか |
|---|---|---|
| 信用イベント発生時の回収率にリスクプレミアムがない（$$L^{\mathbb{Q}}=L^{\mathbb{P}}$$）および事後再編価値の差をイベント時損失として扱う（本記事による補足） | 損失率にリスクプレミアムや事後再編との差が入ると、推定される$$L^{\mathbb{Q}}$$や$$\lambda^{\mathbb{Q}}$$の水準・持続性の解釈が変わる | 第2節でムーディーズやCSFBの回収率・再編後価値の差に触れつつ、定数$$L^{\mathbb{Q}}$$を採用している |
| 物理測度下の対数強度過程が定常（$$\kappa^{\mathbb{P}} \gt 0$$）であり、小標本推定でも真のDGPの長期挙動を捉えられる（本記事による補足） | 推定された$$\kappa^{\mathbb{P}}$$の標準誤差が比較的大きい点や標本期間の長さに依存し、長期予測やCRP水準の安定性が変わる | モンテカルロ小標本分析（表IV）や後半標本推定（表IX）で小標本分布やレジーム変化を検討している |
| 最尤推定における価格誤差の条件付き分布が5年物ゼロ誤差・他満期ビッド・アスク比例正規で記述され、系列相関の影響は小さい（本記事による補足） | 誤差の系列相関や非線形な流動性コストがスプレッド水準や推定パラメータに強く影響する場合、最尤推定値や$$\sigma_{\epsilon}(M)$$が変わる | 脚注13で条件付き密度の分解を置き、第6節でAR(1)やビッド・アスク偏差への依存をメキシコで検証している |

### 4.4 未解決の問い・今後の課題

- **CDSオプション・インデックス・回収スワップとの統合分析**：CDSオプションやバスケット・インデックス商品、ソブリン回収スワップのデータを組み合わせることで、到達強度$$\lambda^{\mathbb{Q}}$$と損失率$$L^{\mathbb{Q}}$$の識別と構造理解をさらに深めること（第7節）。
- **流動性・需給要因の明示的モデリングと複数ファクター化**：1年物および10年物CDSの価格誤差やビッド・アスクスプレッドに現れる流動性・取引圧力要因をモデルに組み込むこと（第4節B・第7節）。
- **他ソブリン発行体・別期間における損失率とリスクプレミアムの挙動**：ブラジルやロシアなど他の主要ソブリンCDS市場や、異なる信用・流動性環境における推定結果の比較（脚注6・第7節）。

---

## 5. 主要文献・関連論文 {#sec5}

- **[原著]** Duffie, D., & Singleton, K. J. (1999). Modeling term structures of defaultable bonds. *The Review of Financial Studies*, 12(4), 687-720.
  - **位置づけ**: 縮約型クレジット・リスクモデルとRMV・RFVの回収率定式化の基礎を築いた先駆的論文。
- **[前提]** Lando, D. (1998). On Cox processes and credit risky securities. *Review of Derivatives Research*, 2(2/3), 99-120.
  - **位置づけ**: 二重確率（Cox）過程によるデフォルト到着と生存確率の割引表現を与える基盤研究。
- **[前提]** Duffie, D., Pedersen, L. H., & Singleton, K. J. (2003). Modeling credit spreads on sovereign debt: A case study of Russian bonds. *The Journal of Finance*, 58(1), 119-159.
  - **位置づけ**: ソブリン債スプレッドと信用イベント強度・回収率のモデリング枠組みを提供する先行研究。
- **[前提]** Duffie, D., & Singleton, K. J. (2003). *Credit Risk: Pricing, Measurement, and Management*. Princeton University Press.
  - **位置づけ**: CDSスプレッドの無裁定価格付け式や生存確率割引の標準的定式化を与える体系的文献。
- **[前提]** Longstaff, F. A., Mithal, S., & Neis, E. (2005). Corporate yield spreads: Default risk or liquidity? New evidence from the credit-default swap market. *The Journal of Finance*, 60(5), 2213-2253.
  - **位置づけ**: 社債スプレッドとCDSスプレッドを用いたクレジット・リスクおよび流動性要因の分析に連なる先行研究。
- **[後続]** Carr, P., & Wu, L. (2007). Theory and evidence on the dynamic interactions between sovereign credit default swaps and currency options. *Journal of Banking & Finance*, 31(8), 2383-2403.
  - **位置づけ**: ソブリンCDSスプレッドと通貨オプションボラティリティの動学的連動を分析した近接・後続研究。

---

## 付録：導出手順 {#appendix}

### A.0 構造図 {#a0}

```
[1.0 前提 (A1-A5)]
   ├─ A1, A2 ──→ 式(1)[CDS価格付け], 式(2)[総強度], 式(3)[加重平均損失率]
   ├─ A4     ──→ 式(4)[P対数正規], 式(5)[市場価格のリスク] ──→ 式(6)[Q対数正規]
   ├─ A1, A4 ──→ 式(7)[RMV], 式(8)[RFV線形分離], 式(9)[対数変換 X_t, Y_t]
   └─ 式(1)  ──→ 式(10)[疑似スプレッド CDS^P] ──→ 式(11)[CRP比率]
                                                        │
                                                        ▼
                                            [1.4 主要帰結 式(12)]
```

### A.1 使う道具 {#a1}

数値例は、[A.4 の表B](#examples) にある。

**T1 条件付き確率によるイベント重み分解（補った中間式）**

$$
\underbrace{P(\text{事象 }i\mid\text{イベント発生})}_{\text{種別iの条件付き発生率}}\qquad=\qquad\underbrace{\frac{\lambda_{i,t}^{\mathbb{Q}}}{\lambda_t^{\mathbb{Q}}}}_{\text{総強度に対する比率}}
$$

> （式の意図・補足）原論文が式(2)から式(3)へ移る際に暗黙に用いている条件付きイベント発生確率を明示した道具（本記事による補足）であり、A.2 Step 2 で使う。二重確率過程で同時発生確率がゼロのとき、イベント発生時刻における種別$$i$$の相対強度の比が条件付き重みとなる。

**T2 ギルサノフ変換によるドリフトの測度変換（補った中間式）**

$$
\underbrace{dB_t^{\mathbb{P}}}_{\mathbb{P}\text{ブラウン運動増分}}\qquad=\qquad\underbrace{\eta_t dt}_{\text{リスク価格ドリフト}}\qquad+\qquad\underbrace{dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{ブラウン運動増分}}
$$

> （式の意図・補足）市場価格のリスク$$\eta_t$$を用いて物理測度$$\mathbb{P}$$のブラウン運動増分とリスク中立測度$$\mathbb{Q}$$のブラウン運動増分を結びつける道具（本記事による補足）であり、A.2 Step 4 で使う。この関係式を式(4)と式(5)に代入することで、$$\mathbb{Q}$$測度下のドリフトパラメータ$$\kappa^{\mathbb{Q}}$$と$$\theta^{\mathbb{Q}}$$が導かれる。

**T3 対数線形変換によるOrnstein-Uhlenbeckパラメータの写像（補った中間式）**

$$
\underbrace{Y_t}_{\text{変換後対数変数}}\qquad=\qquad\underbrace{X_t}_{\text{元の対数変数}}\qquad+\qquad\underbrace{c}_{\text{定数シフト}}
$$

> （式の意図・補足）ガウスOU過程に従う状態変数$$X_t$$に定数$$c$$を足した$$Y_t = X_t + c$$が、平均回帰速度とボラティリティを変えずに長期平均だけを$$c$$だけシフトさせることを示す道具（本記事による補足）であり、A.3 Step 2 で使う。式(9)のパラメータ関係$$\kappa_y = \kappa_x$$、$$\sigma_y = \sigma_x$$、$$\theta_y = \theta_x + \ln(L^{\mathbb{Q}})$$の根拠となる。

### A.2 CDS価格付け・複数イベント・測度変換（式(1)〜(6)）の導出 {#a2}

数値例は、[A.4 の表B](#examples) にある。

**Step 1　半期払いプレミアム現価と偶発損失現価の均等化**〔使う仮定：A1, A3〕

$$
\underbrace{\frac{1}{2}CDS_t(M)\sum_{j=1}^{2M}E_t^{\mathbb{Q}}\left[e^{-\int_t^{t+0.5j}(r_s+\lambda_s^{\mathbb{Q}})ds}\right]}_{\text{半期払いプレミアム現価}}\qquad=\qquad\underbrace{(1-R^{\mathbb{Q}})\int_t^{t+M}E_t^{\mathbb{Q}}\left[\lambda_u^{\mathbb{Q}}e^{-\int_t^u(r_s+\lambda_s^{\mathbb{Q}})ds}\right]du}_{\text{損失支払い期待現価}}\tag{1}
$$

> （式の意図・補足）発行時スプレッド$$CDS_t(M)$$で契約価値がゼロになる無裁定条件をそのまま式(1)として置くステップである。割引率$$r_s+\lambda_s^{\mathbb{Q}}$$による生存割引と定数損失率$$1-R^{\mathbb{Q}}$$（A1）を用い、そのまま式(1)を得る。

**Step 2　4種信用イベントの総強度と加重平均損失率の定義**〔使う仮定：A1, A2〕

$$
\underbrace{\lambda_t^{\mathbb{Q}}}_{\text{4イベント総強度}}\qquad=\qquad\underbrace{\lambda_{\text{acc},t}^{\mathbb{Q}}+\lambda_{\text{fail},t}^{\mathbb{Q}}+\lambda_{\text{rest},t}^{\mathbb{Q}}+\lambda_{\text{repud},t}^{\mathbb{Q}}}_{\text{4種強度の和}}\tag{2}
$$

> （式の意図・補足）A2の4種イベントの同時発生確率ゼロから総到達強度を和で定義し、式(2)を得るとともにT1の条件付き重み$$\lambda_{i,t}^{\mathbb{Q}}/\lambda_t^{\mathbb{Q}}$$を各イベントの損失率$$L_{i,t}^{\mathbb{Q}}$$に掛けて式(3)へつなげるステップである。式(3)自体は第1.1節の独立式として記載している。

**Step 3　$$\mathbb{P}$$測度下での対数強度の拡散過程と市場価格のリスクの定式化**〔使う仮定：A4〕

$$
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{P}\text{対数強度変化}}\qquad=\qquad\underbrace{\kappa^{\mathbb{P}}(\theta^{\mathbb{P}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{P}\text{回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{P}}}_{\mathbb{P}\text{拡散項}}\tag{4}
$$

> （式の意図・補足）A4に基づき$$\ln\lambda_t^{\mathbb{Q}}$$の$$\mathbb{P}$$測度下での拡散過程を式(4)として置き、あわせて市場価格のリスク$$\eta_t = \delta_0 + \delta_1\ln\lambda_t^{\mathbb{Q}}$$（式(5)）を定義して次の測度変換へつなげるステップである。

**Step 4　$$\mathbb{Q}$$測度下でのドリフトと拡散項の導出（補った中間式）**〔使う仮定：A4〕

$$
\begin{aligned}
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{Q}\text{対数強度変化}} &= \underbrace{\left\{\kappa^{\mathbb{P}}\theta^{\mathbb{P}}-\delta_0\sigma_{\lambda^{\mathbb{Q}}}-\left(\kappa^{\mathbb{P}}+\delta_1\sigma_{\lambda^{\mathbb{Q}}}\right)\ln\lambda_t^{\mathbb{Q}}\right\}dt}_{\text{測度変換後のドリフト}} \\
&\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{拡散項}}
\end{aligned}\tag{13}
$$

> （式の意図・補足）式(4)と式(5)に道具T2（$$dB_t^{\mathbb{P}} = \eta_t dt + dB_t^{\mathbb{Q}}$$）を代入して整理した中間式（本記事による補足）であり、式(6)へつなげる。右辺の$$\ln\lambda_t^{\mathbb{Q}}$$の係数符号を反転させたものが$$\kappa^{\mathbb{Q}} = \kappa^{\mathbb{P}} + \delta_1\sigma_{\lambda^{\mathbb{Q}}}$$となり、定数項を$$\kappa^{\mathbb{Q}}$$で割ったものが$$\theta^{\mathbb{Q}}$$となる。

**Step 5　$$\mathbb{Q}$$測度下の対数正規拡散過程の確定**〔使う仮定：A4〕

$$
\underbrace{d\ln\lambda_t^{\mathbb{Q}}}_{\mathbb{Q}\text{対数強度変化}}\qquad=\qquad\underbrace{\kappa^{\mathbb{Q}}(\theta^{\mathbb{Q}}-\ln\lambda_t^{\mathbb{Q}})dt}_{\mathbb{Q}\text{回帰ドリフト}}\qquad+\qquad\underbrace{\sigma_{\lambda^{\mathbb{Q}}}dB_t^{\mathbb{Q}}}_{\mathbb{Q}\text{拡散項}}\tag{6}
$$

> （式の意図・補足）式(13)のドリフト項を$$\kappa^{\mathbb{Q}} = \kappa^{\mathbb{P}} + \delta_1\sigma_{\lambda^{\mathbb{Q}}}$$および$$\kappa^{\mathbb{Q}}\theta^{\mathbb{Q}} = \kappa^{\mathbb{P}}\theta^{\mathbb{P}} - \delta_0\sigma_{\lambda^{\mathbb{Q}}}$$（ただし$$\kappa^{\mathbb{Q}} \ne 0$$で$$\theta^{\mathbb{Q}}$$を定義）を用いて書き換え、式(6)を得るステップである。これによって$$\mathbb{Q}$$測度下でも対数正規OU過程の形が保たれ、第1.2節や第1.4節の分析へつながる。

**確認**

定数金利$$r_s = r$$、定数強度$$\lambda_s^{\mathbb{Q}} = \lambda^{\mathbb{Q}}$$、$$M=1$$の特殊ケースでは、式(1)の右辺は$$(1-R^{\mathbb{Q}})\lambda^{\mathbb{Q}}\int_t^{t+1}e^{-(r+\lambda^{\mathbb{Q}})(u-t)}du = L^{\mathbb{Q}}\frac{\lambda^{\mathbb{Q}}}{r+\lambda^{\mathbb{Q}}}\left(1-e^{-(r+\lambda^{\mathbb{Q}})}\right)$$となり、左辺の半期割引和$$\frac{1}{2}CDS_t(1)\left(e^{-0.5(r+\lambda^{\mathbb{Q}})}+e^{-(r+\lambda^{\mathbb{Q}})}\right)$$と等しいことから、割引和が大きくなるほど均衡スプレッド$$CDS_t(1)$$は小さくなることが確認できる。また、$$\delta_0=\delta_1=0$$のとき式(13)から$$\kappa^{\mathbb{Q}}=\kappa^{\mathbb{P}}$$、$$\theta^{\mathbb{Q}}=\theta^{\mathbb{P}}$$となり、式(6)は式(4)と一致する。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$M,\,CDS_t(M),\,R^{\mathbb{Q}},\,L^{\mathbb{Q}},\,r_s,\,\lambda_t^{\mathbb{Q}},\,\lambda_{i,t}^{\mathbb{Q}},\,L_{i,t}^{\mathbb{Q}},\,\kappa^{\mathbb{P}},\,\theta^{\mathbb{P}},\,\sigma_{\lambda^{\mathbb{Q}}},\,\delta_0,\,\delta_1$$ |
| 使う道具 | T1、T2 |

### A.3 RMVとRFVの識別・対数正規変換・CRP（式(7)〜(11)）の導出 {#a3}

数値例は、[A.4 の表B](#examples) にある。

**Step 1　RMVとRFVのスプレッド構造の比較**〔使う仮定：A1〕

$$
\underbrace{CDS_t}_{\text{RFVのCDSスプレッド}}\qquad=\qquad\underbrace{L^{\mathbb{Q}}}_{\text{損失率の線形倍率}}\qquad\underbrace{f(\lambda_t^{\mathbb{Q}})}_{\text{強度依存スプレッド関数}}\tag{8}
$$

> （式の意図・補足）RMVでスプレッドが積$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}}$$の関数$$g(\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}})$$となる式(7)に対し、式(1)とA1（$$L^{\mathbb{Q}}=1-R^{\mathbb{Q}}$$一定）からRFVでは$$L^{\mathbb{Q}}$$を前にくくり出した式(8)を得るステップである。これにより、到達強度と損失率の識別性の違いが明確になる。

**Step 2　対数変換状態$$X_t$$と$$Y_t$$の拡散過程の導出**〔使う仮定：A1, A4〕

$$
\begin{aligned}
\underbrace{dX_t}_{\text{対数強度の変化}} &= \underbrace{\kappa_x(\theta_x - X_t)dt}_{\text{対数強度の回帰ドリフト}} + \underbrace{\sigma_x dB_t}_{\text{対数強度の拡散項}} \\
\underbrace{dY_t}_{\text{対数積の変化}} &= \underbrace{\kappa_y(\theta_y - Y_t)dt}_{\text{対数積の回帰ドリフト}} + \underbrace{\sigma_y dB_t}_{\text{対数積の拡散項}}
\end{aligned}\tag{9}
$$

> （式の意図・補足）$$X_t = \ln(\lambda^{\mathbb{Q}})$$と$$Y_t = \ln(L^{\mathbb{Q}}\lambda^{\mathbb{Q}}) = X_t + \ln(L^{\mathbb{Q}})$$に道具T3（定数シフト$$c = \ln(L^{\mathbb{Q}})$$）を適用し、式(9)の連立拡散過程とパラメータ関係$$\kappa_y = \kappa_x$$、$$\sigma_y = \sigma_x$$、$$\theta_y = \theta_x + \ln(L^{\mathbb{Q}})$$を得るステップである。$$y_t$$とそのパラメータを固定したときに$$L^{\mathbb{Q}}$$が$$\theta_x$$へ与える影響を分析する基礎となる。

**Step 3　疑似CDSスプレッド$$CDS_t^{\mathbb{P}}(M)$$とCRP比率$$CRP_t(M)$$の導出**〔使う仮定：A1, A3, A4〕

$$
\underbrace{CRP_t(M)}_{\text{CRP比率}}\qquad\equiv\qquad\underbrace{\frac{CDS_t(M) - CDS_t^{\mathbb{P}}(M)}{CDS_t^{\mathbb{P}}(M)}}_{\text{疑似スプレッドに対する超過率}}\tag{11}
$$

> （式の意図・補足）式(1)の$$\mathbb{Q}$$期待値を$$\mathbb{P}$$期待値に置き換えて式(10)の疑似スプレッド$$CDS_t^{\mathbb{P}}(M)$$を作り、実際のスプレッド$$CDS_t(M)$$との差を$$CDS_t^{\mathbb{P}}(M)$$で割って式(11)の$$CRP_t(M)$$を得るステップである。リスクプレミアムの相対的大きさを期間構造や他指標と比較できるようにする。

**確認**

$$L^{\mathbb{Q}}=1$$（全損）かつ定数$$c = \ln(1) = 0$$のとき、道具T3より$$Y_t = X_t$$および$$\theta_y = \theta_x$$となり、式(9)の2本の拡散過程は同一の式となる。また、リスクプレミアムがなく$$CDS_t(M) = CDS_t^{\mathbb{P}}(M) \gt 0$$のとき、式(11)より$$CRP_t(M) = 0$$となることが確認できる。

| 入力・使う道具 | 内容 |
|---|---|
| 入力 | $$L^{\mathbb{Q}},\,\lambda_t^{\mathbb{Q}},\,y_t,\,X_t,\,Y_t,\,\kappa_x,\,\theta_x,\,\sigma_x,\,\kappa_y,\,\theta_y,\,\sigma_y,\,CDS_t(M),\,CDS_t^{\mathbb{P}}(M)$$ |
| 使う道具 | T3 |

### A.4 共通基準設例と全数式の具体的計算 {#examples}

以下の基準設例値を用いて、全数式の具体的計算を行う。（基準値の出どころ：本記事による補足）

| 記号・項目 | 意味 | 基準設例値 |
|---|---|---|
| $$M$$ | 契約満期（年）。入力パラメータ | $$M = 1$$ |
| $$r_s,\ r$$ | 無リスク金利（年率）。入力パラメータ | $$r_s = r = 0.0400$$ |
| $$L^{\mathbb{Q}}$$ | リスク中立損失率（$$1-R^{\mathbb{Q}}$$）。入力パラメータ | $$L^{\mathbb{Q}} = 0.7500$$ |
| $$R^{\mathbb{Q}}$$ | リスク中立回収率（$$1-L^{\mathbb{Q}}$$）。入力パラメータ | $$R^{\mathbb{Q}} = 0.2500$$ |
| $$\lambda_{\text{acc},t}^{\mathbb{Q}},\,\lambda_{\text{fail},t}^{\mathbb{Q}},\,\lambda_{\text{rest},t}^{\mathbb{Q}},\,\lambda_{\text{repud},t}^{\mathbb{Q}}$$ | 4種イベントの$$\mathbb{Q}$$到達強度（年率）。入力パラメータ | $$0.0020,\,0.0040,\,0.0120,\,0.0020$$ |
| $$L_{\text{acc},t}^{\mathbb{Q}},\,L_{\text{fail},t}^{\mathbb{Q}},\,L_{\text{rest},t}^{\mathbb{Q}},\,L_{\text{repud},t}^{\mathbb{Q}}$$ | 4種イベントの損失率。入力パラメータ | $$0.6000,\,0.8000,\,0.7500,\,0.8000$$ |
| $$\kappa^{\mathbb{P}},\,\theta^{\mathbb{P}},\,\sigma_{\lambda^{\mathbb{Q}}}$$ | $$\mathbb{P}$$対数強度過程のパラメータ（年率換算）。入力パラメータ | $$\kappa^{\mathbb{P}}=1.0000,\,\theta^{\mathbb{P}}=-4.0000,\,\sigma_{\lambda^{\mathbb{Q}}}=0.5000$$ |
| $$\delta_0,\,\delta_1$$ | 市場価格のリスクの切片・傾き。入力パラメータ | $$\delta_0 = -0.4000,\ \delta_1 = -0.2000$$ |
| $$y_t$$ | 損失・強度積（年率換算）。入力パラメータ | $$y_t = 0.0150$$ |
| $$dt,\ dB_t^{\mathbb{P}},\,dB_t^{\mathbb{Q}},\,dB_t$$ | 微小時間とブラウン運動増分（仮設）。入力パラメータ | $$dt=0.0100,\,dB_t^{\mathbb{P}}=dB_t^{\mathbb{Q}}=dB_t=0.0500$$ |
| $$CDS_t(1)^{\text{P}}$$ | 基準設例における1年物疑似CDSスプレッド。入力パラメータ（仮設） | $$CDS_t(1)^{\text{P}} = 0.0120$$ |
| $$\lambda_t^{\mathbb{Q}}$$ | 式(2)から導かれる総リスク中立強度 | $$\lambda_t^{\mathbb{Q}} = 0.0200$$ |
| $$L_t^{\mathbb{Q}}$$ | 式(3)から導かれる加重平均損失率 | $$L_t^{\mathbb{Q}} = 0.7500$$ |
| $$\eta_t$$ | 式(5)から導かれる市場価格のリスク | $$\eta_t = 0.3826$$ |
| $$\kappa^{\mathbb{Q}},\,\theta^{\mathbb{Q}}$$ | 式(6)の定義から導かれる$$\mathbb{Q}$$パラメータ | $$\kappa^{\mathbb{Q}} = 0.9000,\ \theta^{\mathbb{Q}} = -4.2222$$ |
| $$CDS_t(1)$$ | 式(1)（定数$$r,\lambda^{\mathbb{Q}}$$近似）から導かれる1年物スプレッド | $$CDS_t(1) = 0.0151$$ |
| $$X_t,\,Y_t$$ | 基準強度$$\lambda_t^{\mathbb{Q}}=0.0200$$と積$$y_t=0.0150$$の対数 | $$X_t = -3.9120,\ Y_t = -4.1997$$ |
| $$\kappa_x,\,\theta_x,\,\sigma_x$$ | $$X_t$$の基準パラメータ（式(9)の対比用） | $$\kappa_x=1.0000,\,\theta_x=-3.9120,\,\sigma_x=0.5000$$ |
| $$\kappa_y,\,\theta_y,\,\sigma_y$$ | 式(9)から導かれる$$Y_t$$のパラメータ | $$\kappa_y=1.0000,\,\theta_y=-4.1997,\,\sigma_y=0.5000$$ |
| $$CRP_t(1)$$ | 式(11)から導かれる1年物CRP比率 | $$CRP_t(1) = 0.2549$$ |

**表A：本文の式の計算**

| 式 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| (1) | $$0.5\times CDS_t(1)\times(e^{-0.03}+e^{-0.06}) = 0.75\times 0.02\times\frac{1-e^{-0.06}}{0.06}$$ | $$CDS_t(1) = 0.0151$$ | 生存割引和0.9562と損失現価0.0146からスプレッド0.0151が導かれた |
| (2) | $$\lambda_t^{\mathbb{Q}} = 0.0020+0.0040+0.0120+0.0020$$ | $$\lambda_t^{\mathbb{Q}} = 0.0200$$ | 4種イベント強度の合計が総到達強度0.0200となり合算の意図どおり |
| (3) | $$L_t^{\mathbb{Q}} = \frac{0.002}{0.02}(0.60)+\frac{0.004}{0.02}(0.80)+\frac{0.012}{0.02}(0.75)+\frac{0.002}{0.02}(0.80)$$ | $$L_t^{\mathbb{Q}} = 0.7500$$ | イベント比率で加重平均した損失率が0.7500となり加重平均の意図どおり |
| (4) | $$d\ln\lambda_t^{\mathbb{Q}} = 1.0(-4.0-(-3.9120))(0.01) + 0.5(0.05)$$ | $$d\ln\lambda_t^{\mathbb{Q}} = 0.0241$$ | 平均回帰ドリフト$$-0.0009$$と拡散項0.0250の和が0.0241となった |
| (5) | $$\eta_t = -0.4000 + (-0.2000)\times(-3.9120)$$ | $$\eta_t = 0.3824$$ | 切片$$-0.4000$$と対数強度比例項0.7824の和が0.3824となった |
| (6) | $$d\ln\lambda_t^{\mathbb{Q}} = 0.90(-4.2222-(-3.9120))(0.01) + 0.5(0.05)$$ | $$d\ln\lambda_t^{\mathbb{Q}} = 0.0222$$ | $$\mathbb{Q}$$パラメータでの変化量が0.0222となり測度変換の意図どおり |
| (7) | $$CDS_t^{\text{RMV}} = g(0.0200\times 0.7500) = g(0.0150)$$ | $$g(0.0150)$$（関数形は非特定） | 積$$\lambda_t^{\mathbb{Q}} L^{\mathbb{Q}} = 0.0150$$のみに依存する形が示された |
| (8) | $$CDS_t = 0.7500 \times f(0.0200)$$ | $$0.7500 \times f(0.0200)$$ | 損失率0.7500が倍率として外に出る線形分離の形が確認できた |
| (9) | $$dX_t = 1.0(-3.9120-(-3.9120))(0.01)+0.5(0.05)$$、$$dY_t = 1.0(-4.1997-(-4.1997))(0.01)+0.5(0.05)$$ | $$dX_t = 0.0250,\ dY_t = 0.0250$$ | 定常点での微小変化が両式とも0.0250となり同一拡散性が確認できた |
| (10) | $$CDS_t^{\mathbb{P}}(1) = 0.0120$$（仮設入力として設定） | $$CDS_t^{\mathbb{P}}(1) = 0.0120$$ | 基準となる$$\mathbb{P}$$側疑似スプレッド0.0120が設定された |
| (11) | $$CRP_t(1) = (0.01506 - 0.0120) / 0.0120$$ | $$CRP_t(1) = 0.2549$$ | 実際スプレッドが疑似スプレッドを25.49%上回るプレミアム率が算出された |
| (12) | $$CDS_t = 0.75 f(\lambda_t^{\mathbb{Q}})$$、$$d\ln\lambda_t^{\mathbb{Q}} = 0.0222$$、$$CRP_t(1) = 0.2549$$ | 上記3値の一致を確認 | 識別分離・$$\mathbb{Q}$$動学・CRP比率の3要素が同一基準で整合した |

**表B：付録の道具と導出の式の計算**

| 対象 | 代入計算 | 結果 | 備考 |
|---|---|---|---|
| T1 条件付き確率によるイベント重み分解 | 重み比$$0.0120/0.0200$$ | $$0.6000$$ | リストラの重みが0.6000となり条件付き比率の定義が確認できた |
| T2 ギルサノフ変換によるドリフトの測度変換 | $$dB_t^{\mathbb{P}} = 0.3824(0.01) + 0.0500$$ | $$dB_t^{\mathbb{P}} = 0.0538$$ | リスク価格項0.0038を加えた$$\mathbb{P}$$増分0.0538が導かれた |
| T3 対数線形変換によるOUパラメータ写像 | $$Y_t = -3.9120 + \ln(0.7500)$$ | $$Y_t = -4.1997$$ | 定数シフト$$\ln(0.75)=-0.2877$$により$$Y_t=-4.1997$$が得られた |
| A.2 Step 1（式(1)） | 左辺$$0.5(0.01506)(0.9704+0.9418)$$と右辺$$0.75(0.02)(1-e^{-0.06})/0.06$$ | 両辺が$$0.0146$$で一致 | プレミアム現価と損失現価が0.0146で一致し均衡条件が確認できた |
| A.2 Step 2（式(2)） | $$\lambda_t^{\mathbb{Q}} = 0.0020+0.0040+0.0120+0.0020$$ | $$\lambda_t^{\mathbb{Q}} = 0.0200$$ | 4要素の和が0.0200となり総強度の定義が数値で実現した |
| A.2 Step 3（式(4)） | $$d\ln\lambda_t^{\mathbb{Q}} = 1.0(-4.0-(-3.9120))(0.01)+0.5(0.05)$$ | $$d\ln\lambda_t^{\mathbb{Q}} = 0.0241$$ | 基準パラメータでの$$\mathbb{P}$$対数強度変化0.0241が計算された |
| A.2 Step 4（式(13)） | $$\{1.0(-4.0)-(-0.40)(0.50)-(1.0+(-0.20)(0.50))(-3.9120)\}(0.01)+0.5(0.05)$$ | $$d\ln\lambda_t^{\mathbb{Q}} = 0.0222$$ | 測度変換を代入した中間式が0.0222となり次ステップへつながった |
| A.2 Step 5（式(6)） | $$d\ln\lambda_t^{\mathbb{Q}} = 0.90(-4.2222-(-3.9120))(0.01)+0.5(0.05)$$ | $$d\ln\lambda_t^{\mathbb{Q}} = 0.0222$$ | 式(13)の0.0222と完全一致しパラメータ写像が確認できた |
| A.2 確認 | 定数$$r,\lambda^{\mathbb{Q}}$$での式(1)の左辺・右辺および$$\delta_0=\delta_1=0$$での$$\kappa^{\mathbb{Q}},\theta^{\mathbb{Q}}$$ | 両辺0.0146一致、$$\kappa^{\mathbb{Q}}=1.0,\theta^{\mathbb{Q}}=-4.0$$ | 特殊ケースで価格付け恒等式と測度一致が数値で確認できた |
| A.3 Step 1（式(8)） | $$L^{\mathbb{Q}} \times f(\lambda_t^{\mathbb{Q}}) = 0.7500 \times f(0.0200)$$ | $$0.7500 \times f(0.0200)$$ | 損失率0.7500が線形倍率として分離される形が確認できた |
| A.3 Step 2（式(9)） | $$dX_t = 0.0250$$、$$dY_t = 0.0250$$（$$\kappa_y=\kappa_x=1.0,\ \sigma_y=\sigma_x=0.5$$） | 両変化とも$$0.0250$$で一致 | 対数シフト後も拡散・回帰構造が整合することが確認できた |
| A.3 Step 3（式(11)） | $$(0.01506 - 0.0120) / 0.0120$$ | $$CRP_t(1) = 0.2549$$ | 疑似スプレッド0.0120に対する超過率0.2549が導かれた |
| A.3 確認 | $$L^{\mathbb{Q}}=1$$でのシフト$$\ln(1)=0$$と$$CDS_t(1)=CDS_t^{\mathbb{P}}(1)$$での$$CRP_t(1)$$ | シフト0、$$CRP_t(1)=0.0000$$ | 境界ケースでシフトゼロとプレミアムゼロが数値で確認できた |

> 設例の読み方：A.2 Step 1・確認の価格付け等式（0.0146で一致）、A.2 Step 4・5の測度変換式（0.0222で一致）、A.3 Step 2・確認の対数変換関係を数値検算しており、微小ショック増分（$$dt, dB_t^{\mathbb{P}}, dB_t^{\mathbb{Q}}, dB_t$$）と疑似スプレッド$$CDS_t(1)^{\text{P}}$$は基準設例のための仮設値を用いている。

### A.5 サージェント12の教訓による総合レビュー {#sargent-review}

（本記事による評価。原論文の主張ではない）

| 教訓 | 判定 | 論文での現れ方（根拠） | 確認すべき点 |
|---|---|---|---|
| L1 実行可能性 | 整合 | 無裁定価格付けと生存割引でスプレッドを定義（A1、式(1)） | 決済時の最安引渡し債券や流動性制約の影響 |
| L2 トレードオフ | 整合 | 定数損失率と到達強度のトレードオフと感度分析（A1、式(8)、式(9)） | 損失率の景気循環変動を排した妥当性 |
| L3 私的情報 | 該当なし | 市場スプレッドから到達強度と損失率を推定（式(1)、式(8)） | 私的情報や非対称情報の明示的欠如 |
| L4 誘因への反応 | 該当なし | 投資家のリスク選好による測度変換のみ扱う（A4、式(5)、式(11)） | 発行体や投資家の行動変化の明示的欠如 |
| L5 平等と効率 | 該当なし | 再分配や効率性の厚生評価は対象外（式(1)、式(11)） | 厚生指標を扱わない価格付けモデルである点 |
| L6 均衡 | 整合 | 無裁定条件と測度変換下の期待値一致で定式化（式(1)、式(6)、式(10)） | 流動性需給やビッド・アスクの均衡要因 |
| L7 約束の信憑性 | 該当なし | 政策ルールやコミットメントの動学は対象外（A2、式(2)） | 否認・リストラの背後にある政府の誘因 |
| L8 政府・有権者の誘因 | 該当なし | 信用イベントを強度過程として外生的に扱う（A2、式(2)） | 政治・財政ショックを外部イベントとして扱う点（本記事による補足） |
| L9 世代間の費用移転 | 該当なし | 世代別配分や世代間移転の記述はない（式(1)、式(11)） | 債務再編や償還期限構造と負担配分 |
| L10 政府支出の最終負担 | 該当なし | 財政支出や税・債務ファイナンスの制約はない（A1、式(1)） | 対外債務返済の財源制約を明示しない点 |
| L11 ただ乗り | 該当なし | 公共財や共有財源のフリーライダー問題は対象外（式(2)、式(3)） | 複数債権者間の再編交渉や協調問題 |
| L12 価格の情報集約 | 緊張 | 期間構造のスプレッドが信用・リスク情報を集約（式(1)、式(11)） | 1年物スプレッドの流動性・需給歪みの残存（A5） |

**総合評価**：整合 3件／緊張 1件／該当なし 8件。本モデルの結論に最も効く教訓はL12（価格の情報集約）、L2（トレードオフ）、およびL1（実行可能性）である。ソブリンCDSの期間構造が到達強度と損失率・リスクプレミアムの情報を集約する枠組みである一方、1年物契約に流動性・需給要因が入り込む点（L12の緊張）や、RFVのもとで到達強度と損失率のトレードオフがどの程度識別されるか（L2）が結論の解釈に直結する。

### A.6 著者について

**Jun Pan（ジュン・パン）**
- **アカデミックな経歴**: マサチューセッツ工科大学（MIT）スローン経営大学院ファイナンス講座教授（NBERリサーチ・アソシエイト）。スタンフォード大学でPh.D.を取得。
- **主要な研究分野**: 資産価格付け、クレジット・リスク、ボラティリティとデリバティブ市場、ソブリン・新興国市場、金融市場の流動性とリスクプレミアム。
- **評判・学術的貢献**: 信用リスクおよびボラティリティ・リスクプレミアムの実証・理論研究で高い評価を受け、*Journal of Finance*、*Review of Financial Studies*、*Journal of Financial Economics* などのトップジャーナルに多数の論文を発表している。

**Kenneth J. Singleton（ケネス・J・シングルトン）**
- **アカデミックな経歴**: スタンフォード大学経営大学院（GSB）ファイナンス講座名誉教授・教授（NBERリサーチ・アソシエイト）。ウィスコンシン大学マディソン校でPh.D.を取得。
- **主要な研究分野**: 期間構造モデル、アフィン項構造モデル、縮約型クレジット・リスクとソブリン債務スプレッド、計量経済学・資産価格付け。
- **評判・学術的貢献**: Darrell Duffieらとの共同研究を含む項構造・クレジット・リスクモデルの開拓者であり、中央銀行・金融機関の金利・信用リスク分析や学術界に広く影響を与えている。

---

**© 2008 Jun Pan and Kenneth J. Singleton**. 本記事は Pan & Singleton (2008) の数理モデルを整理・解説する目的で作成されたものであり、原論文の著作権は該当する権利者および出版社に帰属します。
{% endraw %}