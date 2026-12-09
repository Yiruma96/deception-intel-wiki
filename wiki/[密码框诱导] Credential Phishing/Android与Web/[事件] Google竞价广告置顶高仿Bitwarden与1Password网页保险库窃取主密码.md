# [事件] Google 竞价广告置顶高仿 Bitwarden 与 1Password 网页保险库窃取主密码

* **攻击类型**：Web 凭据钓鱼（搜索引擎竞价恶意广告 Malvertising + 近形域名克隆 Web Vault + 强制索取 `Secret Key` 与主密码）
* **活跃时间与地区**：2023 年 1 月披露（关联本地移动样本捕获于 2023-02-28） · 全球桌面与移动互联网用户 · **定量指标**：Malwarebytes 披露单次搜索 `"1password"` 即可在首页顶部出现两条赞助商广告（真假并列）；单套钓鱼页即可同时收割邮箱、主密码（Master Password）及 1Password 专属 `Secret Key`，一旦得手即可解密接管受害者密码保险库中存储的全部网站登录凭据（涉案域后续已下线）。
* **涉事软件与样本**：
  * **被仿冒密码管理器与官网**：`1Password`（正版域名 `www.1password[.]com`、`my.1password[.]com/signin`）；原档案亦提及同类针对 `Bitwarden`（正版 `vault.bitwarden[.]com`）的竞价广告钓鱼行动。
  * **钓鱼域名与着陆页**：`www.start1pasword[.]com`（Malwarebytes 正文亦记作 `start1password[.]com`，实拍广告展示域少一个 `s`）、`my1pasword[.]com/signin`（Malwarebytes 正文亦对比记作 `my1password[.]com`，较正版 `my.1password[.]com` 仅缺失一个点号）；原档案另收录仿冒 Bitwarden 域名 `bitwardenlogin[.]com`。
  * **关联归档本地 Android 实样（`Joker-Fleeceware-SmsSpy`）**：伪装 AI 绘画工具 `Divergent imagination-AI Art`（包名 `com.pude.archo.aiart`，v`targetSdk=31` / `minSdk=21`，`7,248,797` 字节），伪造自签名证书主体 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（证书 SHA-256 指纹：`52 ED D0 E9 B5 38 90 BF 8E 5C 53 2B D3 F8 4C FB EC D0 A6 F2 28 97 0E FF 82 3E 27 15 B0 E0 BE F3`），完整样本 SHA-256：`8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9`（[样本总库路径](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Joker-Fleeceware-SmsSpy_8734e2533ae5_8734e2533ae53516.apk)）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索品牌词竞价投流与真假赞助商广告混排

* **行为序列与强迫交互**：
  1. 攻击者通过 Google Ads 购买热门密码管理器品牌词（如 `"1password"`、`"Bitwarden"`）的搜索竞价广告，凭借动态竞价指标 `Ad Rank` 使仿冒 HTTPS 广告直接出现在搜索结果顶部位置。
  2. Malwarebytes 实测检索 `"1password"` 时，搜索结果最上方并列出现两条带有 `"Ad"` 标识且均为 `https://` 协议的赞助商广告：第一条指向正版 `https://www.1password[.]com/`，紧邻其下的第二条则指向形似假域名 `https://www.start1pasword[.]com/`（仅少了一个字母 `s`），且广告标题与描述高度冒充 1Password 官方品牌，令不熟悉域名拼写细节的用户极难分辨。
* **真实诱骗原话 / 界面文案**：

> **【Google 搜索仿冒赞助商广告文案（`www.start1pasword[.]com`）】**
> * `"Ad · https://www.start1pasword.com/"`（广告展示链接：少一个 `s` 的近似仿冒域名）
> * `"Login now - Password Manager"`（广告主标题：「立即登录 - 密码管理器」）
> * `"1Password remembers all your passwords for you to help keep account information"`（广告摘要：「1Password 为您记住所有密码，助力保护账户信息」）

![阶段 1 实景（报告原图）：Google 搜索 1password 出现真假两条 HTTPS 赞助商广告并列，假广告显示 start1pasword.com 与 Login now - Password Manager 诱饵文案](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-7f835ccd16_90395c02.png)

#### 阶段 2：点击广告跳转近形域名承载的 1:1 克隆 Web Vault 页面

* **行为序列与强迫交互**：
  1. 受害者点击仿冒赞助商广告 `www.start1pasword[.]com` 后，页面跳转至攻击者搭建的 1:1 像素级克隆登录页 `https://my1pasword[.]com/signin`（或正文所述 `my1password[.]com`，仅将官方子域 `my.1password.com` 中的点号去除，其余视觉布局、1Password 锁孔徽标、标签页标题 `"1Password — Password Manager"` 及右侧 `"Unlock 1Password with SSO"` 宣传横幅均与官网完全一致）。
  2. 原档案亦记录同批次针对 Bitwarden 的行动将用户引流至 `bitwardenlogin[.]com` 仿冒网页保险库（Web Vault）界面。
* **真实诱骗原话 / 界面文案**：

> **【高仿 1Password 登录页右侧同步复刻横幅】**
> * `"Coming soon"` / `"Unlock 1Password with SSO"`（右侧宣传文案：「即将推出 / 使用单点登录解锁 1Password」）

#### 阶段 3：强制索取 `Secret Key` 与主密码的表单诱导

* **行为序列与强迫交互**：
  1. 与正版 1Password 登录行为不同（正版网页端会从浏览器本地数据库自动读取 `Secret Key`，仅在清理缓存、长期未用或新设备/新浏览器登录时才要求补填），仿冒登录页 `my1pasword[.]com/signin` 在表单顶部专门插入一条蓝色提示框，强迫所有访客必须手动输入平时极少重新填写的 **密钥（`Secret Key`）**。
  2. 表单依次要求受害者填写注册邮箱（`Email`）、密钥（`Secret Key`）与主密码（`Password`），并附带与官网一致的 `"Find your Secret Key"` 引导链接及 `"This is a public or shared computer"` 勾选框，诱骗受害者点击蓝色 `"Sign In"` 按钮一次交出完整解密要素。
* **真实诱骗原话 / 界面文案**：

> **【高仿 `my1pasword[.]com/signin` 登录表单与强制索密提示】**
> * `"Sign in to your 1Password account"`（页面主标题：「登录您的 1Password 账户」）
> * `"Your account requires a Secret Key. You can find this in your Emergency Kit."`（蓝色高亮强制提示框：「您的账户需要密钥（Secret Key）。您可以在应急包（Emergency Kit）中找到它。」）
> * `"Email"` / `"Secret Key"`（含 `"Find your Secret Key"` 辅助链接） / `"Password"` / `"This is a public or shared computer"` / `"Sign In"`（表单字段、共用设备选项与登录按钮）

![阶段 3 实景（报告原图）：正版 my.1password.com/signin 与高仿钓鱼页 my1pasword.com/signin 逐像素对比，钓鱼页额外强制弹出需要 Secret Key 的蓝色提示框](../../assets/report_screenshots/p2_cred/www-malwarebytes-com-7f835ccd16_592ae2f9.png)

#### 阶段 4：保险库全量解密与名下账户批量接管

* **行为序列与强迫交互**：
  1. 受害者提交邮箱、主密码与 `Secret Key` 后，攻击者即同时掌握解密 1Password 云端保险库所需的全部核心凭据（仅获邮箱与主密码无法独立解库，故钓鱼站必然强制索取 `Secret Key`）。
  2. 攻击者随即可解锁并读取受害者保险库中存储的全部关联站点账密、银行与企业系统凭据，进而实施批量账号接管与资金/数据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Web 克隆页与域名前缀混淆特征（Malwarebytes 披露）**：
  * **点号缺失与单字母拼写畸变（Typosquatting）**：正版广告域名 `www.1password.com` 与真实登录页 `my.1password.com/signin` 分别被替换为 `www.start1pasword.com`（缺失一个 `s`）与 `my1pasword.com/signin` / `my1password.com`（缺失子域点号 `.` 且/或拼写少 `s`），均启用正规 HTTPS 证书以降低浏览器地址栏告警概率。
  * **业务机制逆向利用**：由于 1Password 端到端加密架构依赖「主密码 + `Secret Key`」双要素派生解密密钥，仿冒页在表单顶部固定注入 `"Your account requires a Secret Key. You can find this in your Emergency Kit."` 蓝色提示框，精准绕开用户对「为何网页突然要求填写 Emergency Kit 密钥」的警惕。
* **关联归档移动端样本 `Joker`（`8734e253`）静态逆向特征**：
  * 本案另关联归档一例同属 2023 年初在野捕获的 Android 实样 `com.pude.archo.aiart`（桌面名 `Divergent imagination-AI Art`，首次捕获于 2023-02-28，属于 `Joker / Bread` 家族恶意计费与短信木马，与上述 Web 密码管理器竞价钓鱼页并非同一载荷，系按涉密事件关联归档的移动端样本）。
  * **低权限与伪造证书**：该样本为未加壳标准 APK（含 2 个 DEX 文件，总计 `9,843,736` 字节），Manifest 声明权限精简且无无障碍服务声明（`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`），却使用伪造的谷歌组织主体自签名证书签发（`O=Google Inc., L=Mountain View, ST=California, C=US`）。
  * **DEX 敏感行为与内嵌 Web 资产**：DEX 明文命中 `AgentWeb`（`webview_js_interface`）、`dynamic_dex_loader`、`package_installer_session`、`keyguard_pin_check`、`AccessibilityNodeInfo` 与 `MediaProjection` 等接口调用，且 APK 内嵌 14 份 HTML/JS 资产，用于通过后台隐藏 WebView 静默加载远端页面并截取短信验证码（OTP）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Google Sponsored Ads Target Password Managers](https://www.malwarebytes.com/blog/threat-intel/2023/01/google-sponsored-ads-malvertising-targets-password-manager)
* **真实下载样本（关联归档 Android 实样）**：
  * MalwareBazaar 来源档案：[https://bazaar.abuse.ch/sample/8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9/](https://bazaar.abuse.ch/sample/8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9/)
  * 完整 SHA-256：`8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Joker-Fleeceware-SmsSpy_8734e2533ae5_8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Joker-Fleeceware-SmsSpy_8734e2533ae53516.apk`
