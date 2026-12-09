# [sample] FluHorse 东亚应用克隆木马（`夜の恋` / `com.dsfdgfd.sdfsdf`）利用 Flutter AOT 自绘引擎窃取账密与 2FA 短信样本剖析

* **攻击类型**：密码框诱导 · 基于 Flutter AOT 自绘界面与内嵌 WebView 钓鱼表单的移动网银/约会/缴费凭据及 2FA 短信窃取
* **活跃时间与地区**：2023-02-01（签名证书签发日）至 2023-05-14（MalwareBazaar 首次捕获） · 东亚地区（台湾 ETC 远通电收及日语/东亚约会应用 `夜の恋` 等高转化诱饵场景） · Check Point Research 披露同源样本在 VirusTotal 上传 3 个月检出率曾为 `0`，内置 `libapp.so` 体积 `3,523,480` 字节
* **涉事软件与样本**：
  * **恶意家族**：`FluHorse`
  * **本实测样本**：应用名 `夜の恋`，包名 `com.dsfdgfd.sdfsdf`，SHA-256 `0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388`（1 个未加壳 DEX 共 `757,020` 字节；含 `lib/arm64-v8a/libapp.so` `3,523,480` 字节及 `libflutter.so`）
  * **签名证书**：`CN=1, OU=2, O=3, L=4, ST=5, C=6`（签发时间 `2023-02-01`）
  * **同源变体伪装**：台湾远通 `ETC`（`Yuantong Electric Collection App`）及当地银行客户端
  * **钓鱼域名与发件/C2 端点**：发件邮箱 `fetc.net.tw-notice@twfetc.com`；钓鱼落地页 `https://www.fetc-net[.]com`；C2 / 内嵌钓鱼页 `https://info1.yelove.xyz/`、`https://jp.yelove.xyz/home/online`、`https://www.fetc-net[`（原链接保留）、API 接口 `/api/login`
  * **权限与组件**：Manifest 声明 `35` 项权限，关键敏感权限/组件含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`READ_CONTACTS`、`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`、`WAKE_LOCK`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`AccessibilityNodeInfo`、`createVirtualDisplay`；Java 接收器 `com.shounakmulay.telephony.sms.IncomingSmsReceiver`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/FluHorse_0a577ee60ca6_0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/FluHorse_0a577ee60ca676e4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高针对性钓鱼邮件与 UA 斗篷精准投递

* **行为序列与强迫交互**：
  1. 攻击者面向东亚地区用户发送高针对性钓鱼邮件或投放诱导链接，例如在台湾 ETC 变体中伪造 `fetc.net.tw-notice@twfetc.com` 发信，以小额欠费逾期和高额罚款制造紧迫感。
  2. 受害者点击钓鱼链接进入落地页（如 `https://www.fetc-net[.]com`）后，页面 JavaScript 检测 `navigator.userAgent`：仅对 Android 设备自动下发恶意 `.apk` 安装包，对 iPhone 与 PC 访问则静默跳过，以规避安全分析环境抓取。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件正文（台湾 ETC 变体）】**
> * `"Dear eTag user: Your one-time toll of 128 yuan expires on January 10, 2023. To avoid a fine of 300 yuan per transaction, please use your mobile phone to click and download the Yuantong Electric Collection App as soon as possible. Pay online. https://www.fetc-net[.]com"`（亲爱的 eTag 用户：您有一笔 128 元的一次性通行费将于 2023 年 1 月 10 日到期。为避免每笔 300 元的罚款，请尽快使用手机点击并下载远通电收 App 在线缴纳。`https://www.fetc-net[.]com`）

#### 阶段 2：安装启动与低摩擦单权限铺垫

* **行为序列与强迫交互**：
  1. 受害者侧载并启动伪装应用（本实测样本伪装为东亚约会应用 `夜の恋`，包名 `com.dsfdgfd.sdfsdf`）。
  2. 应用通过 `package:sms_flutter/main.dart` 联动 `package:permission_handler` 主动弹窗索取短信读取与接收权限（`READ_SMS` / `RECEIVE_SMS`，实机运行截图显示系统权限框提示 `Allow 夜の恋 to send and view SMS messages?`），在不触发无障碍服务授权警告的情况下铺垫短信截获能力；同时背景 WebView 尝试加载 `https://jp.yelove.xyz/home/online`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外诱导文字。

![阶段 2 实景（本机实拍）：SHA-256 0a577ee60ca6 实测运行画面，背景 WebView 尝试加载 https://jp.yelove.xyz/home/online（离线环境显示 Webpage not available 与 net::ERR_INTERNET_DISCONNECTED），前景弹出短信权限授权框「Allow 夜の恋 to send and view SMS messages?」](../../assets/samples/android/0a577ee60ca6_emu_step1.png)

#### 阶段 3：Flutter 自绘 / 内嵌 WebView 高仿登录与银行卡凭据采集

* **行为序列与强迫交互**：
  1. **约会诱饵变体（本实测样本 `夜の恋`）**：通过 Flutter 模块 `package:sms_flutter/views/webifrview.dart` 作为浏览器外壳，直接加载 `https://jp.yelove.xyz/home/online`（或 `https://info1.yelove.xyz/`），在应用内呈现高仿支付/信用卡信息填写页面，诱导受害者输入账号及银行卡信息。
  2. **ETC / 银行变体**：基于 Flutter 自绘引擎（`libapp.so`）渲染极简三屏界面：第 1 屏高仿官方界面直接放置账号与密码输入框（正版应用首页并无此类直接登录框）；第 2 屏诱导填写信用卡卡号、有效期与 CVV 安全码；第 3 屏则切换至拖延等待界面。
* **真实诱骗原话 / 界面文案**：

> **【拖延等待界面提示文案（第 3 屏）】**
> * 「系统繁忙，正在处理，请等待 10 分钟」 / `"System is busy"`（系统繁忙）

![阶段 3 实景（同序列机制参照）：移动支付/钓鱼覆盖层切入信用卡采集环节时渲染的通用银行卡详情表单界面，页面显示「Enter card details」、卡组织标识、「Card number」输入框及蓝色「Continue」按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：拖延窗口期静默截获 2FA 短信与盗刷收割

* **行为序列与强迫交互**：
  1. 受害者在“系统繁忙、请等待 10 分钟”的界面等待期间，样本通过 `package:sms_flutter/api/login.dart` 将第 1、2 屏或 WebView 中采集的账号密码与银行卡凭据回传至 C2 接口 `/api/login`。
  2. 攻击者随即利用窃取的凭据发起真实银行或支付交易触发短信验证码；样本内置的 `com.shounakmulay.telephony.sms.IncomingSmsReceiver` 静默监听系统短信广播，将收到的 2FA 验证码经 `/api/login` 同源通道外传，完成资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与自绘框架结构**：样本为未加壳标准 APK，DEX 部分仅 1 个文件（`757,020` 字节），Java 入口层极为精简，仅包含 `MainActivity` 与短信广播接收器 `com.shounakmulay.telephony.sms.IncomingSmsReceiver`。
* **Dart AOT 原生快照逻辑（`lib/arm64-v8a/libapp.so`，`3,523,480` 字节 + `libflutter.so`）**：全部 UI 登录表单、网页视图外壳及 C2 通信逻辑均编译为 Dart AOT 原生机器码，对抗传统 DEX 反编译与基于原生 Android View 控件树的文本解析。符号与字符串提取命中以下自定义模块：
  * `package:sms_flutter/main.dart`（主入口与权限申请调度，联动 `package:permission_handler`）
  * `package:sms_flutter/api/login.dart`（对应 `/api/login` 接口，回传账号密码、银行卡信息及截获的短信）
  * `package:sms_flutter/views/webifrview.dart`（内嵌 WebView 钓鱼页面加载载体）
* **权限声明与资产特征**：`AndroidManifest.xml` 共声明 `35` 项权限，高敏权限与组件命中 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`AccessibilityNodeInfo`、`createVirtualDisplay`，并内嵌 `2` 份 HTML/JS 资产。签名证书使用明显占位字段（`CN=1, OU=2, O=3, L=4, ST=5, C=6`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档（0a577ee6）](https://bazaar.abuse.ch/sample/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388)
  * [涉案 C2 / 钓鱼域参考 1（info1.yelove.xyz）](https://info1.yelove.xyz)
  * [涉案 C2 / 钓鱼域参考 2（jp.yelove.xyz）](https://jp.yelove.xyz/home/online)
  * [涉案台湾 ETC 钓鱼域记录（fetc-net）](https://www.fetc-net[)
* **真实下载样本**：
  * **MalwareBazaar**：[https://bazaar.abuse.ch/sample/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388/](https://bazaar.abuse.ch/sample/0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388/)
  * **SHA-256**：`0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/FluHorse_0a577ee60ca6_0a577ee60ca676e49add6f266a1ee8ba5434290fa8954cc35f87546046008388.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/FluHorse_0a577ee60ca676e4.apk`
