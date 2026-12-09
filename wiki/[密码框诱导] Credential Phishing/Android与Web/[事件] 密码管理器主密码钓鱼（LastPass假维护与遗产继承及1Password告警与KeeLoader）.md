# [事件] 密码管理器主密码钓鱼（LastPass假维护与遗产继承及1Password告警与KeeLoader）

* **攻击类型**：密码管理器主密码与凭据库专项诱骗（Master Password Credential Phishing / Malvertising Extension Sideloading / Trojanised Installer / Extension Autofill Clickjacking）
* **活跃时间与地区**：2024年4月—2026年7月（涵括 2024年11月Bitwarden恶意广告、2025年5月KeeLoader、2025年8月DEFCON点击劫持披露、2025年9月—10月1Password与LastPass遗产钓鱼、2026年1月LastPass假维护、2026年7月LastPass合规仿冒） · 全球（重点波及欧洲 18–65 岁群体及企业与个人密码管理器用户） · Bitwarden 恶意 Facebook 广告已向数千名用户展示；LastPass、1Password、KeePass、Bitwarden、Dashlane、Keeper、NordPass、ProtonPass、RoboForm、Enpass、Apple iCloud 密码管理器与 LogMeOnce 均在相关攻击或扩展点击劫持风险范围内
* **涉事软件与样本**：
  * **仿冒 `LastPass` 钓鱼与载荷集群**：`CryptoChameleon`（`UNC5356`）假遗产继承钓鱼；24 小时假维护钓鱼域名 `mail-lastpass[.]com`；2026 年 7 月合规仿冒发件域 `lastpassnewsletter[.]com`（发信人 `hello@lastpassnewsletter[.]com`，IP `54.240.9.8` / Amazon SES）、仿冒落地页 `lastpasscompliance[.]com`（仿冒 `DocuSign` 诱导下载软件，IP `34.132.187.133` / Google Cloud Platform），关联载荷 SHA-256 为 `8ae49ed3cb1e076fd12eb1f5489f1be0c9be4264731b3afd4175cf3284bc1b79`
  * **仿冒 `1Password` 告警钓鱼**：伪装发件人 `watchtower@eightninety[.]com`、钓鱼域名 `onepass-word[.]com`（借 Mailchimp `mandrillapp[.]com` 追踪跳转链接投递）
  * **仿冒 `Bitwarden` 恶意扩展**：Facebook 恶意广告导流至高仿 Chrome 网上应用店页面与 Google Drive 压缩包，内含恶意扩展 `Bitwarden Password Manager`（版本 `0.0.1`，Manifest V3，含 `service-worker-loader.js`、`background.js`、`popup.js`），请求 `cookies`、`declarativeNetRequest`、`webRequest`、`webNavigation`、`management`、`storage`、`tabs`、`contextMenus` 高危权限，外传 C2 为 Google Script URL
  * **木马化 `KeePass` 安装包 `KeeLoader`**：篡改开源 `KeePass` 源码并使用受信任签名证书签署的安装包，后续投递 `Cobalt Strike` 信标（关联疑似曾与 `BlackBasta` 勒索软件相关的 Initial Access Broker）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（紧迫告警邮件、恶意社交广告与拼写仿冒）

* **行为序列与强迫交互**：
  1. **LastPass 假遗产继承接管邮件（2025年10月，`CryptoChameleon` / `UNC5356`）**：向用户发送伪造的紧急通知邮件，利用 LastPass 合法的紧急访问/遗产继承机制制造恐慌，声称有家属已上传受害者的死亡证明以接管其 LastPass 密码库，迫使“尚在人世”的用户立刻点击处理。
  2. **LastPass 24 小时假维护备份邮件（2026年1月19日前后）**：以 LastPass 官方口吻群发基础设施维护通知，利用 5 类不同紧急主题制造 24 小时倒计时紧迫感，敦促用户立即导出本地加密备份以防数据差异。
  3. **LastPass 安全政策合规仿冒邮件（2026年7月13日识别）**：通过 `hello@lastpassnewsletter[.]com`（Amazon SES `54.240.9.8`）冒充官方安全通知，要求收件人立即审阅更新后的 LastPass 安全政策。
  4. **1Password 假 Watchtower 泄露告警（2025年9月25日及10月2日）**：向企业员工（包括 Malwarebytes 员工）发送仿冒 1Password Watchtower 通知（发件人 `watchtower@eightninety[.]com`），谎称主密码已出现在数据泄露事件中，整个密码库处于高危状态。
  5. **Bitwarden 假安全更新 Facebook 广告（2024年11月3日启动）**：在 Meta 的 Facebook 广告平台投放面向欧洲 18–65 岁用户的恶意广告（已触达数千名用户），使用 Bitwarden 品牌标识恐吓用户密码处于风险中，敦促安装扩展“安全更新”。
  6. **KeeLoader 恶意广告与拼写仿冒域名（2025年5月）**：攻击者通过恶意广告（Malvertising）与拼写仿冒域名（Typo-squat Domains），面向欧洲受害者精准分发冒充开源 `KeePass` 的安装包。
  7. **浏览器扩展点击劫持网页诱饵（2025年8月 DEFCON 披露）**：研究者 Marek Tóth 演示的攻击在网页上布置常规合规或验证弹窗（如欧盟 Cookie 同意横幅、敏感内容确认框或年龄验证弹窗），诱导用户按习惯点击确认按钮。
* **真实诱骗原话 / 界面文案**：

> **【LastPass 假死亡证明遗产继承邮件原话】**
> * `"Legacy Request Opened (URGENT IF YOU ARE NOT DECEASED) A death certificate was uploaded by a family member to regain access to the Lastpass account If you have not passed away and you believe this is a mistake, please reply to this email with STOP"`（“遗产继承请求已开启（若您尚未身故请紧急处理）：一名家庭成员已上传死亡证明以重新获取该 LastPass 账户的访问权限。如果您并未去世且认为这是一项误操作，请回复 STOP 邮件。”）
>
> **【LastPass 24 小时假维护邮件主题与正文原话】**
> * 主题变体：`"LastPass Infrastructure Update: Secure Your Vault Now"`（“LastPass 基础设施更新：立即保护您的密码库”）、`"Your Data, Your Protection: Create a Backup Before Maintenance"`（“您的数据，您的防护：维护前创建备份”）、`"Don’t Miss Out: Backup Your Vault Before Maintenance"`（“切勿遗漏：维护前备份您的密码库”）、`"Important: LastPass Maintenance & Your Vault Security"`（“重要：LastPass 维护与您的密码库安全”）、`"Protect Your Passwords: Backup Your Vault (24-Hour Window)"`（“保护您的密码：备份密码库（24 小时窗口期）”）
> * 正文原话：`"Scheduled Maintenance: Backup Recommended. As part of our ongoing commitment to security and performance, we will be conducting scheduled infrastructure maintenance on our servers. Why are we asking you to create a backup? While your data remains protected at all times, creating a local backup ensures you have access to your credentials during the maintenance window. In the unlikely event of any unforeseen technical difficulties or data discrepancies, having a recent backup guarantees your information remains secure and recoverable. We recommend this precautionary measure to all users to ensure complete peace of mind and seamless continuity of service. Create Backup Now"`（“计划内维护：建议备份。作为我们对安全与性能持续承诺的一部分，我们将对服务器开展计划内基础设施维护……尽管您的数据始终受到保护，创建本地备份可确保您在维护窗口期间正常访问凭据。如遇不可预见的技术故障或数据差异，近期备份可确保您的信息安全且可恢复……立即创建备份”）
>
> **【LastPass 合规钓鱼邮件主题】**
> * `"Action Required: Review Updated LastPass Security Policies"`（“需要操作：审阅更新后的 LastPass 安全政策”）
>
> **【1Password 假 Watchtower 泄露告警原话】**
> * `"Your 1Password account has been compromised. Unfortunately, Watchtower has detected that your 1Password account password has been found in a data breach. This password protects access to your entire vault. Take action immediately. To keep your account secure, please take the following actions: – Change your 1Password account password – Enable two-factor authentication – Review your account activity. Secure my account now. If you need help securing your account, or have any questions, contact us. Our team is on hand to provide expert, one-on-one support."`（“您的 1Password 账户已被攻破。不幸的是，Watchtower 检测到您的 1Password 账户密码已出现在一次数据泄露中。该密码保护着您整个密码库的访问权限。请立即采取行动。为保障账户安全，请执行以下操作：更改您的 1Password 账户密码、启用双因素认证、检查账户活动。立即保护我的账户。如需协助或有疑问请联系我们，我们的团队随时提供一对一专业支持。”）
>
> **【Bitwarden 恶意 Facebook 广告文案】**
> * `"Warning: Your Passwords Are at Risk!"`（“警告：您的密码正处于风险之中！”）
>
> **【点击劫持网页诱饵按钮文案】**
> * `"yes"` / `"This content is sensitive, click yes if you really want to see it"`（“此内容较为敏感，如确需查看请点击是”） / `"Are you really 18?"`（“您确实已满 18 岁吗？”）

#### 阶段 2：诱导跳转、高仿商店落地与手动侧载 / 安装

* **行为序列与强迫交互**：
  1. **高仿钓鱼域跳转与追踪链绕过**：
     * 点击 LastPass 假维护邮件中的 `Create Backup Now` 按钮后，跳转至非官方域名 `mail-lastpass[.]com`；点击假遗产继承邮件中的撤销链接，跳转至伪造的 LastPass 认证页面。
     * 点击 1Password 假告警邮件中的 `Secure my account now` 按钮，请求经由 Mailchimp 合法追踪接口 `https://mandrillapp[.]com/track/click/30140187/onepass-word[.]com?p={long-identifier}` 跳转至仿冒域名 `onepass-word[.]com`（邮件中的 `Contact us` 链接则刻意指向合法的 `support.1password.com` 以降低怀疑）。
     * 点击 2026 年 7 月 LastPass 合规邮件链接后，跳转至 `https[:]//lastpasscompliance[.]com/`（GCP `34.132.187.133`），落地页仿冒第三方电子签名服务 `DocuSign` 并提示访客下载软件（SHA-256：`8ae49ed3cb1e076fd12eb1f5489f1be0c9be4264731b3afd4175cf3284bc1b79`）。
  2. **高仿 Chrome 商店与手动开启开发者模式侧载（Bitwarden 案例）**：点击 Facebook 恶意广告后经多次重定向进入高仿官方 Chrome Web Store 的钓鱼页；用户点击 `"Add to Chrome"` 后被重定向至 Google Drive 压缩包下载链接，随后页面一步步指引受害者解压文件、打开 `chrome://extensions`、开启开发者模式（Developer Mode）并手动加载已解压扩展（Sideloading），借此绕过浏览器商店安全审核。
  3. **下载运行签名木马化安装包（KeeLoader 案例）**：受害者在拼写仿冒站点或广告落地页下载并安装篡改版 `KeePass` 客户端 `KeeLoader`，因安装包附带受信任的代码签名证书，常规系统与应用校验难以直接拦截。
* **真实诱骗原话 / 界面文案**：

> **【LastPass 假维护邮件导出操作指引】**
> * `"How to create your backup: 1 Click the “Create Backup Now” button above 2 Select “Export Vault” from you account settings 3 Download and store your encrypted backup file securely"`（“如何创建备份：1 点击上方‘立即创建备份’按钮；2 在账户设置中选择‘导出密码库’；3 下载并安全保存您的加密备份文件”）
>
> **【Bitwarden 假商店页面按钮与侧载引导】**
> * `"Add to Chrome"`（“添加至 Chrome”）
> * 引导步骤：解压下载的 ZIP 文件 → 访问 `chrome://extensions` → 启用开发者模式（Developer Mode） → 手动加载已解压的扩展程序。

#### 阶段 3：端内强迫交互与凭据 / 密码库 / 扩展自动填充窃取

* **行为序列与强迫交互**：
  1. **网页表单索要主密码与针对通行密钥（Passkey）的降级诱导**：
     * `onepass-word[.]com` 与假 LastPass 网页在落地后直接呈现登录凭据输入表单，要求用户输入密码管理器主密码（Master Password）以“修改密码”“导出备份”或“终止遗产继承”。
     * LastPass 报告同时指出多起钓鱼站明确瞄准通行密钥（Passkeys）：通过诱导用户在恶意站点或假登录页注册新通行密钥、批准欺诈性设备同步或账户转移，或诱导用户关闭通行密钥并降级回传统弱登录凭据后再行窃取。
  2. **隐形 DOM 覆盖层窃取扩展自动填充（Clickjacking）**：恶意网页通过脚本篡改页面 DOM 结构，将密码管理器浏览器扩展用于选择并填充凭据的下拉菜单设为透明不可见，并将其精确覆盖在常规 Cookie 弹窗或“年满 18 岁”确认按钮上方；受害者单次点击诱饵按钮，实际上触发了密码管理器扩展的自动填充操作，在毫无察觉的情况下将自动填充数据交予页面脚本。
  3. **恶意扩展 DOM 篡改与隐私收集（Bitwarden 假扩展）**：用户安装或点击恶意扩展图标后，`popup.js` 篡改当前页面 DOM 显示虚假加载提示，同时 `background.js` 在安装事件触发时立即检索 `https://facebook.com` Cookie（特别是含用户 ID 的 `c_user`），并通过 `api.ipify.org` 与 `freeipapi.com` 获取受害者 IP 及地理位置。
  4. **修改版 KeePass 运行时窃密（KeeLoader）**：由于 `KeeLoader` 直接基于篡改后的 `KeePass` 源码编译，用户在正常界面输入主密码解锁密码库时，恶意逻辑即可在本地直接窃取用户凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗新增文字（`popup.js` 仅被描述为展示虚假加载提示 `fake loading messages`）。

#### 阶段 4：全面接管与横向收割

* **行为序列与强迫交互**：
  1. **密码库全量接管与通行密钥/多因素凭据窃取**：一旦主密码失守，攻击者即可导出或访问受害者密码库中保存的全部登录凭据、信用卡信息、个人资料（姓名与电话）、绑定于密码库的通行密钥或 TOTP 临时验证码（其中 Clickjacking 对单次点击可暴露单次临时 TOTP 码、登录凭据与支付信息，但据 1Password CISO 澄清，通行密钥绑定原站点且 TOTP 仅暴露单次短期验证码而不会泄露底层密钥）。
  2. **Facebook 商业广告账户与计费信息洗劫（Bitwarden 假扩展）**：`background.js` 窃取 Facebook Cookie 后调用 Facebook Graph API（`graph.facebook.com`）提取受害者个人 ID、姓名、商业账户（Business Accounts）、广告账户（Ad Accounts）以及关联的信用卡与账单信息，最终经 `sendData()` 编码回传至 Google Script C2 服务器，造成个人与企业广告账户资金盗刷。
  3. **企业内网横向渗透与勒索软件前站部署（KeeLoader）**：在窃取用户凭据的同时，`KeeLoader` 在受害主机部署 `Cobalt Strike` 信标，为关联 `BlackBasta` 勒索软件生态的 Initial Access Broker 提供深度内网访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **仿冒 Bitwarden 恶意 Chrome 扩展清单配置（`manifest.json` 节选）**：
  * 伪装名称为 `"Bitwarden Password Manager"`（版本号 `"0.0.1"`，采用 Manifest V3），通过 `service-worker-loader.js` 启动核心恶意后台脚本 `background.js`，并申请跨站拦截与读取 Cookie 所需的广泛权限：
```json
{
  "name": "Bitwarden Password Manager",
  "version": "0.0.1",
  "manifest_version": 3,
  "background": {
    "service_worker": "service-worker-loader.js",
    "type": "module"
  },
  "permissions": [
    "contextMenus",
    "storage",
    "cookies",
    "tabs",
    "declarativeNetRequest",
    "webNavigation",
    "webRequest",
    "management"
  ]
}
```
* **恶意扩展后台触发与窃密外传逻辑（`background.js` 与 `popup.js`）**：
  * 安装后立即注册监听回调触发 Cookie 收割，核心调用链为 `getFacebookCookies()` → `collectData()` → Facebook Graph API（`graph.facebook.com`）→ `sendData()`（回传至 Google Script URL C2）；`popup.js` 经混淆处理，负责读取 `https://facebook.com` 下的 `c_user` Cookie 并篡改网页 DOM 显示虚假加载状态：
```javascript
chrome.runtime.onInstalled.addListener(async details => {
  getFacebookCookies();
});
```
* **KeeLoader 源码级后门与签名伪装**：
  * 攻击者直接修改开源 `KeePass` 客户端源代码并使用受信任代码签名证书重新打包签名，在不破坏日常密码管理表象的前提下植入凭据窃取与 `Cobalt Strike` 信标投递功能。
* **LastPass 合规仿冒事件 IOC 归档**：
  * 发信域名与地址：`lastpassnewsletter[.]com`（IP `54.240.9.8`，Amazon SES）、`hello@lastpassnewsletter[.]com`
  * 仿冒落地页：`lastpasscompliance[.]com`（IP `34.132.187.133`，Google Cloud Platform，仿冒 `DocuSign` 下载页）
  * 关联下载样本 SHA-256：`8ae49ed3cb1e076fd12eb1f5489f1be0c9be4264731b3afd4175cf3284bc1b79`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [WithSecure Labs: KeePass trojanised in advanced KeeLoader malware campaign (2025-05)](https://www.withsecure.com/en/resources-hub/w-labs/keepass-trojanised-in-advanced-malware-campaign)
  * [Malwarebytes: Clickjack attack steals password managers' secrets (2025-08)](https://www.malwarebytes.com/blog/news/2025/08/clickjack-attack-steals-password-managers-secrets)
  * [Malwarebytes: Phishing scam uses fake death notices to trick LastPass users (2025-10)](https://www.malwarebytes.com/blog/news/2025/10/phishing-scam-uses-fake-death-notices-to-trick-lastpass-users)
  * [Malwarebytes: Phishers target 1Password users with convincing fake Watchtower breach alert (2025-10)](https://www.malwarebytes.com/blog/news/2025/10/phishers-target-1password-users-with-convincing-fake-breach-alert)
  * [Bitdefender Labs: Investigation of a Malicious Facebook Ad Campaign Targeting Bitwarden Users (2025)](https://www.bitdefender.com/en-gb/blog/labs/inside-bitdefender-labs-investigation-of-a-malicious-facebook-ad-campaign-targeting-bitwarden-users)
  * [Malwarebytes: Fake LastPass 24-hour maintenance emails target users (2026-01)](https://www.malwarebytes.com/blog/news/2026/01/fake-lastpass-maintenance-emails-target-users)
  * [LastPass Official Blog: Security Alert on July 2026 Lookalike Compliance Phishing Campaign (2026-07)](https://blog.lastpass.com/posts/july-2026-phishing-campaign-compliance)
