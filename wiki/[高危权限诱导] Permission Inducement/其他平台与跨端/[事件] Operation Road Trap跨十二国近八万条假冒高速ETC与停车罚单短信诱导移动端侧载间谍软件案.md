# [事件] Operation Road Trap跨十二国近八万条假冒高速ETC与停车罚单短信诱导移动端侧载间谍软件案

* **攻击类型**：跨国短信钓鱼（Smishing）与移动应用侧载诱导（伪造车管所 DMV、高速 ETC 收费运营商及交通执法通知，利用短命轮换域名与移动操作系统规避过滤桌面检测，在移动端套取银行卡/网银凭据或直接诱导侧载混合型 Android 间谍木马）
* **活跃时间与地区**：2025 年 12 月至 2026 年 4 月（截至 2026 年 4 月 29 日披露时仍持续活跃） · 跨 **12 个国家**（美国、加拿大、澳大利亚、新西兰、法国、西班牙、哥伦比亚、巴西、印度、英国、爱尔兰、卢森堡），涵盖英语、西班牙语、葡萄牙语、法语与印地语 · 累计检出 **40 个**独立短信诈骗战役、**79,000+ 条**诈骗短信（包含 **29,200+ 种**话术变体）以及 **31,900+ 个**不重复钓鱼 URL（其中美国 **17 个**子战役、**25,000+** URL，哥伦比亚 **11,000+** 条短信，澳大利亚 **2,200+** 短链，印度 **828 个**恶意软件分发 URL，法国 **400+** 标记 URL）。（报道另援引美国监管统计背景：FBI 2024 年录得 59,271 起高速收费诈骗投诉，FTC 2024 年报告美国消费者因短信诈骗累计损失 4.7 亿美元。）
* **涉事软件与样本**：
  * **仿冒官方与公共服务实体**：美国各州 DMV（加利福尼亚、佛罗里达、北卡罗来纳、华盛顿特区等）及收费系统 E-ZPass、SunPass、FastTrak；加拿大城市停车与收费机构及 `Interac e-Transfer` 网银；英国 `Air-Pay`；爱尔兰 M50 高速 `eFlow`；澳大利亚 `Linkt`；新西兰警方及司法部（NZ Police / Ministry of Justice）；法国 `ULYS`；卢森堡政府门户 `Guichet.lu`；哥伦比亚交通与高速收费机构；西班牙交通总局 `DGT` 及 `miMultas`；巴西税务 `CPF` 业务；印度道路运输与公路部 `MoRTH`、区域交通局 `RTO` 及运营商 `Airtel`。
  * **短号、伪造发件人及典型恶意域名/短链**：短号 `7726`（美国/爱尔兰）、`893181–893183` 与 `893175`（哥伦比亚）、`70101`（巴西）；伪造发件人 `Linkt`、`DGT`、`miMultas`；恶意域与短链平台 `ca[.]gov-okqs.bond/portal`、`myparking-help[.]com`、`im.air-pay.uk`、`eflow[.]ie-paytoll.info`、`cutt.ly`、`paylinkt[.]vip/au`、`polices-govt[.]link/nz`、`lu-retrofacturation[.]com`、`b2026.biltly[.]cc`、`bibtly.cc`、`bitcutt.cc`、`seguridad-ahora[.]im/dgt.php`、`mimultas-es[.]wasmer`、`mcsms[.]io/aua1bG`、`confira[.]online/app3`。
  * **Android 恶意软件与双通道 C2（印度等混合型战役）**：
    * 分发文件名与伪装包名：托管于 GitHub 等平台的 `Rtochallan.apk`；释放包伪装包名 `com.uptodown`、`com.baidu.searchbox.lite`；持久化前台服务 `MyService`；硬编码资源配置路径 `res/raw/Loda`、`assets/index.html`。
    * 外传与控制通道：Telegram Bot API（实时窃密回传）与 Firebase Realtime Database（实时远控面板）。
    * **5 组释放器（Dropper）与释放载荷（Dropped APK）MD5 哈希**：
      1. Dropper `014cda697a053d39f0504f626cb4aa4b` → Dropped APK `bcc411c84a3ba169e1f989929115834f`
      2. Dropper `a2b03b138ec0a6263b73e17372063345` → Dropped APK `71bd06e73ad26ccf19cbc59c02630f14`
      3. Dropper `25604ed81bc7b603897e390c3c7920e0` → Dropped APK `116b2280004a9d313a30acb767b1a85e`
      4. Dropper `3711004997a5efc09e3eefab8b2fa91f` → Dropped APK `fdd449fc92ea92b8a5b5478b56c56ecd`
      5. Dropper `3c45b541cb7f29bb60a83564850e775a` → Dropped APK `ce83808d52dcfff0c6f96ee5874fd841`

---

### 攻击链路完整还原

#### 阶段 1：伪造发件人、形近字混淆与多语种限期催缴短信触达

* **行为序列与强迫交互**：
  1. 攻击者使用本地化语种向 12 国车主批量群发 79,000 余条伪装交通罚单、高速欠费或停车违章短信：典型话术设定 **24–72 小时**极短截止期，附加约 **35% 滞纳金**，威胁将面临额外罚款、吊销驾照、注册受限、移交法院乃至发出逮捕令（仅英国 `Air-Pay` 战役采用无威慑、低摩擦的简短“行程付款”提示）。
  2. 为规避短信过滤并强化真实性，攻击者采用多项对抗技巧：使用短号（如 `7726`）或伪造发件人名称（如澳大利亚 `Linkt`、西班牙 `DGT`/`miMultas`），使诈骗短信在受害者手机上直接混入原有合法品牌官方短信线程中；同时在文本内以西里尔形近字母（`е`、`ѕ`、`м`、`і`、`т`）替换拉丁字母，绕过基于关键词的短信拦截规则。
* **真实诱骗原话 / 界面文案**：

> **【12 国真实涉诈短信原文与中文直译】**
> * **美国（DMV / 加州行政处罚通知）**：`"California Administrative Penalty Notice: You have an unpaid traffic ticket… An arrest warrant will be issued… Your vehicle registration will be suspended starting March 18… Pay: https://ca[.]gov-okqs.bond/portal — (Reply ‘Y’ and reopen to click the link)"`（加州行政处罚通知：您有一张未缴交通罚单……将签发逮捕令……您的车辆注册将自 3 月 18 日起暂停……付款：……——（回复“Y”并重新打开消息以点击链接））
> * **加拿大（BC / 阿省 / 安省停车违章）**：`"Parking Notice: Past due violation on file. Handle the matter before we initiate collection proceedings, please visit the link below. https://myparking-help[.]com"`（停车通知：档案中有逾期违章记录。请在我们启动催收程序前处理该事项，访问下方链接……）
> * **英国（Air-Pay 低摩擦行程付费）**：`"Pay for your journey by card, click https://im.air-pay.uk/…"`（使用银行卡支付您的行程费用，点击……）
> * **爱尔兰（M50 高速 eFlow）**：`"eflow: You have an unpaid toll on the motorway. Please pay to avoid penalties at: eflow[.]ie-paytoll.info"`（eflow：您在高速公路有一笔未缴通行费。请前往以下地址支付以避免罚款……）
> * **澳大利亚（Linkt 催缴，混入官方对话线程）**：`"Linkt: Your toll remains unpaid. Last reminder — outstanding toll fees may escalate to recovery action and result in rego restrictions. Pay now: https://cutt.ly/…"` / `"Last reminder - outstanding toll fees could escalate to recovery action and result in rego restrictions. Pay now to avoid impact. https://paylinkt[.]vip/au"`（Linkt：您的通行费仍未缴清。最后提醒——未结清费用可能升级为追讨程序并导致车辆注册受限。立即支付……）
> * **新西兰（警方与司法部交通罚单）**：`"NZ Police: Your traffic fine is overdue over 10 days. Avoid late fees or court referral. Settle the payment now: https://polices-govt[.]link/nz (Please reply ‘Y’ then reopen the message to access the link)"`（新西兰警方：您的交通罚款已逾期超过 10 天。避免滞纳金或移交法院。立即结清款项：……（请回复“Y”后重新打开短信以访问链接））
> * **法国（ULYS 高速欠费）**：`"ULYS PEAGE : Bonjour <User> Un solde de 6,80 EUR reste impayé suite à un passage au péage avec votre véhicule [redacted]. Merci de régulariser la situation…"`（ULYS 收费站：您好……您驾驶车辆通过收费站后仍有 6.80 欧元余额未支付。请尽快结清该款项……）
> * **卢森堡（政府门户 Guichet.lu 附文号通知）**：`"Guichet – Grand-Duché de Luxembourg. Référence dossier : 2026-458721. Motif : Infraction de stationnement relevée le 21/03/2026. Régularisez via https://lu-retrofacturation[.]com afin d’éviter une majoration."`（卢森堡大公国 Guichet：案件编号 2026-458721。事由：2026 年 3 月 21 日记录的违章停车。请通过……结清以避免加收滞纳金。）
> * **哥伦比亚（交通罚款五折催缴）**：`"Sr(a) INFRACTOR! Iniciamos proceso juridico por sanciones viales. Salda HOY con DCTO del 50% en nuestro portal. Consulta: .b2026.biltly[.]cc/ Aplican TyC"`（违章当事人：我们已就道路交通处罚启动法律程序。今日通过我方门户结清可享 50% 折扣。查询：……适用条款与条件）
> * **西班牙（DGT / miMultas）**：`"[DGT]: Último recordatorio antes del aumento de su multa pendiente de pago. Consulte su expediente en el siguiente enlace: https://seguridad-ahora[.]im/dgt.php"` / `"Ultimo recordatorio antes del aumento de su multa pendiente de pago. Consulta tú expediente: https://mimultas-es[.]wasmer STOP/INFO: https://mcsms[.]io/aua1bG"`（[DGT]：待缴罚款金额上调前的最后提醒。请通过以下链接查阅您的案卷……）
> * **巴西（税务 CPF 限制威慑）**：`"🚨Comunicado importante: Obrigação tributária em aberto. Tome as devidas providências, evitando restrições em seu CPF. Confira: https://confira[.]online/app3"`（重要通知：存在未结清税务义务。请采取必要措施，避免您的 CPF 税号受到限制。查看：……）
> * **印度（MoRTH / RTO 超速罚单直推下载）**：`"RTO Notice: Your vehicle has an Over Speeding challan [redacted] issued on 22-03-2026. Check & Download now: [malicious link]"`（RTO 通知：您的车辆存在一张于 2026-03-22 签发的超速罚单……立即核查并下载：……）

#### 阶段 2：iOS 链接激活诱导、短链跳转与移动 OS 指纹过滤

* **行为序列与强迫交互**：
  1. 在美国与新西兰等针对 iOS 用户的短信中，攻击者明确要求受害者先回复 `"Y"` 再重新打开短信，以此绕过 iOS 默认对陌生发件人短信内超链接的禁用限制，使其变为可点击链接。
  2. 点击短链（`cutt.ly`、`bibtly.cc`、`bitcutt.cc` 等）或含 `"gov"`/`"official"` 字样的仿冒域名后，攻击基础设施采用快速轮换域名与针对移动操作系统的多重规避技术过滤流量，确保落地页仅在真实智能手机环境中展示，规避安全网关与桌面端排查。
* **真实诱骗原话 / 界面文案**：见阶段 1 短信内含指令 `"(Reply ‘Y’ and reopen to click the link)"`（回复“Y”并重新打开以点击链接）与 `"(Please reply ‘Y’ then reopen the message to access the link)"`（请回复“Y”后重新打开消息以访问链接）。

#### 阶段 3：高仿交管/银行凭据收割与印度等地诱导侧载恶意 APK

* **行为序列与强迫交互**：
  1. **常规钓鱼地区（欧美/拉美等）**：落地页高度仿冒官方政务或高速缴费门户，诱导用户提交银行卡信息与个人身份资料；在加拿大（尤以不列颠哥伦比亚省为主）等升级战役中，受害者在尝试支付停车费后被进一步引导进入二阶段钓鱼页面，套取 `Interac e-Transfer` 在线银行登录凭据。
  2. **混合型恶意软件地区（以印度为主）**：短信以核查交通罚单为由给出直接的 `"Check & Download now"` 号召，诱导受害者从 GitHub 等托管渠道下载 `Rtochallan.apk` 等 Android 安装器（Dropper）并在手机上侧载安装，释放伪装为 `com.uptodown`、`com.baidu.searchbox.lite` 等正常名称的恶意负载 APK。
* **真实诱骗原话 / 界面文案**：印度战役直接通过 `"Check & Download now"`（立即核查并下载）按钮/文案驱动安装；高仿政务及 `Interac e-Transfer` 网页表单具体字段截图原文未单列文字转录。

#### 阶段 4：间谍软件双通道驻留、WebView 钓鱼与短信/通话全权劫持

* **行为序列与强迫交互**：
  1. **前台钓鱼与独立后台驻留**：恶意 APK 启动后一方面在内置 `WebView` 中加载高仿政府缴费页面继续诱骗提交个人信息，另一方面无论受害者是否填写表单，均立即启动通用名如 `MyService` 的前台服务确保应用关闭或设备重启后持续存活。
  2. **静默设备画像与银行短信过滤**：后台自动采集设备 ID、Android 版本、IP、运营商、电量、手机号与 SIM 卡信息，并读取过滤包含银行、支付、交易关键词的短信以拦截银行警报与一次性验证码（OTP）。
  3. **Telegram 外传与 Firebase 远控接管**：木马从内部资源（`res/raw/Loda` 或 `assets/index.html`）加载 Bot Token 与 Chat ID，经 Telegram Bot API 实时向攻击者频道推送受害者设备画像及截获短信；同时连接 Firebase Realtime Database 充当实时远控面板，远程向设备下发指令将收到的短信转发至指定号码、操控受害者手机对外发短信以及动态启停呼叫转移，实现资金盗刷与通信劫持双重收割。
* **真实诱骗原话 / 界面文案**：本阶段后渗透通信与远控均在后台静默运行，前台仅维持高仿政府缴费 WebView 界面（具体网页内文原文未展开逐字引用）。

---

### 真实样本静态逆向与代码对抗特征

* **关键模块与对抗机制摘要（依据 Bitdefender Labs 样本分析）**：
  * **双段释放与包名混淆**：采用 Dropper → Dropped APK 二阶段释放结构，载荷包名伪装为 `com.uptodown`、`com.baidu.searchbox.lite` 等常见应用标识，并依赖前台服务 `MyService` 维持进程不退出。
  * **静态嵌入双通道凭据与云端 C2**：将 Telegram Bot Token 与 Chat ID 硬编码/埋藏于应用资源 `res/raw/Loda` 或 `assets/index.html` 中，直接调用 Telegram Bot API 完成高实时性数据回传；同时接入 Firebase Realtime Database 监听控制节点，支持动态更新行为与下发短信转发、短信群发、呼叫转移等实时控制指令。
  * **SMS 过滤器与高危拦截链路**：针对本地短信库按金融关键词（银行、支付、交易）实时筛选，配合前段高仿 `WebView` 形成“网页端采集身份与卡密 + 端侧静默拦截银行 OTP 与控制通话”的混合威胁闭环。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Operation Road Trap: 79,000+ Fake Toll & DMV Smishing Messages Across 12 Countries Pushing Phishing & Spyware - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/operation-road-trap)
