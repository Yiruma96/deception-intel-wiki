# [事件] CERT Polska揭秘波兰1235条Meta广告话费欺诈链（2026-09）：假PDF过期警告导流Play商店17款恶意App扣费

* **攻击类型**：跨平台信息流广告欺诈导流 + 官方商店大规模话费欺诈矩阵（Meta Ads Phishing Redirect -> Google Play Multi-Layer Toll Fraud） · 虚假 PDF 更新恐吓广告、正常短信/清理应用掩护、四层加密动态加载与增值短信/运营商直扣（DCB）自动化变现
* **活跃时间与地区**：关联父域名注册于 2026 年 7 月 10 日至 9 月 17 日，2026 年 9 月 14 日捕获广告并经 CERT Polska 于 2026 年 9 月 23 日披露 · 重点针对波兰（MCC `260`），代码 MCC 允许列表同时覆盖泰国（`520`）、印尼（`510`）、马来西亚（`502`）、土耳其（`286`）、沙特（`420`）、阿联酋（`424`）、奥地利（`232`）、希腊（`202`）、德国（`262`）、尼日利亚（`621`）、法国（`208`）、罗马尼亚（`226`）、瑞士（`228`）与中国（`460`）
  * **量化规模**：共固化留存 **1,235 条** Meta 广告（涉及 **74** 个广告主页名、**29** 个 Google Play 包，另有 90 条已下架无目标）；其中 **852 条** 广告（**60** 个主页名）经代码与基础设施确证关联 **17 款** Google Play 恶意应用（6 款已捕获完整话费欺诈载荷/直连，对应 532 条广告；11 款确认含同源恶意加载器，对应 320 条广告）；同步回收 898 个广告素材文件（45 个 SHA-256 聚类）。波兰增值短信短号单条扣费 **30.75 PLN**，Teleaudio 运营商直扣订阅 **17 PLN / 7天**。波兰副总理 Krzysztof Gawkowski 因 Meta 平台欺诈广告治理不足已于 2026 年 8 月正式提请欧盟委员会对其处以至少 2.5 亿欧元罚款。
* **涉事软件与样本**：
  * **核心基准应用**：
    * `Messenger Pro`（`com.messages.sms.messenger.textmessage.owyo`，v9.0，开发者 `Noah Isaiah Shortland`，Base APK SHA-256：`dfe8f46ab3cefa99382f9d2a4dab881cb9551497e9bc5d6a95fe4cf4b7c8df03`，ARM64 split：`ce6cd404fbf7f5ef42afebe04ecfb0d4349884cadfbe7e0ad92cf023f9df07ed`，策略端点 `api.tehsnb[.]link/sabd/mckd`，默认 C2 `47.84.77[.]127`，AqMu C2 `47.84.194[.]202/asnvoycs`）
    * `Phone Cleaner Master`（`com.ms.phonecleaner.clean.junk.pkoza`，Base APK SHA-256：`6dafefa5a88dea6021028b4b58c58e60422af96296318c84cf898bd3aecc4ee9`，策略端点 `api.hsbdbv[.]link/mkds/cneu`，AqMu C2 `47.84.193[.]174/j26j8vf7`）
  * **其余 15 款同源确认应用**：`Cool Wallpaper`（`com.supono.ihgsvco`）、`Text Chat`（`com.text.chat.messaging.sms.vccqaho`）、`Max Messenger`（`com.maxmessenger.sms.pkqlav`）、`PDF Scanner Art`（`com.pdfscanner.artyo`）、`Seed Text Messages`（`com.seeds.textsms.avon`）、`Instant Messages`（`com.instantmessages.textdatamessages`）、`Short Messages`（`com.shrtsms.xxmessages`）、`Text Messages`（`com.cuff.textsms.messages.patk`）、`Quick Chat Message`（`com.chatmessages.textsmsmessanger`）、`PDF Scanner Pro`（`com.pdf.quantum.scanner`）、`Text Magic Messages`（`com.efasms.magical.tmmssages`）、`Lite PDF Scanner`（`imagetopdf.pdfconverter.jpgtopdf.avabcl`）、`Text Message Pro`（`com.tipro.smstext.message`）、`Go Cleaner Pro`（`com.merclean.approximating`）、`Quick Message Pro`（`com.msg.quick.secure.chsrkm`）
  * **载荷存储与基础设施枢纽**：阿里云 OSS（`boitim.oss-eu-west-2.aliyuncs[.]com/taoxe`、`tuonew.oss-me-east-1.aliyuncs[.]com/aqmu2115..2155` 等）；共享上报接口 `api.appbhwljk[.]com/api/v3/wkev`；6 个独立端点复用过期 Let's Encrypt 证书 `ablefee.wiki`（SHA-256：`5848152508acc864869500c0dfff20723a087019eb717131dc6d7df51fbd75e6`）；波兰增值短信短号 `92505`、`92512`、`92513` 及 UK 配对接收号码 `+447752070662`
  * **高危权限（以默认短信外壳为例）**：`GRANTED_BY_ROLE` 授予 `READ_SMS`、`RECEIVE_SMS`、`RECEIVE_MMS`、`SEND_SMS`（另有手机状态、通话、通讯录、通知发送与悬浮窗权限）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：1,235 条 Meta“PDF 已过期”恐吓广告矩阵精准引流

* **行为序列与强迫交互**：
  1. 2026 年 9 月 14 日起，CERT Polska 在 Meta 广告库监测到以 `Britney Harris`（广告 ID `1101937705505412`）与 `Kenneth Williams`（广告 ID `4635863290017072`）等 60 余个伪造主页名投放的波兰语信息流广告。
  2. 广告统一采用虚假恐吓话术，声称用户的“PDF 应用已过期，若不立即更新将无法打开 PDF 文件”，利用日常社交信息流的可信度与断供焦虑诱导用户点击“更新”。
  3. 后续全网扩展溯源共留存 1,235 条广告（多使用完全相同的 SHA-256 广告图片素材，如 `90b87d8b...` 与 `7299f7de...`，部分亦延伸至 TikTok 投放 `Colorful Message`）。
* **真实诱骗原话 / 界面文案**：

> **【Facebook/Meta 信息流欺骗性广告原文（波兰语）】**
> * `"Aplikacja PDF straciła ważność. Jeśli nie zaktualizujesz teraz, nie będziesz mógł otworzyć plików PDF. Jesteś o krok od utraty dostępu. Nie ryzykuj. Zaktualizuj do najnowszej wersji już teraz."`（您的 PDF 应用已过期。如果您现在不更新，将无法再打开 PDF 文件。您距离失去访问权限仅一步之遥。不要冒险。立即更新到最新版本。）

#### 阶段 2：跨品类跳转 Google Play 商店并借“默认短信应用”角色合理化高危索权

* **行为序列与强迫交互**：
  1. 受害者点击“更新 PDF”广告后，并未进入任何 PDF 工具页面，而是直接跳转至 Google Play 官方商店中毫不相干的短信替代应用 `Messenger Pro`（`com.messages.sms.messenger.textmessage.owyo`）或同类清理/壁纸/短信马甲应用详情页。
  2. `Messenger Pro` 并非空壳，安装打开后具备完整的收件箱、消息分类、私密对话、垃圾拦截与归档功能；同时在权限引导屏打出“隐私优先、无多余权限”的安抚声明，以正常收发短信为理由诱导用户在系统界面中将其设为**默认短信处理程序（Default SMS Handler）**，从而合法绕过限制一举获得 `READ_SMS`、`RECEIVE_SMS`、`RECEIVE_MMS` 与 `SEND_SMS` 权限（`GRANTED_BY_ROLE`）。
  3. 即使对于不索要短信权限的工具马甲（如 `Phone Cleaner Master`），运营方亦可在后台动态切换仅依赖网络与 WebView 的运营商直扣分支。
* **真实诱骗原话 / 界面文案**：

> **【Messenger Pro 应用内权限安抚屏文案】**
> * `"Your privacy comes first. No unnecessary permissions."`（您的隐私至上。不索取多余权限。）

#### 阶段 3：蓝牙联系人 Provider 静默拉起进程与四层动态路由解密

* **行为序列与强迫交互**：
  1. 应用无需用户点击打开界面即可激活：安装后第 1 秒，Android 联系人进程同步请求其导出的 `BluetoothMapProvider` 内容提供者，触发 `ActivityManager` 自动拉起宿主进程并在 `MyApplication.onCreate()` 执行注入的加载器（仅占全部 DEX 字节数的 `0.552%`）。
  2. 加载器从 73 个生成方法中重组 80,433 字节校验容器，通过 SHA-256/HMAC 解密后经 `InMemoryDexClassLoader` 内存加载 Stage 1（`com.security.check.Gate.a()`），校验包名与 SIM 卡 MCC 白名单（含波兰 `260`）。
  3. 放行后向固定策略端点（如 `api.tehsnb[.]link/sabd/mckd`）请求激活标记（如 `cbhedbgegevddgwv_GUOJIA=460_FR208`），解密内置 Stage 2 路由 DEX（`paint.august.Osmanthus.flower()`）并从阿里云 OSS 下载 Base64+gzip 压缩的最终欺诈载荷（波兰设备在 `Messenger Pro` 中命中默认载荷 `taoxe` -> `com.jk.MainEntry.init`，在 `Phone Cleaner Master` 中则因策略含 `PL260` 命中 `AqMu` 分支）。
  4. 为在 Android 10 及以上系统后台隐蔽拉起透明窗体（标签 `6002` 的 `LpMsdqActivity`），Stage 2 将启动 Intent 包装进临时 `MediaSession` 的媒体按键接收器并派发按键事件绕过后台启动限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段端内话术（静默后台加载）。

#### 阶段 4：隐藏手机号采集、强制切蜂窝网与双路径话费扣费变现

* **行为序列与强迫交互**：
  1. 最终载荷根据 C2 心跳上报的设备能力标志（`eymbmw` 蜂窝数据、`rktfht` 接收短信、`segdip` 发送短信）动态分派两条变现链路：
  2. **路径 A（高价增值短信 Premium SMS）**：当具备 `SEND_SMS` 权限时，后台独立隐藏的 `WebView`（宿主的可见收件箱仍正常停留在屏幕前景）加载联盟推广链接（如 `All4You` 落地页），自动触发无用户手势的 `sms:92513?body=ALL%2064913` 或 `92505`（`LOOVAFIT NET`、`LOOVAPLAY F4J`）、`92512`（`GRAM 23844`）短号指令，经由随机命名的 JS 桥接 `moixxt('textTo', ...)` 调用 `SmsManager.sendTextMessage()` 静默发出，单条扣费 `30.75 PLN`；同步向 `+447752070662` 发送 `rch` 配对短信关联设备号码。
  3. **路径 B（运营商直扣 Carrier Billing / DCB）**：通过 `ConnectivityManager.requestNetwork()` 显式绑定 `TRANSPORT_CELLULAR` 绕过 Wi-Fi；若未自动识别本机号码，则在 `LpMsdqActivity` 弹出不可取消的原生 `+48` 手机号采集弹窗诱导用户输入（未校验号段有效性）；随后隐藏 `WebView` 访问 `consulate.teleaudio.pl` / `epayment.teleaudio.pl` 提交号段并自动截取到来的短信验证码（正则 `2::(kod|PIN|code).*?(\d{3,6})`），自动提交 `/direct/confirm` 完成每周 `17.00 PLN` 的订阅扣费并在后台完成确认状态核验。
* **真实诱骗原话 / 界面文案**：

> **【后台隐藏加载的 Teleaudio 运营商直扣订阅页面原文（波兰语，受害者端内不可见）】**
> * `"Opłata 17,00 zł naliczana co 7 dni / Wprowadź swój numer telefonu / Za chwilę otrzymasz wiadomość z kodem PIN, którym zatwierdzisz zamówienie."`（每 7 天收取 17.00 波兰兹罗提费用 / 请输入您的手机号码 / 您很快将收到包含 PIN 码的消息，用于确认订单。）

![阶段 4 实景（报告原图）：CERT Polska 绘制的话费欺诈双路径全链路机制图——读取 MCC/MNC 后分流至增值短信短号（Premium SMS）与强制切蜂窝网隐藏 WebView 运营商直扣（Carrier Billing）](../../../../assets/report_screenshots/p1_perm/cert-pl-31e25e46e0_fe0d6319.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽唤醒与多层内存加载**：利用导出的可同步组件 `BluetoothMapProvider` 在安装后即刻启动进程，在 `MyApplication.onCreate()` 注入 `OePZg.zbM9Zl8(this)` 异步加载经过自定义 SHA-256 流加密与 HMAC-SHA256 校验的 DEX 容器，全程通过 `InMemoryDexClassLoader` 内存运行，不留落地明文载荷；Android 10+ 借助 `MediaSession` 媒体按键广播间接启动透明 Activity。
* **动态随机 JS 桥与远程规则引擎**：Task WebView 为每个实例生成随机 4 位字母数字加下划线的桥接对象名替换 `window.JBridge.call`，调度 `textTo`、`popMsg`、`probe`、`touch`、`dump` 等原生指令；C2 可按页面 URL 正则（如 `gkreil` 规则数组）下发任意自适应 JS 脚本，同时在 Targeted `AqMu` 分支中内置 `HiddenApiBypass` 替换通知监听处理器及 `TelephonyNetworkSpecifier` 多 SIM 卡指定路由与网络中继能力（`47.84.188[.]213/abxy/relay`）。
* **伪装通信密钥与多国计费适配**：接口路径按 `n = r - (r mod 31) + i` 嵌入随机字母编码操作号（1–6），请求/响应体以请求完整 URL 的 MD5 前 16 位 ASCII 十六进制字符作为 `AES/CBC/PKCS5Padding` 密钥与 IV；除波兰 Teleaudio 外，代码及模板还集成了泰国、印尼、肯尼亚与南非运营商计费流以及 `2Captcha`/`Anti-Captcha` 验证码识别对接。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inside a multi stage toll fraud operation targeting Poland - CERT Polska](https://cert.pl/en/posts/2026/09/tollfraud-analysis)
