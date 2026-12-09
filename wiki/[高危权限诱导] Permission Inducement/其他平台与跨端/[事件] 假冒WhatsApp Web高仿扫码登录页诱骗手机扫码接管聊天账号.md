# [事件] 假冒WhatsApp Web高仿扫码登录页诱骗手机扫码接管聊天账号

* **攻击类型**：品牌仿冒钓鱼 · 二维码钓鱼（Quishing / 扫码会话劫持） · 即时通讯账号接管
* **活跃时间与地区**：2025 年持续活跃至 2026 年第一季度（Check Point 于 2026 年 4 月披露 Q1 品牌钓鱼报告，Kaspersky 于 2025 年发布专项分析） · 全球即时通讯用户 · 2026 年 Q1 期间 WhatsApp 位列全球最常被仿冒品牌前十（占比 1%），类似扫码劫持手法亦广泛波及 Telegram 与 QQ 用户
* **涉事软件与样本**：仿冒 WhatsApp Web 钓鱼子域名 `web[.]whatsapp[.]app[.]hl[.]cn`；同类即时通讯账号劫持活动亦仿冒 Telegram 会员赠礼界面、官方安全团队通知、Telegram Login Widget 授权页，并在 Android 端投放篡改版非官方客户端（Trojanized Mods）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：混淆子域名、线下/线上二维码与熟人消息引流

* **行为序列与强迫交互**：
  1. **高仿网页登录入口（Check Point Q1 2026 案例）**：攻击者在无关主域名下构造包含品牌关键词的混淆子域名 `web[.]whatsapp[.]app[.]hl[.]cn`，利用用户疏于核对完整域名的心理诱导访问假冒 WhatsApp Web 页面。
  2. **多渠道 Quishing 与熟人链式扩散（Kaspersky 2025 披露变体）**：攻击者通过覆盖张贴线下二维码、投递传单、社交广告或邮件，以加入社区/校园/办公群聊、查看餐厅菜单或领取折扣为由引流；或利用已被盗的亲友账号发送投票、抽奖、赠送 Telegram Premium 会员及冒充平台安全团队的链接，诱导目标进入钓鱼落地页。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页与社交引流高频话术原词】**
> * `"vote for me"`（为我投票）
> * `"claim your gift"`（领取你的礼物）
> * 冒充 `"Security"` / `"Telegram security team"`（平台安全中心 / 安全团队），诱称协助 `"transferring your account to a secure account"`（将账号迁移至安全账户）或点击链接开启 `"advanced security options"`（高级安全选项）
>
> **【原文转述话术】**
> * 借助社区/办公/校园群组邀请、餐厅菜单、优惠折扣或免费会员/投票抽奖等名义，诱导受害者扫码或点击链接进入仿冒登录页面。

#### 阶段 2：高仿网页登录界面展示实时中继二维码

* **行为序列与强迫交互**：
  1. 钓鱼网站 1:1 复刻 WhatsApp Web 或 Telegram 标准网页登录界面，制造已跳转至官方认证页面的假象，并提供详尽的分步点击指引。
  2. 攻击者后台实时向官方服务发起「关联新设备」请求，抓取动态生成的有效官方登录二维码并同步呈现在钓鱼页面上；部分变体则诱导用户在伪造页面直接输入手机号与短信验证码（OTP）。
* **真实诱骗原话 / 界面文案**：

> **【伪造登录引导原词】**
> * `"sign in to your messaging app"`（登录你的即时通讯应用）
>
> **【原文转述话术】**
> * 高仿 WhatsApp Web 钓鱼页引导用户使用手机扫描页面二维码以关联设备；Telegram/WhatsApp 变体落地页还会给出详细的端内菜单点击步骤，并在受害者完成操作后展示 `"your premium subscription will activate within 24 hours"`（你的会员订阅将在 24 小时内激活）等虚假提示以拖延发觉时间。

#### 阶段 3：手机端扫码授权关联攻击者设备

* **行为序列与强迫交互**：
  1. 受害者按照钓鱼页引导打开手机端 WhatsApp 或 Telegram，扫描页面中继的动态二维码并确认关联设备。
  2. 攻击者控制的终端随即作为已授权设备静默挂载至受害者账号的「已关联设备（Linked devices / Devices）」列表中；不熟悉端内设备管理菜单的用户往往无法即时察觉账号已被入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默窃听、冒充诈骗与账号收割

* **行为序列与强迫交互**：
  1. **静默监控与勒索**：攻击者获得完整聊天记录与账号活动访问权限，下载私密对话用于情报窃取或敲诈勒索，期间受害者端可无明显异常。
  2. **隐蔽群发与二次诈骗**：攻击者冒充受害者向联系人及群组发送钓鱼链接、借钱求助甚至结合 AI 伪造语音/视频求助消息，并利用「仅对自己删除（`"delete for me only"`）」功能掩盖外发痕迹；或修改头像与昵称将账号转为杀猪盘、冒充老板等定向诈骗工具，以及接管受害者管理的频道与社群。
  3. **设备权限差异**：在 WhatsApp 中手机端仍为主设备、攻击者会话属次级设备；而在 Telegram 中所有已关联设备地位平等，攻击者潜伏满 24 小时冷却期后可将受害者原有设备全部踢下线以彻底夺取账号控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: 2026 Brand Phishing Report - WhatsApp QR Code Hijacking via Fake Web Login](https://blog.checkpoint.com/research/the-phishing-paradox-the-worlds-most-trusted-brands-are-cyber-criminals-entry-point-of-choice)
  * [Kaspersky: Protecting WhatsApp and Telegram accounts from hacking and hijacking](https://www.kaspersky.com/blog/how-to-prevent-whatsapp-telegram-account-hijacking-and-quishing/53012)
