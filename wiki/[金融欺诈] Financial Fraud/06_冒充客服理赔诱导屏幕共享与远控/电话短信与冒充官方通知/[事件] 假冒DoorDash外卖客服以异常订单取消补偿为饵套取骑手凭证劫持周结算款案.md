# [事件] 假冒DoorDash外卖客服以异常订单取消补偿为饵套取骑手凭证劫持周结算款案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 外卖平台客服冒充（Impersonation & Account Takeover）/ 异常订单社工诱骗
* **活跃时间与地区**：2026 年 5 月（来源为 DoorDash 澳大利亚 Dasher Central 官方安全通报 · 原文未披露具体发案数量与涉案总金额）
* **涉事软件与样本**：冒充平台与机构为 DoorDash、DoorDash Support（DoorDash 客服）；受影响应用为 Dasher 骑手端应用（Dasher app）；诱骗交互载体涵盖应用内订单联系通道、陌生外部链接（unfamiliar link）及手机短信一次性验证码（verification code）；原文未披露具体钓鱼域名或恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：异常订单投放与目标骑手锁定

* **行为序列与强迫交互**：
  1. 攻击者先在 DoorDash 平台下达一笔异常配送订单（unusual offer），借此精准绑定处于配送高峰期或正在忙碌接单的在途骑手（Dasher）。
  2. 一旦骑手接受该笔异常订单，攻击者便获得通过平台订单通讯链路直接触达该骑手的入口，同时利用骑手配送途中的时间压力与防备心理松懈制造可乘之机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冒充 DoorDash 客服通过应用内通道制造危机并抛出补偿诱饵

* **行为序列与强迫交互**：
  1. 骑手接单后不久，攻击者通过 DoorDash 应用内的联系通道主动接触骑手，自称是 `DoorDash Support`（DoorDash 官方客服人员）。
  2. 假客服刻意制造配送途中的混乱与紧迫感，谎称当前订单存在严重异常或骑手账号处于风险状态——常见借口包括该订单系错误下单（placed by mistake）、系使用被盗信用卡/银行卡支付（paid for with a stolen card），或必须立即取消该订单（needs to be canceled right away）。
  3. 为迫使骑手停止操作并听从指挥，假客服一面要求骑手立即结束当前配送班次（end your dash）并以“可能面临平台处罚（penalties）”进行施压，一面承诺将为骑手已耗费的时间发放补偿金（compensation for your time）作为正向诱饵。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（DoorDash 官方安全通报披露）】**
> * 假冒 `DoorDash Support` 的人员通过应用内联系通道告知骑手：其所接订单存在问题，或声称骑手账户面临风险（claim there’s a problem with an offer, or say your account is at risk）；具体谎称该订单系误下、使用被盗卡片支付或必须立即取消，并要求骑手结束当前配送班次，同时以处罚相威胁或承诺给予误工时间补偿。

#### 阶段 3：发送陌生链接并施压索取登录密码与手机验证码

* **行为序列与强迫交互**：
  1. 在通过紧急订单取消与处罚/补偿双重话术压迫骑手快速反应、阻止其停下来核实情况后，攻击者切入核心目的：向骑手发送一个陌生外部链接（unfamiliar link），或直接在沟通中索要关键认证信息。
  2. 攻击者以核验身份、处理订单取消或发放时间补偿为由，要求骑手提供发送至其手机的一次性验证码（verification code）、账户登录密码（password）以及其他账户敏感详情（other account details）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（DoorDash 官方安全通报披露）】**
> * 攻击者向骑手施压要求立即采取行动（pressures you to act immediately），发送陌生链接并索要发送至骑手手机的验证码（verification code sent to your phone）、账户密码（password）及其他账户敏感信息（other account details）。

#### 阶段 4：接管骑手账户、篡改收款银行卡与转移收益

* **行为序列与强迫交互**：
  1. 骑手一旦泄露登录密码或手机一次性验证码，攻击者即可绕过防护直接登录并全面控制该骑手的 Dasher 账户。
  2. 攻击者随即在账户后台篡改绑定的收款银行信息（banking information），将骑手账户内的待结算配送收益（earnings）定向转走，并更改账户凭据将原骑手彻底锁在账号之外（lock you out）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How to spot scams and protect your Dasher account - DoorDash Official Blog](https://dasher.doordash.com/en-au/blog/dx-account-takeovers-fraud-protection)
