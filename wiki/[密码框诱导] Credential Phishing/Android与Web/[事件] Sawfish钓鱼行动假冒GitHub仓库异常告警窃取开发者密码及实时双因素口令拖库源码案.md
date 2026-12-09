# [事件] Sawfish钓鱼行动假冒GitHub仓库异常告警窃取开发者密码及实时双因素口令拖库源码案

* **攻击类型**：面向开发者的鱼叉式凭据钓鱼与实时双因素认证（TOTP）中继劫持
* **活跃时间与地区**：2020 年 4 月（GitHub SIRT 于 2020 年 4 月 14 日披露、BleepingComputer 于 2020 年 4 月 17 日跟进报道） · 面向全球多国科技行业活跃 GitHub 开发者 · 披露 31 个仿冒域名及完整攻击链路（具体受害账号总数与失窃仓库总量未公开披露）
* **涉事软件与样本**：伪装目标为 GitHub（`https://github.com/login`）；披露的 31 个仿冒域名包括 `aws-update[.]net`、`corp-github[.]com`、`ensure-https[.]com`、`git-hub[.]co`、`git-secure-service[.]in`、`githb[.]co`、`glt-app[.]net`、`glt-hub[.]com`、`glthub[.]co`、`glthub[.]info`、`glthub[.]net`、`glthubb[.]info`、`glthube[.]app`、`glthubs[.]com`、`glthubs[.]info`、`glthubs[.]net`、`glthubse[.]info`、`slack-app[.]net`、`ssl-connection[.]net`、`sso-github[.]com`、`sts-github[.]com`、`tsl-github[.]com`、`data-github[.]com`、`gilthub[.]com`、`gïthub[.]com`、`githube[.]app`、`githubs[.]info`、`gltgub[.]net`、`glthhubs[.]net`、`gthub[.]co`、`xn--gthub-cta[.]com`（IDN 同形异义域名）；涉事发信/跳转组件包括被攻陷合法邮件服务器、盗用的批量邮件服务商 API 凭据、串联式短链服务（URL-shortening services）、被入侵网站上的 PHP 重定向器（PHP-based redirectors）；邮件内假冒实体署名 `Glthub, Inc`（伪造应用名 `RUbot`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采集公开提交邮箱并投递仿冒 GitHub 安全告警邮件

* **行为序列与强迫交互**：
  1. 攻击者从 GitHub 公开代码提交记录（public commits）中批量抓取多国科技公司活跃开发者的电子邮箱作为鱼叉目标清单。
  2. 攻击者利用已被入侵的合法域名邮件服务器，或使用窃取到的合法批量邮件服务商（bulk email service providers）API 凭据发送钓鱼邮件，借合法域名信誉绕过常规发信方拦截。
  3. 邮件伪装为来自 `Glthub, Inc` 的安全活动复核通知，制造「账户设置被篡改、仓库配置变更或发生未授权 API 访问」的紧急安全告警场景（例如声称用户在特定 UTC 时间使用密码通过 API 访问了某端点），诱导开发者点击正文醒目的绿色按钮 `Check your activity` 核查账户活动。
  4. 为隐匿真实钓鱼落地页地址并降低链接可疑度，攻击者在邮件按钮中嵌入短链服务跳转地址（有时串联多层短链服务进一步混淆），并经由被入侵第三方网站上部署的 PHP 重定向器（PHP-based redirectors）跳转至最终仿冒登录站点。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件正文告警与诱导按钮（来自 GitHub SIRT 公开样本截图）】**
> * `"Review your activity."`（复核您的账户活动。）
> * `"On April 01th, 2020 at 00:49 (UTC) you used a password to access an endpoint through the glthub API using RUbot |"`（2020 年 4 月 1 日 00:49 UTC，您使用密码通过 `glthub` API 使用 `RUbot` 访问了一个端点 |）
> * `"Check your activity"`（检查您的活动 —— 绿色诱导跳转按钮）
> * `"Glthub, Inc / 500 Howard Street San Francisco, CA 94105 États-Unis"`（邮件页脚仿冒 GitHub 真实办公地址，并将 `GitHub` 替换为形近字 `Glthub`）
>
> **【原文转述话术】**
> * 除上述 API 访问告警模板外，部分钓鱼邮件宣称用户账户中的某个代码仓库或安全设置已发生变更，或检测到未授权活动，敦促用户点击恶意链接核查变更详情。

![阶段 1 实景（报告原图）：Sawfish 钓鱼邮件样本界面，假冒 Glthub, Inc 告警开发者通过 RUbot 使用密码访问 API，并诱导点击绿色 Check your activity 按钮](../../assets/report_screenshots/p2_cred/github-blog-9f2d6b574d_9798346d.png)

#### 阶段 2：经多层短链与 PHP 重定向落地仿冒 GitHub 域名

* **行为序列与强迫交互**：
  1. 受害开发者点击邮件中的 `Check your activity` 按钮后，浏览器先经过单个或串联的 URL 短链服务跳板，随后命中被攻陷合法站点上的 PHP 重定向脚本，最终落入攻击者控制的仿冒 GitHub 域名（如形近域名 `glthub[.]co`、`gilthub[.]com`、`githb[.]co`、国际化域名 `gïthub[.]com` / `xn--gthub-cta[.]com`，或组合关键词域名 `sso-github[.]com`、`corp-github[.]com`、`git-secure-service[.]in`）。
  2. 落地页向受害者展示高仿 GitHub 登录页面，使开发者误以为正在登录官方 `https://github.com/login` 核查异常操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段跳转页面的具体过渡文案。

#### 阶段 3：高仿登录框采集账号密码并实时中继 TOTP 动态口令

* **行为序列与强迫交互**：
  1. 受害开发者在仿冒 GitHub 登录页面中输入账号名与密码，页面随即收集凭据并回传至攻击者控制的服务器。
  2. 若受害账户启用了基于时间的一次性密码（TOTP）移动应用双因素认证，钓鱼站点会继续呈现仿冒的 2FA 验证码输入界面；受害者从手机验证器读取 6 位动态口令并输入后，钓鱼站点将该 TOTP 口令实时中继（real-time relay）给攻击者与真正的 GitHub 服务器，从而在口令有效期内直接完成双因素认证突破（仅硬件安全密钥 / WebAuthn 绑定原站域名而无法被此类实时中继攻破）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段仿冒登录框与 2FA 输入框的逐字界面文案。

#### 阶段 4：签发持久化访问令牌并批量下载私有代码库

* **行为序列与强迫交互**：
  1. 攻击者利用窃取到的账号密码及实时中继通过的 TOTP 会话成功接管 GitHub 账户后，迅速在账户下创建新的个人访问令牌（Personal Access Tokens, PAT）或授权恶意 OAuth 应用程序，确保即使受害者随后发现异常并修改密码，攻击者仍能凭令牌长期维持访问权限。
  2. 在许多案件中，攻击者接管账户后立即批量下载受害用户有权限访问的所有私有代码仓库（private repositories）内容，波及范围不仅限于受害者个人仓库，还包括其所属组织账户（organization accounts）及其他协作者共享的私有仓库。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sawfish phishing campaign targets GitHub users - The GitHub Blog](https://github.blog/security/vulnerability-research/sawfish-phishing-campaign-targets-github-users)
  * [GitHub accounts stolen in ongoing phishing attacks - BleepingComputer](https://www.bleepingcomputer.com/news/security/github-accounts-stolen-in-ongoing-phishing-attacks)
