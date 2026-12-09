# [事件] 肯尼亚仿冒M-Pesa错转短信与USSD指令交互诱导反向转账

* **攻击类型**：金融欺诈（仿冒 M-PESA 入账短信 `"Fake/old M-PESA message"`、USSD 拨号指令欺诈 `"M-PESA USSD fraud"`、假撤回指令 `"Fake reversal instructions"`、冒充 Safaricom 员工 `"Impersonating Safaricom staff"` 及 SIM 卡劫持 `"Sim swap fraud"`）
* **活跃时间与地区**：2024-02 – 2026-12（Safaricom 反诈预警中心持续披露，官方防骗指南页面最近访问核验于 2026-12-08） · 肯尼亚 · Safaricom 持续针对全网移动用户发布预警，覆盖个人号码伪造入账短信、假冒客服致电诱导拨打 `*33*0000*` 类控制代码、虚构“号码重复注册（double registration）”恐吓、SIM 换卡窃密及假中奖/假贷款/假救济金预付欺诈。
* **涉事软件与样本**：受仿冒与涉诈交互通道（M-PESA 移动钱包菜单、USSD 拨号盘指令 `*33*0000*`、Safaricom App 一次性认证码、ATM 取现码 `ATM withdrawal code`、SIM 卡工具包/通道、伪造 Safaricom 品牌域名链接及仿冒社交媒体账号；注：Safaricom 官方正版来电号码仅限 `0722000000`，正版 M-PESA 短信发送方为 `"M-PESA"` 而非个人手机号，官方垃圾/涉诈短信举报短号为 `333`，错转核验短号为 `456`，名下号码查询代码 `*106#`，防未经本人到场换卡保护代码 `*100*100#`，新号身份证注册确认短信来自 `707`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（个人号码发送假到账短信，或冒充官方/发奖方来电发信）

* **行为序列与强迫交互**：
  1. **个人手机号伪造 M-PESA 到账短信**：骗子不使用官方 `"M-PESA"` 通道，而是直接用普通客户手机号向目标发送高仿 M-PESA 入账短信或转发旧交易短信，制造“收到他人误转资金”的错觉。
  2. **冒充 Safaricom 员工恐吓“重复注册”**：诈骗分子使用非官方号码致电受害者，冒充 Safaricom 员工声称受害者手机号存在“重复注册（double registration）”问题，威胁若不配合处理将被停机封号（Safaricom 官方明确指出并不存在所谓“double registration”）。
  3. **“过于美好”的短信诱饵或威胁恐吓**：通过未知号码群发中奖通知、高额现金/救济金发放（fake relief payments）、虚假贷款（fake loans）、虚假工作机会（fake job opportunities）或直接发送威胁恐吓短信，诱导受害者回联。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术：普通号码假冒 M-PESA 错转短信与退款请求】**
> * 诈骗分子先由普通个人号码发送仿冒或陈旧的 M-PESA 入账短信，随即致电受害者谎称误转了资金，要求受害者立即通过转账“退款（refund）”。
>
> **【原文转述话术：虚构“号码重复注册”威胁与虚假福利诱饵】**
> * 冒充 Safaricom 人员在通话中向受害者施压，称其手机号码存在 `"double registration"` 风险并威胁中断其通信服务；另类短信诱饵则向受害者宣称已中奖、可获现金援助，或需先转账才能解锁奖金、贷款、工作或救济金（`"unlock prizes, loans, jobs, relief"`）。

#### 阶段 2：诱导进入与交互引导（指令进入 M-PESA 转账菜单、拨打 `*33*0000*` 类代码或赴代理点）

* **行为序列与强迫交互**：
  1. **通话中诱导拨打恶意 USSD / 功能控制代码**：冒充 Safaricom 客服的骗子在电话中逐步口头指导受害者在手机拨号盘按下特定代码序列（如 Safaricom FAQ 举证的 `*33*0000*` 等指令），声称用于解除线路封锁、消除重复注册或配合系统操作。
  2. **催促进入 M-PESA 菜单办理所谓“错转退回”**：假错转来电者以急切语气催促受害者不要挂断电话、立即打开 M-PESA 菜单按其报出的号码和步骤操作退款，刻意打断受害者核实真实余额的动作。
  3. **诱导前往最近 M-Pesa 代理点或点击仿冒品牌链接**：部分话术进一步指引受害者前往最近的 M-Pesa 代理点办理“撤回”，以便借用受害者号码冒充客服欺诈代理商；或诱导点击仿冒 Safaricom 品牌域名与假冒社交主页（fake Safaricom branded online links/websites/pages）。
* **真实诱骗原话 / 界面文案**：

> **【欺诈诱导拨号指令原码】**
> * `*33*0000*`（冒充 Safaricom 来电者在通话中直接向受害者口头下达的拨号盘输入指令示例，诱导执行后可导致线路被封锁或向骗子汇出资金）
>
> **【原文转述话术：假客服指令赴代理点或催促 M-PESA 退款】**
> * 诈骗分子冒充 Safaricom 客服要求受害者按其通话指示按键或前往最近 M-Pesa 代理点完成所谓的撤回交易（reversal transaction）。

#### 阶段 3：端内强迫交互与凭据输入（诱骗输入 M-PESA PIN、索取 SIM 密码与 OTP 验证码）

* **行为序列与强迫交互**：
  1. **M-PESA / USSD 界面诱导输入 PIN 确认**：受害者在未核实个人真实账户余额的情况下，进入手机 M-PESA 钱包转账界面或 USSD 交互确认框，在对方催促下输入个人 M-PESA PIN 码完成授权。
  2. **套取多重身份凭据与一次性验证码**：冒充 Safaricom 员工的诈骗分子还在通话或钓鱼页中索要受害者的个人敏感信息（身份证号、出生日期、全名、住址）、M-PESA PIN、SIM 密码（SIM passcodes）、账户密码、通话记录、M-PESA 余额、ATM 取现码（ATM withdrawal code）以及 Safaricom App 一次性认证码（authentication code）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术：套取 PIN、SIM 密码与一次性认证码】**
> * 冒充 Safaricom 工作人员的施害方以核验或处理账户为名，在通话中要求受害者提供 M-PESA PIN、SIM passcodes、密码、身份证号、出生日期、全名、地址、通话记录、账户余额、ATM 取现码或 Safaricom App 认证码。

#### 阶段 4：窃密、盗刷与收割（反向转账盗空钱包、线路锁死与 SIM 换卡接管）

* **行为序列与强迫交互**：
  1. **账户资金直接反向转出**：一旦受害者在 USSD 或 M-PESA 界面输入 PIN 码确认，原本并未真实收款（仅有假短信）的受害者会将自身钱包内的真实余额直接反向转入诈骗分子账户（`"send money to a conman"`）。
  2. **手机线路被封锁或遭遇 SIM 卡劫持**：执行 `*33*0000*` 等恶意拨号指令后可能导致受害者通信线路被锁（`"block your line"`）；一旦骗子同时获取身份证信息、SIM 密码及一次性认证码，即可进一步实施 SIM 卡换卡攻击（SIM swap fraud）或冒用受害者身份注册新号码，彻底接管移动支付与关联银行/社交账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [M-PESA Fraud | ATM Fraud | Fake Reversal SMS (Safaricom)](https://www.safaricom.co.ke/fraud-awareness/m-pesa-fraud)
  * [Tips For Staying Safe | Official Safaricom Contacts (Safaricom)](https://www.safaricom.co.ke/fraud-awareness/tips-tricks)
* [Safaricom Fraud Awareness: Fake Reversal Instructions](https://www.safaricom.co.ke/fraud-awareness/m-pesa-fraud/fake-reversal-instructions)
* [Kenyan Wallstreet: Safaricom M-Pesa Fraud Crackdown](https://kenyanwallstreet.com/safaricom-recovers-k-sh953-million-amid-m-pesa-fraud-crackdown)
