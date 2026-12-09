# [事件] 仿冒 Shopify 商户后台店铺停用款项冻结高仿登录页盗取商家账密

* **攻击类型**：金融欺诈（仿冒电商平台官方邮件钓鱼 / 克隆商户后台登录页窃密 / 虚假“技术修复”二段式敲诈 / 恶意第三方应用窃取 API 密钥）
* **活跃时间与地区**：2025 年 10 月 – 2026 年 4 月（持续活跃） · 全球（面向 Shopify 电商卖家与中小独立站商户，含 Reddit `r/shopify` 社区商户实际遭遇案例） · 原文未披露统一汇总涉案金额与全球受害总数
* **涉事软件与样本**：仿冒电商平台 `Shopify`（官方合法发件域名为 `@shopify.com`、`@email.shopify.com`、`@em.shopify.com`、`@shopify-billpay.melio.com`，官方跳转服务域为 `shopifysvc.com`，官方安全上传页为 `app.shopify.com` 或 `.shopify.com` 结尾域名）；Bitdefender 与 Neat Digital 披露的典型仿冒发件域与误导性子域示例包括 `support@shopify-alerts.com`、`shopify.support-example.com`（真实主域为 `support-example.com`）以及冒用 Gmail、Yahoo、Apple Mail、Hotmail 公共邮箱发送的告警信件；关联载体包括带 HTTPS 加密锁标志的克隆 Shopify 登录钓鱼页、虚假“脚本清理/审计”付费服务及仿冒合法开发者品牌的恶意 Shopify 应用与浏览器扩展

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置试探与伪造 Shopify 官方告警邮件投递

* **行为序列与强迫交互**：
  1. 在 `r/shopify` 社区披露的真实案例中，攻击者先向目标商户发送多封异常客户咨询邮件或消息进行前置试探，随后精准投递伪造的 Shopify 官方技术警告邮件；
  2. 邮件在品牌 Logo、版式与行文语气上高度模仿官方通知，部分还会伪造“Help Center”文字样式的超链接按钮或附带钓鱼客服电话，利用相似域名（如 `support@shopify-alerts.com`）、误导性子域（如 `shopify.support-example.com`）或公共邮箱掩盖真实发件身份；
  3. 邮件内容刻意选用非技术背景店主难以立即证伪的运营威胁词汇，如“未授权脚本注入”“API 冲突”“恶意代码”“付款冻结”“域名到期/断开”或“店铺停用”，并制造“当日永久停用”或“数小时内关闭店铺与结算”的紧迫倒计时，迫使忙碌的商家在未经独立核验前急于点击处理。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件技术威胁与危机原话片段】**
> * `"unauthorised script"`（未授权脚本）
> * `"API conflict"`（API 冲突）
> * `"API conflicts and Unauthorized Script Injection"`（API 冲突与未授权脚本注入）
> * `"Malicious code"`（恶意代码）
> * `"payment verification"`（付款验证）
> * `"domain disconnection"`（域名断开）
> * `"policy breach"`（政策违规）
>
> **【原文转述话术】**
> * 邮件声称商户的 Shopify 店铺包含「未授权脚本」、存在「API 冲突」，若不在当天采取行动将被永久停用（permanently deactivated unless you act today）；或宣称店铺已被暂停（your store has been suspended）、货款结算已被冻结（your payout is on hold），必须在数小时内验证账户（verify your account），否则店铺、收款或域名将被禁用；部分邮件还威胁商户不得联系常规官方客服，并索要密码、两步验证代码、恢复代码、银行信息或身份证明。

#### 阶段 2：按钮链接引流与“便捷救援方”二段式协同敲诈

* **行为序列与强迫交互**：
  1. 商家点击邮件内的“验证账户”或伪装为官方帮助中心文本的按钮后，被跳转至部署了 HTTPS 加密证书（浏览器地址栏显示安全锁标志）的高仿钓鱼网站，在移动端窄屏浏览器中尤为难以察觉真实主域名差异；
  2. 在“技术告警 + 付费修复”组合手法中（如 `r/shopify` 案例），伪造警告邮件发出后紧接着会有第二名人员（冒充“Shopify 开发者”“合规专员”或“第三方支持合作伙伴”）主动联系受害商家，声称只要支付一笔相对低廉的服务费即可代为“清除警告”，借机骗取排查费用或套取店铺管理员权限；
  3. 此外，部分变体通过邮件、私信或社交媒体发送非官方应用商店链接，诱骗商家安装与知名开发者名称高度近似的恶意 Shopify 插件或浏览器扩展（以“更快的结账速度”“精细数据分析”或“营销捷径”作为诱饵）。
* **真实诱骗原话 / 界面文案**：

> **【“救援方”二段式推销话术（原文转述）】**
> * 在虚假官方警告发出后，自称开发者、合规专员或支持合作伙伴的第三方主动联系商家，提出可以收费代为「清除警告（clear the warning）」并解决所谓的「API 冲突与未授权脚本注入」问题。

#### 阶段 3：高仿商户登录仪表盘窃密与二次验证拦截

* **行为序列与强迫交互**：
  1. 跳转进入高仿 Shopify 商户后台登录页面后，页面诱导受害商家输入管理员邮箱与密码；
  2. 在捕获静态账密后，钓鱼界面进一步索要两步验证（2FA）一次性登录验证码或 10 位一次性备用恢复代码（Recovery Codes），部分钓鱼表单还要求上传身份证明文件、填写银行账户信息或下载未知软件；部分商家因受邮件“主题恶意代码”话术恐吓，甚至自行盲目重装主题或删除店铺代码导致业务中断。
* **真实诱骗原话 / 界面文案**：原文未披露高仿登录页逐字表单标签，页内主要强制引导商户提交管理员密码、两步验证代码、恢复代码、银行账户详情及身份证明文件。

#### 阶段 4：店铺后台接管、收款账户篡改与资金劫持

* **行为序列与强迫交互**：
  1. 攻击者利用窃取的账密及实时拦截的两步验证码登录真实 Shopify 管理后台，并同步侵入商家关联电子邮箱（查看或篡改邮件转发规则与过滤规则，拦截官方登录提醒与密码重置邮件）；
  2. 攻击者在后台 `Settings > Users` 中新增未授权员工或协作者（Collaborator）账号、激活沉睡账户或提升权限以维持持久化控制，篡改 Shopify Payments 的结算收款银行账户及域名 DNS 解析配置，并将合法店主锁在后台之外，在商家察觉前把顾客货款全部重定向至攻击者账户；若商家安装了恶意扩展/App，攻击者还可静默窃取店铺敏感数据、API 密钥并向店铺注入恶意代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [7 Shopify Scams to Watch for as a Seller and How to Stay Safe - Bitdefender](https://www.bitdefender.com/en-au/blog/hotforsecurity/7-shopify-scams-to-watch-for-as-a-seller-and-how-to-stay-safe)
  * [Shopify Phishing Scams in 2026: How to Spot Fake Store Suspension Emails - Neat Digital](https://neat.digital/blogs/blogs/shopify-phishing-scams-fake-store-suspension-emails-2026)
