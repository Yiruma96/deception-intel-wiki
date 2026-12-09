# [APT] Winter Vivern仿冒欧洲政务与外交在线安全扫描页诱骗运行恶意脚本

* **攻击类型**：仿冒政务安全扫描页钓鱼与邮件门户反射 XSS/CSRF 凭据窃取（多渠道鱼叉诱骗 + 假扫描器载荷投递）
* **活跃时间与地区**：2021 年起持续活跃，重点波段集中于 2022 年中至 2023 年 3 月 · 波及波兰、乌克兰、意大利、立陶宛、斯洛伐克、印度、梵蒂冈及美国 · 针对欧洲多国政务/外交/军方部门、美国民选官员与幕僚及涉乌私营电信企业
* **涉事软件与样本**：威胁组织别名 `Winter Vivern` / `UAC-0114` / `TA473`；仿冒平台涵盖波兰中央网络犯罪打击局（`cbzc.policja.gov.pl`）、乌克兰外交部与安全局、波兰众议院邮箱（`inotes.sejm.gov.pl`）、印度政务邮箱（`email.gov.in`）及 `Hochuzhit.com` 项目；恶意载体包含 `APERETIF`（`SystemProtector.pdb`）木马、伪装杀软批处理加载器、恶意宏表格及定制 Zimbra/Roundcube 网页脚本；涉及漏洞 `CVE-2022-27926`、`CVE-2022-30190`；主要钓鱼/C2 域名包括 `troadsecow[.]com`、`ocspdep[.]com`、`security-ocsp[.]com`、`ocs-romastassec[.]com`、`marakanas[.]com`、`bugiplaysec[.]com`、`oscp-avanguard[.]com`；披露样本 SHA-1 含 `f39b260a9209013d9559173f12fbc2bd5332c52a`、`a19d46251636fb46a013c7b52361b7340126ab27` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与高仿政务诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者先借助扫描工具排查未修补的公开网页邮箱与边缘站点，再通过已被攻陷的 WordPress 邮箱账户投递鱼叉式钓鱼邮件，并伪造发件人显示为受害组织内部人员或相关外交同行。
  2. 邮件正文往往嵌入目标机构或权威网站的真实合法网址作为视觉掩护，但超链接实际指向攻击者控制的跳板域名（URI 中常携带目标哈希与组织标识）或携带 `CVE-2022-27926` 参数的反射 XSS 链接。
  3. 针对不同波次目标，攻击者还单独搭建了高度仿冒波兰中央网络犯罪打击局（CBZC）、乌克兰外交部与安全局官网的钓鱼页面，以及仿冒印度政务邮箱的登录页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒波兰网警页面在“重要公告”中宣称该局正开展信息安全专项行动，向曾遭黑客攻击的公民发送邮件以防止机密数据泄露，并列出系统性能下降、应用频繁崩溃、浏览器卡顿与文件访问受阻等“中招症状”。

#### 阶段 2：诱导下载“官方安全扫描器”或访问恶意门户

* **行为序列与强迫交互**：
  1. 在仿冒波兰 CBZC 的网页中，页面顶部展示警察徽标，底部拼贴欧警署（Europol）、国际刑警组织（Interpol）、NASK 与 CEPOL 标识以制造权威背书，并在“操作指引”中引导用户点击 `Ściągnij`（下载）按钮获取所谓官方扫描软件。
  2. 针对 `Hochuzhit.com` 等俄乌冲突相关议题目标，则诱导受害者下载并打开包含宏命令的 Excel 电子表格诱饵，或点击重定向至假冒在线安全门户的链接。
* **真实诱骗原话 / 界面文案**：

> **【仿冒波兰网警页面核心按钮与提示】**
> * `"WAŻNY KOMUNIKAT"`（重要公告）
> * `"Instrukcja: a) Pobierz nasze oprogramowanie! [Ściągnij] b) Uruchom program (ponieważ opracowany program nie jest produktem publicznym, może być konieczne potwierdzenie działań użytkownika podczas uruchamiania)."`（操作指引：a) 下载我们的软件！[下载] b) 运行程序（由于所开发程序并非公开产品，启动时可能需要用户手动确认操作）。）

![阶段 2 实景（报告原图）：仿冒波兰中央网络犯罪打击局官网的虚假安全通知与下载诱导页面](../assets/report_screenshots/p5_apt/www-sentinelone-com-f8ee25108f_e80d6d7f.png)

#### 阶段 3：端内强迫交互、安全告警绕过与假错误凭据诱导

* **行为序列与强迫交互**：
  1. 若走扫描器路线，假页面提前话术铺垫“该工具非公开产品、运行需手动确认”，诱导用户在 Windows 系统拦截提示出现时强行放行恶意批处理脚本或 `APERETIF` 可执行文件。
  2. 若走 Zimbra 网页邮箱路线，受害者点击含漏洞参数的链接后，浏览器在真实邮箱域下加载多层混淆的定制 JavaScript，模拟原生登录错误界面并提示用户重新输入账号与密码。
* **真实诱骗原话 / 界面文案**：

> **【恶意登录脚本伪造错误提示】**
> * `"The username or password is incorrect. Verify that CAPS LOCK is not on, and then retype the current username and password."`（用户名或密码不正确。请确认大写锁定未开启，然后重新输入当前用户名和密码。）

#### 阶段 4：后台载荷拉取、令牌劫持与敏感数据窃取

* **行为序列与强迫交互**：
  1. 假扫描器在前端模拟扫描目录并展示伪造查杀结果的同时，后台调用 PowerShell 拉取远端后续指令或向 C2 域名（如 `marakanas[.]com`、`ocs-romastassec[.]com`）回传终端身份信息。
  2. 网页邮箱路线中的定制脚本则在后台提取受害者输入的用户名、密码以及 Cookie/页面中的有效 CSRF 会话令牌，缓存至攻击者服务器并自动尝试登录目标官方邮箱窃取外交与政务通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（数据窃取与远控通信均在后台静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **脚本化替代与假扫描伪装**：早期 `APERETIF` 为 Visual C++ 编写的 PE32 可执行文件，后续演进为伪装病毒扫描器的批处理与 PowerShell 解释型脚本组合，通过忽略证书校验及动态加载远端脚本降低静态检测命中率，并借用被攻陷的合法 WordPress 站点托管初始载荷。
* **目标专属网页脚本定制**：针对特定政府 Zimbra 9.0.0（`CVE-2022-27926`）及 Roundcube 门户逐一逆向其原生前端逻辑，构造多层 Base64 嵌套混淆脚本，在原门户界面上下文中完成 DOM 解析、登录表单回填及 CSRF 令牌截取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne: Winter Vivern | Uncovering a Wave of Global Espionage](https://www.sentinelone.com/labs/winter-vivern-uncovering-a-wave-of-global-espionage)
  * [Proofpoint: Winter Vivern Uses Zimbra Vulnerability to Target NATO Email](https://www.proofpoint.com/us/blog/threat-insight/exploitation-dish-best-served-cold-winter-vivern-uses-known-zimbra-vulnerability)
