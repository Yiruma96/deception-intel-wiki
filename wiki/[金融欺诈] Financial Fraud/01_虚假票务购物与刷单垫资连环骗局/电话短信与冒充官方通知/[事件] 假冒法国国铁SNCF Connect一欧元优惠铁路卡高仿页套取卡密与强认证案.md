# [事件] 假冒法国国铁SNCF Connect一欧元优惠铁路卡高仿页套取卡密与强认证案

* **攻击类型**：金融欺诈 · 仿冒交通出行门户 1 欧元超低价钓鱼收银台 + 改号冒充银行反诈专员（Telephone Spoofing）诱导强认证（Secur'Pass）盗刷
* **活跃时间与地区**：2024–2026（法国里永上诉法院 2025 年 6 月 4 日就 No. 24/01384 案作出终审判决）· 法国及欧洲铁路出行旅客 · 典型判例单名受害人被连续盗刷 4 笔、合计损失约 8,817 欧元（法院终审判令 Banque Populaire 全额赔付）
* **涉事软件与样本**：
  * **仿冒品牌与渠道**：冒充法国国铁 `SNCF Connect`（借邮件、SMS 短信及无官方蓝标认证的 Messenger / WhatsApp 假账号引流；高仿克隆站点如 `...ittement-sncf.com`）
  * **涉及金融机构与强认证端**：Visa 挂失反诈中心来电号码伪造、法国 BPCE 集团 `Banque Populaire` 手机银行 `Secur'Pass`（PSD2 强身份认证应用，支持 PIN 码或生物识别放行）
  * **核心窃取数据**：银行卡号（PAN）、有效期、CVV 安全码、网银登录凭据及端内 `Secur'Pass` 交易确认授权

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 SNCF Connect 群发促销邮件或罢工赔付短信引流

* **行为序列与强迫交互**：
  1. 攻击者成批投递仿冒法国国铁 `SNCF Connect` 蓝白视觉配色与品牌标识的邮件、短信或社媒私信（非官方认证蓝标账号），以极低折扣申领铁路优惠年卡（如 1 欧元、2.45 欧元或 -95% 闪购）或罢工/系统故障补贴为诱饵。
  2. 邮件内置紧迫倒计时标签（48 小时闪购）与醒目跳转按钮，驱使收件人点击外部克隆域名链接。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与折扣横幅（法/英原话，源自 SNCF Connect 官方通报截图）】**
> * `"votre Carte Avantage a -95%"`（中文译文：您的 Avantage 优惠卡享 -95% 折扣）
> * `"Vente Flash 48h — Ne manquez pas l'offre"` / `"Je fonce"`（中文译文：48 小时限时闪购——切勿错过优惠 / 立即抢购）
> * `"Voyagez malin avec les Cartes Avantage et Liberté à partir de seulement 2,45€ /an"` / `"J'en profite"`（中文译文：低至 2.45 欧元/年即可开通 Avantage 与 Liberté 卡 / 立即领取）
> * `"TGV INOUI OFFER - Free SNCF Travel Card + 50%"`（中文译文：TGV INOUI 特惠——免费铁路卡 + 50% 优惠）
> * `"Your VOYAGEUR loyalty card is waiting for you!"`（中文译文：您的 VOYAGEUR 会员卡正在等您领取！）
> * `"Here's €500 as a gift for you to celebrate the 2nd anniversary of the travel card"`（中文译文：铁路卡两周年庆赠您 500 欧元礼金）
> * `"Refund notification following issues in our IT system"`（中文译文：IT 系统故障后的退款通知）

![阶段 1 实景（SNCF Connect 官方通报原图）：仿冒法国国铁 48 小时闪购 -95% 优惠年卡钓鱼邮件顶屏](../../../assets/report_screenshots/p3_ff/www-sncf-connect-com-ca118e506b_82c4469c.png)

![阶段 1 实景（SNCF Connect 官方通报原图）：同一钓鱼邮件下半屏以 2.45 欧元/年低价诱导点击 J'en profite 按钮](../../../assets/report_screenshots/p3_ff/www-sncf-connect-com-ca118e506b_067769c0.png)

#### 阶段 2：高仿克隆网页小额象征支付或退赔表单收割全套卡密

* **行为序列与强迫交互**：
  1. 受害人跳转至高度复刻 `SNCF Connect` 界面的外部伪造站点（例如以罢工赔付为幌子的 `...ittement-sncf.com` 页面，或 1 欧元优惠卡支付页）。
  2. 克隆页以「仅需支付 1 欧元象征性费用」或「领取 29.99 欧元出行中断补偿」为借口，引导受害人依次填入城市、出生日期、手机号以及完整银行卡三要素（卡号 PAN、有效期、CVV 安全码）。
  3. 该 1 欧元扣款并不真实发放权益，后台即时截取完整银行卡信息并转交下游盗刷团伙。
* **真实诱骗原话 / 界面文案**：

> **【高仿罢工赔付钓鱼网页正文（法文原话，源自 SNCF Connect 官方通报截图）】**
> * `"Suite aux perturbations — Une indemnité de 29,99€ est disponible. Demander le versement dès maintenant via : [Demande de versement]"`（中文译文：鉴于出行受阻，现可申领 29.99 欧元赔付款，请立即点击「申请入账」）
>
> **【原文转述话术（里永上诉法院 2025 年判例）】**
> * 高仿网页声称仅需输入完整银行卡信息完成 1 欧元的象征性支付，即可办结优惠铁路卡交易。

![阶段 2 实景（SNCF Connect 官方通报原图）：仿冒域名 ittement-sncf.com 假借罢工补偿 29.99 欧元套取个人与支付信息表单](../../../assets/report_screenshots/p3_ff/www-sncf-connect-com-ca118e506b_bcacfd95.png)

#### 阶段 3：改号冒充 Visa / 银行反诈专员致电制造恐慌

* **行为序列与强迫交互**：
  1. 受害人刚在克隆页提交卡密不久，便接到一通使用改号技术（Telephone Spoofing）伪造的来电，手机屏幕直接显示 Visa 银行卡挂失反诈中心或发卡行的官方电话号码。
  2. 电话中的冒牌反诈顾问精准报出受害人方才的交易背景，宣称其银行卡遭遇异常盗刷风险，需要立即配合执行“安全加固与反冲正取消”流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假反诈专员来电）】**
> * 冒充 Visa 反诈中心顾问声称需紧急“保护账户安全”（`"secure"` their account），指引受害人操作所谓的“反向撤销交易”（`"counter-cancellation"` transactions）。

#### 阶段 4：端内诱导在 `Secur'Pass` 强认证弹窗连续确认放行近九千欧元

* **行为序列与强迫交互**：
  1. 施害方在后台连续发起 4 笔高额盗刷交易，触发受害人手机银行 `Banque Populaire` 的 `Secur'Pass` 强认证推送弹窗。
  2. 冒牌顾问在通话中持续施压并误导受害人，使其误以为点击确认是在“撤销可疑扣款”，从而亲手通过 PIN 码或生物识别在 `Secur'Pass` 端内放行全部 4 笔非法支付。
  3. 短时间内账户被连续划走约 8,817 欧元；后续法国里永上诉法院（CA Riom，2025-06-04）认定银行卡三要素不属于法定“个性化安全凭据”，且在复合钓鱼与改号电话操控下完成 `Secur'Pass` 确认不构成自由且知情的同意，判令银行全额退赔。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fraudulent email and SMS alert - SNCF Connect Official](https://www.sncf-connect.com/en-en/help/e-mail-and-sms-fraud)
  * [SNCF Connect Scam and Phone Spoofing Court Ruling Analysis - LE BOT Avocat](https://lebot-avocat.com/en/sncf-connect-scam-spoofing-ca-riom-banque-populaire-security-credentials-2025)
