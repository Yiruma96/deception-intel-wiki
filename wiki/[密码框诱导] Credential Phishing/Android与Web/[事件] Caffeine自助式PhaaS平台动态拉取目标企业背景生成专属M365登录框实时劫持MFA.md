# [事件] Caffeine自助式PhaaS平台动态拉取目标企业背景生成专属M365登录框实时劫持MFA

* **攻击类型**：全开放自助式钓鱼即服务（PhaaS）× PDF 内嵌恶意二维码（Quishing）投递 × Cloudflare 反爬盾牌与地理封锁 × 动态企业品牌化 M365 登录框渲染 × 对抗中间人（AiTM）WebSocket 实时劫持 2FA 与会话 Cookie
* **活跃时间与地区**：2022 年 3 月由 Mandiant 首次在欧洲某建筑咨询公司捕获（2022 年 10 月披露 Caffeine）；2023 年在 Telegram 宣布品牌重塑为 **ONNX Store** 并迁移至 Telegram 机器人驱动；2024 年 2–6 月 EclecticIQ 监测到其集中攻击 EMEA（欧洲、中东和非洲）与 AMER（美洲）地区的银行、私人基金及信用合作社服务商（如服务美国国防部人员及退伍军人的 Navy Federal Credit Union） · 内置英文、中文及俄文（Mail[.]ru）多语种模板 · 定价：Caffeine 基础订阅约 **$250/月**；ONNX Store 套餐包括 Webmail Normal（**$150/月**）、Office Normal（**$200/月**）、Office Redirect Service（**$200/月**，号称 FUD 跳转链接）及 Office 2FA Cookie Stealer（**$400/月**）
* **涉事软件与样本**：
  * 恶意平台与运营者：Caffeine → ONNX Store；EclecticIQ 高置信度评估开发者及维护者为阿拉伯语背景威胁行为者 `MRxC0DER`（别名 `mrxcoderxx`）
  * 平台核心域与控制面：`caffeines[.]store`（104.26.7[.]11）、`caffeinefiles[.]click`（104.21.6[.]210）、`caffeines[.]space`（185.163.46[.]131）、`Onnx[.]su`（5[.]181[.]156[.]247）
  * Telegram 运维与窃密回传通道：`@ONNXIT`（客服支持）、`@ONNX2FA_bot`（接收窃取的 2FA 令牌）、`@ONNXNORMAL_bot`（接收 M365 登录凭据）、`@ONNXWEBMAIL_bot`（控制 Webmail 发信服务器）、`@ONNXKITS_BOT`（订单支付与追踪）
  * 伪装载体与目标服务：Microsoft 365 登录框、Adobe / M365 主题 PDF 附件（由开源 HTML 转 PDF 工具 `dompdf` 生成）、`bing.com` 可信域名重定向滥用、中文/俄文（Mail[.]ru）及传真/文件共享钓鱼邮件模板
  * 侦察、抗封堵与托管特征：调用 `ip-api[.]io`（192.99.71[.]107）、`ipapi[.]co`、`httbin[.]org` 采集客户端网络元数据；滥用 Cloudflare anti-bot CAPTCHA 与 IP 代理；SSL 证书签发机构多为 Google Trust Services LLC（`GTS CA 1P5`），域名注册集中于 NameSilo 与 `EVILEMPIRE-AS`，并在群组推销防弹 RDP 托管（标榜“Ignore all abuse reports”）
  * 已披露钓鱼/跳板域名与 URL：`eduardorodiguez9584[.]ongraphy[.]com`（134.209.156[.]27）、`oculisticaspizzirri[.]it/fill/`（136.243.82[.]137，被入侵的意大利眼科诊所 WordPress 站点）、`authmicronlineonfication[.]com`、`verify-office-outlook[.]com`、`stream-verify-login[.]com`、`zaq[.]gletber[.]com`、`v744[.]r9gh2[.]com`、`bsifinancial019[.]ssllst[.]cloud`、`473[.]kernam[.]com`、`docusign[.]multiparteurope[.]com`、`56789iugtfrd5t69i9ei9die9di9eidy7u889[.]rhiltons[.]com`、`agchoice[.]us-hindus[.]com`
  * 关键工具包文件 MD5：
    * `index.php`（Caffeine 混淆主入口）：`ce9a17f9aec9bd2d9eca70f82e5e048b`
    * `config.json`（Caffeine 默认配置）：`684b524cef81a9ef802ed3422700ab69`
    * `file.htm`（Caffeine JS 跳转页）：`60cae932b80378110d74fe447fa518d6`
    * `favicon.ico`（默认夹带的微软图标）：`12e3dac858061d088023b2bd48e2fa96`
    * ONNX API 过期静态页 MD5：`77e03c77a2bdbc09d5279fa316a35db0`
    * ONNX 恶意 QR PDF 样本 MD5：`0250a5ba26791e7ffddb4b294d486479`
  * 恶意 PDF 样本及 API 错误页 SHA-256（11 个，来自 EclecticIQ）：
    * `432b1b688e21e43d2ccc68e040b3ecac4734b7d1d4356049f9e1297814627cb3`
    * `47b12127c3d1d2af24f6d230e8e86a7b0c661b4e70ba3b77a9beca4998a491ea`
    * `51fdaa65511e7c3a8d4d08af59d310a2ad8a18093ca8d3c817147d79a89f44a1`
    * `f99b01620ef174bb48e22e54327ca9cffa4520868f49a41c524b81ab6d935070`
    * `52e04c615b08af10b4982506c1cee74cb062116d31f0300ed027f6efd3119b1a`
    * `3d58733b646431a60d39394be99ff083d6db3583796b503e8422baebed8d097e`
    * `702008cae9a145741e817e6c6566cd1d79c737d51b718f13a2d16d72a00cd5a7`
    * `908af49857b6f5d1e0384a5e6fc8ee53ca1df077601843ebdd7fc8a4db8bcb12`
    * `d3b03f79cf1d088d2ed41e25c961e9945533aeabb93eac2d33ebc4b589ba6172`
    * `4751234ac4e1b0a5d4685b870de1ea1a7754258977f5d1d9534631c09c748732`
    * `0f5be6f53fe198ca32d82a75339fe832b70d676563ce8b7ca446d1902b926856`（ONNX Store API 过期静态错误页）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免邀请注册部署、多语种邮件诱饵与 PDF 二维码投递

* **行为序列与强迫交互**：
  1. 攻击者无需现有会员推荐，仅凭邮箱即可在 Caffeine 开放平台注册账号（在演进后的 ONNX Store 中则直接通过 `@ONNXKITS_BOT` 选用加密货币支付月费并下单），在自助面板配置动态 URL 参数模式、CIDR IP 黑名单与国家来源屏蔽策略，并生成专属许可证 Token 将工具包上传部署至被入侵的第三方站点（如存在脆弱插件的 WordPress 网站）或专用主机。
  2. 借助平台自带的 Python 或 XAMPP PHP 群发工具嵌入默认 HTML 钓鱼邮件模板——涵盖假传真通知、Microsoft 文件共享、中文网页邮箱与俄语 Mail[.]ru 模板——在邮件中携带预设收件人邮箱参数的动态链接；例如 2022 年 3 月针对欧洲建筑咨询公司的攻击即投递了指向 `eduardorodiguez9584[.]ongraphy[.]com` 的诱饵链接。
  3. 2024 年升级为 ONNX Store 后，针对金融机构的行动大量改用“Quishing”策略：在钓鱼邮件中附带由 `dompdf` 生成的 PDF 文档，冒充 Adobe 或 Microsoft 365 发送薪资调整或员工手册通知，内嵌恶意二维码，诱使员工使用缺乏企业终端检测防护的个人手机扫码访问，绕过邮件网关 URL 检测。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（多语种邮件与金融行业 PDF 诱饵主题）】**
> * 平台默认内置的 HTML 邮件诱饵伪装为假传真通知（fake fax）、Microsoft 文件共享通知（Microsoft file share）、中文网页邮箱验证提醒以及俄文 Mail[.]ru 登录提醒。
> * 在面向金融机构（包括 Navy Federal Credit Union）的 PDF 附件中，诱饵文档冒用 Adobe 或 Microsoft 365 品牌视觉，以「HR 部门薪资更新（HR department salary updates）」或「员工手册（employee handbooks）」为理由，引导收件人扫描文档中央附带的二维码。

![阶段 1 实景（报告原图）：Mandiant 绘制的典型凭据钓鱼四阶段攻击流示意图](../../assets/report_screenshots/p2_cred/cloud-google-com-50be373440_bdc816e6.png)

#### 阶段 2：反爬沙箱过滤、Cloudflare 盾牌与可信域名多级跳转

* **行为序列与强迫交互**：
  1. 受害者点击邮件链接或用手机扫描 PDF 二维码后，先落入第一阶段重定向页（如 `file.htm` 或利用 ONNX Office Redirect Service 滥用 `bing.com` 等可信域名的跳转链）。
  2. 页面内嵌经加密混淆并带反 JS 调试机制的脚本在加载时动态解密，调用 `ip-api[.]io`、`ipapi[.]co` 与 `httbin[.]org` 采集访客浏览器名称、IP 地址与地理位置信息，据此屏蔽安全扫描器、沙箱及非目标国家 IP。
  3. ONNX Store 还在落地页前端套用 Cloudflare 反机器人人机验证（CAPTCHA）与 IP 代理隐藏真实源站，延迟安全团队下线处置，仅将真实目标访客放行至第二阶段诱饵页（如被入侵的 `oculisticaspizzirri[.]it/fill/`）。若攻击者配置有误或未按月续费导致 API Key 失效，页面将回显平台错误提示并附带 Telegram 客服链接。
* **真实诱骗原话 / 界面文案**：

> **【ONNX Store 套件 API 失效/配置异常界面原话】**
> * `"Your API has been expired"`（直译：「您的 API 已过期」）
> * `"Please contact ONNX SUPPORT"`（直译：「请联系 ONNX 支持」，链接指向 `https://t.me/ONNXIT`）

#### 阶段 3：动态拉取企业品牌渲染专属 M365 登录框与 AiTM 实时收集 2FA

* **行为序列与强迫交互**：
  1. 通过前置筛选的受害者进入最终登录页面，页面不仅在视觉与 `favicon.ico` 上 1:1 复刻 Microsoft 365 登录框，还会依据跳转 URL 携带的收件人邮箱参数自动预填账号，并动态拉取呈现受害者所属企业的官方品牌背景与 Logo，极大降低企业员工戒心。
  2. 受害者在企业定制登录框中输入账户密码后，页面不会结束流程，而是切入 `section_otp` 阶段弹窗/界面要求输入多因素认证（2FA）一次性动态口令（OTP）并点击验证按钮（`btn_verifyotp`）。
  3. 底层解密后的 JavaScript 代码通过 `sendAndReceive()` 函数建立的 **WebSockets** 双向持久化信道，无需频繁发起 HTTP 请求即可将密码与实时 OTP 毫秒级回传至攻击者服务端；若服务端返回验证失败，界面立即向受害者显示错误提示并引导其重新输入正确 OTP，直至校验通过后重定向至正常页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（企业定制 M365 登录框与 OTP 校验交互）】**
> * 高仿 Microsoft 365 登录界面预填受害者企业邮箱并展示其所在公司专属品牌外观，诱导输入登录密码并随后切换至一次性验证码（OTP）核验界面；若受害者输入错误 OTP，页面会显示相应错误提示信息并要求重新输入直至验证成功。

#### 阶段 4：会话 Cookie 实时中继窃取、Telegram Bot 分发与 BEC / 勒索变现

* **行为序列与强迫交互**：
  1. 攻击者利用 Adversary-in-the-Middle（AiTM）代理架构，在受害者输入凭据与 2FA 令牌的有效窗口期内实时向微软官方认证服务发起登录，直接截获高权限认证会话 Cookie，彻底绕过基于短信/OTP 的多因素认证防护。
  2. 窃取到的 M365 账密与 2FA/会话令牌通过后端配置（`send_to_telegram` / `telegram_user_id`）及专属 Telegram 机器人（`@ONNXNORMAL_bot` 与 `@ONNX2FA_bot`）即时推送给租用该套件的犯罪客户。
  3. 犯罪团伙随即利用有效会话接管企业邮箱开展商业邮件欺诈（BEC），或将有效企业初始访问凭据在地下论坛转售给勒索软件团伙作为企业内网入侵的初始突破口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **JavaScript 加密加载与元数据采集**：
  * ONNX Store 钓鱼页面内嵌加密 JS 脚本并附带基础反调试检测，加载时按“Base64 解码 → 硬编码密钥循环逐字符异或（XOR） → 浏览器执行解密后代码”三步还原核心窃密脚本。
  * 解密脚本向 `httbin[.]org` 与 `ipapi[.]co`（Caffeine 阶段亦使用 `ip-api[.]io`）发送请求获取受害者 IP、地理归属与浏览器指纹，用于访问控制与行动追踪。
* **2FA 实时捕获与 WebSockets 中继**：
  * 前端脚本通过 `section_otp` 模块捕获用户输入的一次性验证码，在点击 `btn_verifyotp` 后调用 `sendAndReceive()` 经 WebSockets 协议实时与 AiTM 服务端双向交互校验并转交会话令牌。
* **Mandiant 披露的 Caffeine 核心 YARA 检测特征**：
  ```yara
  rule M_Hunting_JS_Caffeine_Redirect_1
  {
      meta:
          author = "adrian.mccabe"
          md5 = "60cae932b80378110d74fe447fa518d6"
          date_created = "2022-09-22"
          rev = "1"
          context = "Searches for string artifacts on Caffeine Javascript redirect pages. Intentionally wide."
      strings:
          $cf1 = "Don't Play Here Kid" ascii wide
          $cf2 = "mrxc0der" ascii wide
      condition:
          all of them
  }

  rule M_Hunting_PHP_Caffeine_Toolmarks_1
  {
      meta:
          author = "adrian.mccabe"
          md5 = "ce9a17f9aec9bd2d9eca70f82e5e048b"
          date_created = "2022-09-22"
          rev = "1"
          context = "Searches for generic Caffeine obfuscation toolmark strings. Intentionally wide."
      strings:
          $attacker_brand = " - WWW.CAFFEINES.STORE" ascii wide
          $obfuscation_tagline = "CODED By MRxC0DER" ascii wide
      condition:
          all of them
  }

  rule M_Hunting_PHP_Caffeine_Obfuscation_1
  {
      meta:
          author = "adrian.mccabe"
          md5 = "ce9a17f9aec9bd2d9eca70f82e5e048b"
          date_created = "2022-09-22"
          rev = "1"
          context = "Searches for obfuscated PHP scripts."
      strings:
          $f1 = {3C 3F 70 68 70 }
          $a1 = "__FILE__));" ascii wide
          $a2 = "=NULL;@eval" ascii wide
          $a3 = "))));unset" ascii wide
      condition:
          uint16(0) == 0x3F3C and
          all of them
  }

  rule M_Hunting_JSON_Caffeine_Config_1
  {
      meta:
          author = "adrian.mccabe"
          md5 = "684b524cef81a9ef802ed3422700ab69"
          date_created = "2022-09-22"
          rev = "1"
          context = "Searches for default Caffeine configuration syntax. Intentionally wide."
      strings:
          $cf1 = "token" ascii wide
          $cf2 = "ip-api.io" ascii wide
          $cf3 = "ff57341d-6fb8-4bdb-a6b9-a49f94cbf239" ascii wide
          $cf4 = "send_to_telegram" ascii wide
          $cf5 = "telegram_user_id" ascii wide
      condition:
          all of them
  }
  ```
* **EclecticIQ 披露的 ONNX Store 落地页与 `dompdf` 二维码 PDF YARA 特征**：
  ```yara
  rule HUNT_CRIME_ONNX_PHISHING_URL
  {
      meta:
          description = "Searches for default ONNX Store API error"
          author = "Arda Buyukkaya"
          date = "2024-05-23"
          hash = "77e03c77a2bdbc09d5279fa316a35db0"
      strings:
          $contact_link = "https://t.me/ONNXIT"
          $support_message = "Please contact <a href='https://t.me/ONNXIT'>ONNX             SUPPORT</a>"
          $expired_api = "Your API has been expired"
      condition:
          all of them
  }

  rule MAL_CRIME_ONNX_Store_Phishing_PDF_QR
  {
      meta:
          description = "Detects potentially malicious PDFs based on structural patterns"
          author = "Arda Buyukkaya"
          date = "2024-05-17"
          hash = "0250a5ba26791e7ffddb4b294d486479"
      strings:
          $pdf = "%PDF-"
          $magic_classic = "%!FontType1-1."
          $magic_font = /obj\s*<<[^>]*\/Type\s*\/Font[^>]*\/Subtype\s*\/Type1/
          $magic_font2 = /obj\s*<<[^>]*\/Subtype\s*\/Type1[^>]*\/Type\s*\/Font/
          $dompdf = { 64 00 6F 00 6D 00 70 00 64 00 66 00 20 00 2B 00 20 00 43 00 50 00 44 00 46 }
          $dompdf2 = { 64 00 6F 00 6D 00 70 00 64 00 66 00 20 00 32 00 2E 00 30 00 2E 00 30 00 20 00 2B 00 20 00 43 00 50 00 44 00 46 29 }
          $QR = { 2F 4D 65 64 69 61 42 6F 78 20 5B 30 2E 30 30 30 }
      condition:
          $magic_classic in (0..1024) or ($pdf in (0..1024) and any of ($magic_font*)) and 1 of ($dompdf*) and $QR
  }
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google Cloud Mandiant: Caffeine Phishing-as-a-Service Platform](https://cloud.google.com/blog/topics/threat-intelligence/caffeine-phishing-service-platform)
  * [EclecticIQ: ONNX Store PhaaS Targeting Financial Institutions](https://blog.eclecticiq.com/onnx-store-targeting-financial-institution)
