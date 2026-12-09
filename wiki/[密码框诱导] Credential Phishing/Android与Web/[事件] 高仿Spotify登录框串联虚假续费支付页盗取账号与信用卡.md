# [事件] 高仿Spotify登录框串联虚假续费支付页盗取账号与信用卡

* **攻击类型**：密码框诱导（两段式品牌钓鱼：Cloudflare Workers 中转跳转至高仿流媒体登录页窃取账号密码 + 串联虚假订阅续费支付表单窃取信用卡信息）
* **活跃时间与地区**：2025 年 Q2（Check Point Research 2025 年 7 月报告） · 全球范围 · Spotify 自 2019 年 Q4 以来时隔六年首次重返全球十大被仿冒品牌榜单，位列第四（占 2025 年 Q2 全球品牌钓鱼攻击总量的 6%；同期前三位分别为 Microsoft 25%、Google 11%、Apple 9%）
* **涉事软件与样本**：
  * **仿冒品牌**：Spotify
  * **云端中转与钓鱼域名**：`premiumspotify[.]abdullatifmoustafa0[.]workers.dev`（Cloudflare Workers 托管入口）、`activegate[.]online/id1357/DUVzTTavlOw/CgJiMcgc0fMOJY29SAg5JRoH?`（及报告截图所示同路径变体 `activegate[.]online/id1357/DUVzTTavlOw/hulout5ZKjPBLbhMcAYJXWen?`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：云端 Workers 中转页分流跳转

* **行为序列与强迫交互**：
  1. 攻击者将初始钓鱼入口托管于看似与“Spotify 高级会员（Premium Spotify）”相关的 Cloudflare Workers 子域名 `premiumspotify[.]abdullatifmoustafa0[.]workers.dev`。
  2. 受害者访问该入口链接后，被自动重定向至攻击者后端域名下的随机路径页面 `activegate[.]online/id1357/DUVzTTavlOw/...`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：高仿 Spotify 登录页面窃取账号与密码

* **行为序列与强迫交互**：
  1. 重定向后的页面在品牌标识、版式与视觉风格上高度复刻 Spotify 官方登录体验。
  2. 页面诱导受害者输入其 Spotify 账号（用户名/邮箱）与登录密码；提交后，浏览器甚至会触发正常的“保存密码（Save password?）”提示框（如报告截图右上角所示），进一步加深页面的真实假象，而攻击者后台已截获账号凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 高仿登录页面完整复制官方 Spotify 品牌设计与登录交互，提示并要求受害者输入用户名和密码进行登录认证。

#### 阶段 3：串联跳转高仿“付款方式确认”页面收割信用卡信息

* **行为序列与强迫交互**：
  1. 受害者提交 Spotify 账号与密码后，页面并未跳转至正版音乐服务，而是立即串联跳转至托管在 `activegate[.]online` 同一路径下的虚假支付核验页面。
  2. 该页面顶部保留 Spotify 标志，以“验证订阅状态并确保服务不中断”为由，强制要求受害者补充输入信用卡或借记卡的卡号（Card number）、有效期（Expiry date，格式 `MM/YY`）与安全码（Security code），并诱导点击绿色 `Continue` 按钮提交，从而在单次会话内完成账号凭据与银行卡信息的双重窃取。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Spotify 虚假支付核验页面文案（报告截图实拍原文）】**
> * `"Spotify"`
> * `"Confirm Your Payment Method"`（确认您的付款方式）
> * `"To continue, please enter your payment method details (credit or debit card) to verify your subscription and ensure uninterrupted access to our services."`（要继续操作，请输入您的付款方式详情（信用卡或借记卡），以验证您的订阅并确保不间断使用我们的服务。）
> * 表单字段：`"Payment method"` / `"Credit or debit card"` / `"Card number"`（占位符 `0000 0000 0000 0000`）/ `"Expiry date"`（占位符 `MM/YY`）/ `"Security code"` / 按钮 `"Continue"`

![阶段 3 实景（报告原图）：activegate[.]online 上的高仿 Spotify 订阅付款方式确认页与浏览器保存密码弹窗](../../assets/report_screenshots/p2_cred/blog-checkpoint-com-1d38f3aa56_8622d664.png)

#### 阶段 4：账号与银行卡数据外泄收割

* **行为序列与强迫交互**：
  1. 受害者点击 `Continue` 提交后，攻击者将前一阶段获取的 Spotify 用户名/密码与本阶段采集的信用卡/借记卡完整信息一并收入囊中，用于账号接管或后续金融盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point: Phishing Trends Q2 2025 (Spotify & Microsoft)](https://blog.checkpoint.com/research/phishing-trends-q2-2025-microsoft-maintains-top-spot-spotify-reenters-as-a-prime-target)
