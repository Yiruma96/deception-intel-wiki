# [事件] 哈萨克斯坦国家收入局与金融监管局通报假冒Kaspi税务欠款弹窗与伪基站积分兑换钓鱼案

* **攻击类型**：金融欺诈 · 仿冒银行税务欠款通知一键免密扣款 × 车载伪基站短信（SMS Blaster）仿冒银行与运营商积分兑换钓鱼
* **活跃时间与地区**：2023 年 11 月（西哈萨克斯坦州国家收入局通报假冒 Kaspi 税务欠款通知） – 2026 年 4 月（金融监管部门通报区域性打击 SMS Blaster 伪基站黑客团伙） · 哈萨克斯坦（含西哈萨克斯坦州等地区） · 车载伪基站单台每小时可群发约 10 万条钓鱼短信（其他总涉案金额及受害人数原文未披露）
* **涉事软件与样本**：被仿冒移动应用与品牌包括 **JSC "Kaspi Bank"**、**Halyk Bank（人民银行）** 及本地电信运营商（官方核验渠道对比提及 **e-Salyq Azamat**）；作案硬件载体为车载伪基站（SMS Blaster，利用 2G 网络降级强发仿冒短信）；原文未披露具体钓鱼域名、APK 包名、C2 地址或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双渠道投递假冒税务欠款通知或伪基站积分兑换短信

* **行为序列与强迫交互**：
  1. **分支一（假冒 Kaspi Bank 税务欠款通知，2023 年 11 月通报）**：诈骗分子在社交网络扩散并假冒 Kaspi Bank 移动应用，向纳税人投递伪造的税务义务履行消息（虚假欠税催缴通知），声称用户存在待缴税务欠款账单。
  2. **分支二（车载伪基站 SMS Blaster 积分兑换短信，2026 年 4 月通报）**：黑客团伙驾驶搭载伪基站设备的车辆在区域内移动，通过 2G 降级劫持附近手机信号，以每小时高达 10 万条的速率群发仿冒 Halyk Bank 及电信运营商名义的“积分兑换”钓鱼短信。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Kaspi Bank 税务欠款通知原文】**
> * `"An invoice has been issued for the payment of tax arrears"`（中文直译：「已开具税务欠款支付账单」）
>
> **【原文转述话术】**
> * 车载伪基站群发仿冒 Halyk Bank 与运营商的「积分兑换」主题短信，诱使收信人点击短信内附带的钓鱼链接。

#### 阶段 2：点击通知支付标签或短信短链进入高仿收银/兑换界面

* **行为序列与强迫交互**：
  1. 在假冒 Kaspi 税务催缴通知场景中，消息界面内嵌显著的 `"pay"`（支付）标签/按钮，催促受害者立即清缴所谓欠税账单。
  2. 在伪基站短信钓鱼场景中，受害者点击短信内的钓鱼链接后，浏览器被重定向至与正版银行或运营商高度相似的积分兑换钓鱼网页。
* **真实诱骗原话 / 界面文案**：

> **【假冒税务通知交互标签】**
> * `"pay"`（中文直译：「支付」）

#### 阶段 3：诱导免确认直接扣款或分步填报卡号、CVV 与短信验证码

* **行为序列与强迫交互**：
  1. **无确认直接扣款（Kaspi 假税务通知分支）**：一旦纳税人点击虚假欠税消息中的 `"pay"` 标签，资金会在**未经二次支付确认（without confirmation payment）**的情况下直接从银行账户中被划扣。
  2. **钓鱼页采集全套银行卡与动态验证码（伪基站分支）**：高仿积分兑换钓鱼页要求受害者依次填入个人及银行敏感信息，包括个人身份信息、银行卡号（card numbers）、卡片背面 CVV 安全码以及银行下发的一次性短信验证码（SMS verification codes）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `"Users who clicked the links were redirected to phishing sites and prompted to enter personal and banking details, including card numbers, CVV codes, and SMS verification codes."`（中文直译：用户点击链接后会被重定向至钓鱼网站，并被提示输入个人及银行详细信息，包括银行卡号、CVV 安全码以及短信验证码。）

#### 阶段 4：未授权划扣存款与资金盗刷

* **行为序列与强迫交互**：
  1. 攻击者通过免确认支付触发接口或利用实时窃取的卡号、CVV 与短信验证码绕过银行风控校验，对受害者银行账户执行未授权资金划扣与盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inside Kazakhstan's First Regional Takedown of SMS Blaster Hackers - The Astana Times](https://astanatimes.com/2026/04/inside-kazakhstans-first-regional-takedown-of-sms-blaster-hackers)
  * [Attention! Scammers! Fake Kaspi Tax Arrears Notifications - GOV.KZ](https://www.gov.kz/org/kgd-zko/press/news/details/645528?lang=en)
