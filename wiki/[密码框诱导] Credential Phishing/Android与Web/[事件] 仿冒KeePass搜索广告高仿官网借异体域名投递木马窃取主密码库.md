# [事件] 仿冒KeePass搜索广告高仿官网借异体域名投递木马窃取主密码库

* **攻击类型**：密码管理器钓鱼与恶意广告投递（搜索引擎赞助广告劫持 / Punycode 国际化异体域名仿冒官网投递 FakeBat 木马；伪造密码泄露告警邮件窃取主密码凭据）
* **活跃时间与地区**：2023 年 10 月（KeePass 恶意广告及 FakeBat 投递事件）及 2025 年 9 月 25 日—10 月 3 日（1Password 伪造泄露告警邮件事件） · 全球密码管理器用户（含企业员工与个人用户） · 原文未披露具体发案总量或经济损失金额
* **涉事软件与样本**：
  * **被仿冒软件/品牌**：KeePass（开源密码管理器，仿冒版本 `KeePass 2.55`）、1Password（及旗下 Watchtower 安全监测功能）
  * **恶意家族**：FakeBat（木马加载器，隐藏于带有效数字签名的 `.msix` 安装包内含恶意 PowerShell 脚本）
  * **涉案域名与跳转链**：`keepasstacking[.]site`（恶意广告隐蔽重定向中间域名）、`xn--eepass-vbb[.]info` / `ķeepass[.]info`（使用拉脱维亚字母 `ķ` 的 Punycode 仿冒官网）、`xn--eepass-vbb[.]info/download/KeePass-2.55-Setup.msix`（恶意安装包下载链接）、`onepass-word[.]com`（1Password 仿冒凭据收割域名）、`mandrillapp[.]com/track/click/30140187/onepass-word[.]com?p={long-identifier}`（滥用 Mailchimp Mandrillapp 追踪跳转链接）
  * **涉案发信邮箱**：`watchtower@eightninety[.]com`（仿冒 1Password 官方域名 `@1password.com`）
  * **C2 与二阶段载荷**：`756-ads-info[.]xyz`（FakeBat C2 服务器）、`refreshmet[.]com/Package.tar.gpg`（后续下载载荷）
  * **样本哈希（SHA-256）**：`181626fdcff9e8c63bb6e4c601cf7c71e47ae5836632db49f1df827519b01aaa`（`KeePass-2.55-Setup.msix`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告占位与仿冒安全告警触达

* **行为序列与强迫交互**：
  1. **案例 A（KeePass 恶意搜索广告投递，2023 年 10 月）**：攻击者在 Google 搜索购买关键词广告位，当受害者搜索 `keepass` 时，恶意赞助广告（Sponsored）出现在官方自然搜索结果上方；该广告利用跟踪模板（tracking templates）在界面上直接展示官方 KeePass 图标、名称与看似合法的显示 URL `https://www.keepass.info`，诱导用户优先点击广告链接。
  2. **案例 B（1Password 伪造数据泄露告警邮件，2025 年 10 月 2 日）**：攻击者使用非官方发信地址 `watchtower@eightninety[.]com` 向目标用户（含 Malwarebytes 员工）定向发送仿冒 1Password Watchtower 安全告警邮件（2025 年 9 月 25 日 Hoax-Slayer 亦曾披露类似钓鱼行动），谎称其主密码已在数据泄露事件中暴露且整个密码库面临失陷风险，借助“立即采取行动”按钮诱导点击。
* **真实诱骗原话 / 界面文案**：

> **【Google 恶意赞助广告展示文案（案例 A）】**
> * `"KeePass - Downloads"`（KeePass - 下载）
> * `"You can store all your passwords in one database. KeePass is a open source password manager."`（你可以将所有密码存储在同一个数据库中。KeePass 是一款开源密码管理器。）
>
> **【仿冒 1Password Watchtower 泄露告警邮件原文（案例 B）】**
> * `"Your 1Password account has been compromised"`（您的 1Password 账户已遭泄露）
> * `"Unfortunately, Watchtower has detected that your 1Password account password has been found in a data breach. This password protects access to your entire vault."`（遗憾的是，Watchtower 检测到您的 1Password 账户密码已在一次数据泄露事件中被发现。该密码保护着您整个密码库的访问权限。）
> * `"Take action immediately"` / `"To keep your account secure, please take the following actions: – Change your 1Password account password – Enable two-factor authentication – Review your account activity"` / `"Secure my account now"`（立即采取行动 / 为保障您的账户安全，请执行以下操作：– 更改您的 1Password 账户密码 – 启用双因素认证 – 检查您的账户活动 / 立即保护我的账户）
> * `"If you need help securing your account, or have any questions, contact us. Our team is on hand to provide expert, one-on-one support."`（如果您在保护账户安全方面需要帮助或有任何疑问，请联系我们。我们的团队随时为您提供专业的一对一支持。）

![阶段 1 实景（报告原图）：Google 搜索 keepass 时排在自然结果上方的恶意赞助广告截图，展示官方图标与显示域名 https://www.keepass.info](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-1bc279c540_4dc75fb8.png)

#### 阶段 2：隐蔽过滤跳转与高仿网站/钓鱼页落地

* **行为序列与强迫交互**：
  1. **案例 A（Cloaking 过滤与 Punycode 异体域名仿冒站）**：用户点击 Google 恶意广告后，流量首先经由临时中转域名 `keepasstacking[.]site` 的隐蔽重定向服务（cloaking service），过滤掉沙箱、安全爬虫与非真实受害者后，仅将真实目标跳转至国际化域名 `xn--eepass-vbb[.]info`（浏览器地址栏渲染为 `ķeepass.info`）。该页面复制了 KeePass 官方下载页视觉布局与徽标，仅在地址栏字母 `k` 下方存在极细微的拉脱维亚字符 `ķ` 附加符号（且正文存在提示下载 `.exe` 而按钮实为 `.msix` 的文案破绽）。
  2. **案例 B（邮件追踪链接跳转至相似拼写钓鱼域名）**：受害者悬停或点击邮件中的 `Secure my account now` 按钮后，请求经由 Mailchimp 旗下事务邮件追踪域名 `mandrillapp[.]com/track/click/30140187/onepass-word[.]com?p={long-identifier}` 跳转至抢注钓鱼域名 `onepass-word[.]com`（而邮件内的 `Contact us` 链接则指向合法的 `support.1password.com` 以降低怀疑）；至 2025 年 10 月 3 日，该钓鱼域名被安全厂商标记后，Mandrillapp 拦截了跳转并显示错误提示。
* **真实诱骗原话 / 界面文案**：

> **【高仿 KeePass 异体域名下载页界面文案（案例 A）】**
> * `"Getting KeePass - Downloads"` / `"Here you can download KeePass:"` / `"KeePass 2.55"` / `"Installer for Windows (2.55):"` / `"Download Now KeePass-2.55-Setup.msix"`（获取 KeePass - 下载 / 您可以在此下载 KeePass：/ KeePass 2.55 / Windows 安装程序 (2.55)：/ 立即下载 KeePass-2.55-Setup.msix）

![阶段 2 实景（报告原图）：Punycode 异体域名 ķeepass.info 高仿下载页截图，红箭头标注字母 k 下方细微字符差异及 KeePass-2.55-Setup.msix 下载按钮](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-1bc279c540_171ce405.png)

#### 阶段 3：诱导安装恶意签名包或提交主密码凭据

* **行为序列与强迫交互**：
  1. **案例 A（下载并执行带有效数字签名的恶意 MSIX）**：受害者信任高仿下载页并点击绿色 `Download Now` 按钮，下载 `KeePass-2.55-Setup.msix`（SHA-256：`181626fdcff9e8c63bb6e4c601cf7c71e47ae5836632db49f1df827519b01aaa`）。由于该 `.msix` 安装包附带有效的数字签名，进一步削弱了终端用户的安全戒备并诱导其双击运行安装。
  2. **案例 B（诱导在仿冒表单中提交 1Password 登录凭据）**：在域名被安全厂商封堵前访问 `onepass-word[.]com` 的早期受害者，会看到专门索要 1Password 账户登录凭据的在线表单，被诱导直接输入其保护整个密码库的主凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步交互弹窗或表单具体提示文案。

#### 阶段 4：载荷植入、C2 回联与密码库失陷风险

* **行为序列与强迫交互**：
  1. **案例 A（FakeBat PowerShell 执行与后续人工侦察载荷投递）**：受害者运行恶意 `.msix` 安装包后，包内隐藏的恶意 PowerShell 脚本（归属 FakeBat 家族）启动执行，主动连接指挥控制服务器 `756-ads-info[.]xyz` 通报新感染主机信息，随后从 `refreshmet[.]com/Package.tar.gpg` 拉取后续载荷，为攻击者开展人工横向侦察及窃取本地 KeePass 密码库或主机凭据创造条件。
  2. **案例 B（密码库全部凭据与身份被盗风险）**：一旦受害者在 `onepass-word[.]com` 表单提交 1Password 登录凭据，凭据将直接回传给钓鱼团伙，使攻击者能够导出目标保存在密码管理器中的全部网站登录账密并实施账户接管或身份盗窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **Punycode 国际化域名视觉欺骗**：攻击者注册包含拉脱维亚字母 `ķ` 的国际化域名，ASCII Punycode 编码为 `xn--eepass-vbb[.]info`，在浏览器地址栏渲染为 `ķeepass[.]info`，与官方域名 `keepass.info` 仅存在字母 `k` 下方的极微弱附加符号差异；配合 Google 广告跟踪模板及 `keepasstacking[.]site` 的沙箱/爬虫过滤（cloaking），形成双层视觉与检测绕过。
* **数字签名 MSIX 封装与 FakeBat PowerShell 加载链**：恶意载荷打包为带有效数字签名的 Windows 安装包 `KeePass-2.55-Setup.msix`（SHA-256：`181626fdcff9e8c63bb6e4c601cf7c71e47ae5836632db49f1df827519b01aaa`），解压后内部嵌入 FakeBat 家族恶意 PowerShell 代码，运行后向 `756-ads-info[.]xyz` 回传受害端上线信标并请求二阶段加密归档载荷 `refreshmet[.]com/Package.tar.gpg`。
* **第三方事务邮件服务重定向滥用**：1Password 钓鱼邮件借道合法邮件追踪服务 `mandrillapp[.]com/track/click/...` 跳转至 `onepass-word[.]com`，但因 Mandrillapp 具备已知钓鱼站点拦截策略，在目标域名被安全厂商标黑次日（10 月 3 日）即返回 `bad url - reference number: {23 character string}` 错误而阻断后续访问。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Clever malvertising attack uses Punycode to look like KeePass's official website](https://www.malwarebytes.com/blog/threat-intel/2023/10/clever-malvertising-attack-uses-punycode-to-look-like-legitimate-website)
  * [Malwarebytes: Phishers target 1Password users with convincing fake breach alert](https://www.malwarebytes.com/blog/news/2025/10/phishers-target-1password-users-with-convincing-fake-breach-alert)
