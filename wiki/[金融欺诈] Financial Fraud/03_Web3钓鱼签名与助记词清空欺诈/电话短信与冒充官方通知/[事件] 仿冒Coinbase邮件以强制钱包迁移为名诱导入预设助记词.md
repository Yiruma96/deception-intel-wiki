# [事件] 仿冒Coinbase邮件以强制钱包迁移为名诱导入预设助记词

* **攻击类型**：凭据钓鱼与加密资产诱导（供应链垃圾邮件投递 × 预设助记词投毒 / Seed Phrase Poisoning × 合法钱包导入界面逆向利用）
* **活跃时间与地区**：2025 年 3 月（核心邮件投递爆发于 2025 年 3 月 14 日前后，Troy Hunt Mailchimp 钓鱼发生于 2025 年 3 月 24–25 日，Bitdefender 与 Silent Push 分别于 2025 年 3 月 18 日与 4 月 3 日披露） · 北美及全球范围（主要针对加密资产持有者及企业级 CRM/群发邮件平台账号） · 已确认 PoisonSeed 关联 49 个唯一钓鱼/基础设施域名（Silent Push 公开示例 IOFA 列表含 44 个域名及 2 个 IP，通过 WHOIS State 字段 `"123123"` 扩展检索命中 41 条结果）；涉及 Akamai SendGrid 企业账户遭入侵并外发仿冒 Coinbase 邮件及二次钓鱼邮件，以及 Troy Hunt 的 Mailchimp 邮件列表遭自动化导出并新建 API Key 持久化。
* **涉事软件与样本**：
  * **被仿冒正版应用与品牌**：Coinbase、Coinbase Wallet（正版官网 `coinbase.com` 与官方移动端/浏览器扩展钱包被恶意引流复用）、Ledger Wallet（`Upgrade Firmware` 钓鱼页）、Mailchimp、SendGrid、HubSpot、Mailgun、Zoho
  * **攻击团伙**：PoisonSeed（与 "The Comm" 关联的 CryptoChameleon 存在基础设施相似性，但 Silent Push 因其钓鱼套件代码无重叠及新型预设助记词变现手法而暂独立命名为 PoisonSeed）
  * **核心涉诈域名与钓鱼基础设施（Silent Push 披露）**：
    * Coinbase 相关钓鱼/引导域名：`connect1-coinbase[.]com`、`connect5-coinbase[.]com`、`myw-cbw[.]com`、`mywallet-cbsmartw[.]com`、`mywallet-cbsmw[.]com`、`mywallet-cbupgrade[.]com`、`revokecblink[.]com`、`swallet-coinbase[.]com`
    * Ledger 固件升级钓鱼与 C2：`firmware-llive[.]com`、`firmware-server12[.]com`（SSL `ssl.subject.common_name` 关联 IP `212.224.88[.]188` 与 `86.54.42[.]92`）；页面 JS 中暴露的 C2 域名包括 `mysrver-chbackend[.]com`、`nikafk244[.]com`、`iosjdfsmdkf[.]com`、`barefoots-api[.]com`
    * CRM/群发邮件钓鱼域名：`sso-account[.]com`、`mailchimp-sso[.]com`（2025-03-24 于 NiceNIC 重新注册，2025-03-25 Cloudflare NS 记录被移除）、`mailchimp-ssologin[.]com`、`mail-chimpservices[.]com`、`server12-mchimp[.]com`、`hubservices-crm[.]com`、`myaccount-hbspot[.]com`、`server9-hubspot[.]com`、`active-mailgun[.]com`、`server9-mailgun[.]com`、`cloudflare-sendgrid[.]com`、`complete-sendgrid[.]com`、`response16-sendgrid[.]com`、`response20-sendgrid[.]com`、`responsesendgrid[.]com`、`rseponse25-sendgrid[.]com`、`server9-sendgrid[.]net`、`support-zoho[.]com`、`live-sso[.]com`、`sso-signon[.]com`、`mysite-clflre[.]com`、`inquiry-loginp[.]com`、`password-proxy-redirect[.]com`、`redirect-sso[.]com`、`response-crmsg[.]com`、`response-loginportal[.]com`、`responseinquiry-tos[.]com`、`review-termsconditions[.]com`、`rseponse-manageprod[.]com`、`rseponsequery[.]com`
  * **注册商与发信通道**：NICENIC INTERNATIONAL GROUP CO., LIMITED；利用被入侵的企业级 SendGrid（如 `@akamai[.]com` 发件域）及 Mailchimp 等合法群发邮件基础设施绕过反垃圾过滤

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游 CRM 与群发邮件供应链钓鱼渗透

* **行为序列与强迫交互**：
  1. PoisonSeed 团伙搭建高度仿真的主流 CRM 与群发邮件服务商登录钓鱼页（涵盖 SendGrid、Mailchimp、HubSpot、Mailgun、Zoho），页面布局与正版登录页几乎像素级一致（例如在 `sso-account[.]com` 部署 SendGrid 钓鱼登录页，在 `mailchimp-sso[.]com` 部署 Mailchimp SSO 钓鱼页）。
  2. 攻击者向目标企业或高价值个人（如 2025 年 3 月 24–25 日针对 Troy Hunt 仅用于登录 Mailchimp 的专用邮箱）投递来自另一已被盗商业邮箱的钓鱼邮件，以“发送权限受限”等紧急通知诱使受害者点击并提交账号凭据与双重认证信息（经由 `/api` 与 `/api/2fa/verify` 接口转发窃取）。
  3. 凭据得手后，攻击者通过自动化流程快速批量导出受害账户中的邮件订阅列表，并在账户后台创建新的 API Key 以在密码重置后维持持久化发信权限。
  4. 在 2025 年 3 月的 Akamai SendGrid 失陷事件中，攻击者利用被控的 Akamai SendGrid 账户以 `@akamai[.]com` 真实发件人地址向外批量投递加密货币钓鱼邮件，同时继续向其他企业投递包含 `sso-account[.]com` 的 SendGrid 钓鱼邮件以滚雪球式扩充发信供应链。
* **真实诱骗原话 / 界面文案**：

> **【Mailchimp 钓鱼邮件主题与告警诱饵（针对 Troy Hunt 等 CRM 用户）】**
> * "Sending Privileges Restricted"（“发送权限受限”）

---

#### 阶段 2：借失陷企业信誉投递“法院裁决强制钱包迁移”钓鱼邮件

* **行为序列与强迫交互**：
  1. 攻击者通过已攻陷的合法企业群发账户（如 Akamai SendGrid 通道，邮件头发件域显示 `@akamai[.]com`）向窃取来的邮件列表大规模发送主题为 `"Migrate to Coinbase wallet"` 的邮件，借合法发信通道提升送达率并绕过常规垃圾邮件过滤。
  2. 邮件正文谎称因一起指控未注册证券与无牌经营的集体诉讼，法院已作出裁决，自 3 月 14 日起 Coinbase 强制向自托管钱包转型，Coinbase 仅作为注册经纪商提供购买服务，用户必须将全部资产迁出至 Coinbase Wallet。
  3. 与传统窃密钓鱼不同，该邮件中的链接全部指向正版 `coinbase.com` 官网页面，不含常规恶意 URL，从而降低邮件安全网关与用户的警觉性。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Coinbase 邮件主题】**
> * "Migrate to Coinbase wallet"（“迁移至 Coinbase 钱包”）
>
> **【仿冒 Coinbase 邮件正文：伪造法院裁决与强制迁移通知】**
> * "As of March 14th, Coinbase is transitioning to self-custodial wallets. Following a class action lawsuit alleging unregistered securities and unlicensed operations, the court has mandated that users manage their own wallets. Coinbase will operate as a registered broker, allowing purchases, but all assets must move to Coinbase Wallet."（“自 3 月 14 日起，Coinbase 正向自托管钱包过渡。在经历一起指控未注册证券及无牌运营的集体诉讼后，法院已强制要求用户自行管理钱包。Coinbase 将作为注册经纪商继续提供购买功能，但所有资产必须转移至 Coinbase Wallet。”）

---

#### 阶段 3：下发预设 12 词助记词并诱导在正版钱包端内导入与转入资产

* **行为序列与强迫交互**：
  1. 钓鱼邮件在正文中直接列出一段由 12 个英文单词组成的助记词（例如截图样本中的 `1. remember 2. mention 3. corn 4. sing 5. setup 6. smart 7. virus 8. dumb 9. clump 10. uphold 11. trap 12. cousin`），将其包装为收件人专属的 `"unique recovery phrase"`（Coinbase Identity），声称该短语将在资产迁移后用于访问资金。
  2. 邮件在“Step 1: Set Up Your Wallet”指引中明确要求受害者通过移动应用商店或浏览器扩展程序下载安装正版 **Coinbase Wallet**，并在钱包初始化向导中选择 `"I already have a wallet."`（我已有钱包），逐词输入邮件所附的预设助记词（每个单词后跟一个空格）完成钱包导入与建立。
  3. 受害者随后误以为自己正在创建一个仅由本人掌控的新自托管钱包，将原有账户中的加密货币与 NFT 资产悉数转入该导入地址（同期 PoisonSeed 亦在 `212.224.88[.]188/login/` 及 `firmware-server12[.]com` 等基础设施上部署仿冒 Ledger Wallet `"Upgrade Firmware"` 页面，诱骗其他钱包用户）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件预设助记词引导与正版钱包端内导入指令】**
> * "Your unique recovery phrase below is your Coinbase Identity. It grants access to your funds—write it down and store it securely. Import it into Coinbase Wallet by entering each word followed by a space."（“下方您的专属恢复短语即您的 Coinbase 身份标识。它授予对您资金的访问权限——请抄写并妥善保管。在 Coinbase Wallet 中按顺序输入每个单词并在其后加空格即可导入。”）
> * "Step 1: Set Up Your Wallet" / "Download Coinbase Wallet as a mobile app or browser extension." / "Import your recovery phrase by selecting \"I already have a wallet.\""（“第 1 步：设置您的钱包” / “将 Coinbase Wallet 下载为移动应用或浏览器扩展程序。” / “通过选择‘我已有钱包’导入您的恢复短语。”）

![阶段 3 实景（报告原图）：仿冒 Coinbase 邮件中向受害者提供预设 12 词助记词并指示在正版 Coinbase Wallet 选择 I already have a wallet 导入](../../../assets/report_screenshots/p2_cred/www-bitdefender-com-07d7153ffb_5337f92c.png)

---

#### 阶段 4：批量核验预设助记词地址并延时盗转资产（收割）

* **行为序列与强迫交互**：
  1. 由于邮件中下发的 12 词助记词原本即由 PoisonSeed 攻击者预先生成并全程掌握私钥，攻击者无需窃取受害者原有的 Coinbase 登录密码或本地旧助记词，也无需依赖钓鱼页直接劫持签名框。
  2. 相比 CryptoChameleon 实时诱导并立即转走资金的模式，PoisonSeed 采取异步批量核验策略：持续监测并批量检查其预先派发的一批预设助记词对应链上地址的余额变动。
  3. 一旦检测到受害者完成钱包导入并将加密货币及 NFT 资产转入该新钱包，攻击者立即使用已知的恢复助记词在其他终端恢复/接管该钱包，并将全部资产转移至完全由其控制的收款钱包中完成变现收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **钓鱼套件路由与凭据/2FA 劫持接口（Silent Push 对 `hubservices-crm[.]com` 与 `mailchimp-sso[.]com` JS 文件的分析）**：
  * 攻击者在 CRM/群发邮件钓鱼页前端 JavaScript 中配置了统一的后端交互路径 `/api` 与 `/api/2fa/verify`，用于同步采集账号密码及动态二次验证令牌；同套路径配置同时出现在不同受害品牌域名中，成为关联邮件供应链钓鱼与加密货币投毒活动的关键指纹。
* **Ledger 固件升级钓鱼页暴露的 C2 架构**：
  * IP `212.224.88[.]188`（SSL 证书 `ssl.subject.common_name` 指向 `firmware-server12[.]com`）的 `/login/` 路径托管了仿冒 Ledger Wallet `"Upgrade Firmware"` 的钓鱼页面，其前端 JavaScript 明文暴露了 4 个 C2 通信域名：`mysrver-chbackend[.]com`、`nikafk244[.]com`、`iosjdfsmdkf[.]com`、`barefoots-api[.]com`。
* **基础设施注册与 WHOIS 特征**：
  * 多数关联域名集中注册于 `NICENIC INTERNATIONAL GROUP CO., LIMITED`（部分历史域如 `mailchimp-sso[.]com` 早前于 2022 年在 Porkbun 注册，2025 年 3 月 24 日转由 NiceNIC 重注册）。
  * WHOIS `State` 字段存在高频复用特征，包括粗俗/冒犯性字符串（`"headstompn⬛ggerfucke"`、`"creampie city"`）以及占位符 `"asdf"`（配合 `country="AD"`、`name="None"`、`city="None"`）与 `"123123"`（配合 `country="AE"`、`zipcode="None"`、`address="None"`）。
* **反检测规避思路**：
  * 在 Coinbase 助记词投毒邮件中完全取消恶意钓鱼链接，全数引用真实 `coinbase.com` 域名并借用真实失陷企业（如 Akamai）的 SendGrid 通道发信，使传统基于 URL 信誉与发件域校验的邮件网关与端侧链接扫描失效。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mandatory Coinbase wallet migration? It's a phishing scam! - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/mandatory-coinbase-wallet-migration-its-a-phishing-scam)
  * [PoisonSeed Campaign Targets CRM and Bulk Email Providers - Silent Push](https://www.silentpush.com/blog/poisonseed)
