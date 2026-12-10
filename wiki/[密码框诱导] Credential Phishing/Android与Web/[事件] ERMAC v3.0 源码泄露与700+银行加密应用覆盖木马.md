# [事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马

* **攻击类型**：Android 银行木马即服务（Malware-as-a-Service, MaaS） · 源码泄露全栈基础设施 × 反沙箱与地域地理围栏检测 × 无障碍禁用 Play Protect 与 WebView 表单注入 × 独立 Go 窃密通道回传
* **活跃时间与地区**：早期版本基于泄露的 `Cerberus` 源码构建；2023 年底 `v2.0` 整合大量 `Hook` 僵尸网络代码；2024 年 3 月 6 日 Hunt.io 发现 `ERMAC v3.0` 完整源码泄露（2025 年 8 月 14 日公开分析），实测活跃面板、C2 与窃密服务器截至 2025 年 7–8 月仍在线运行。面向全球多国投放（支持 `71` 种语言，地理围栏主动排除独联体国家），覆盖超过 `700` 款全球银行、购物与加密货币应用。
* **涉事软件与样本**：
  * **恶意家族与平台**：`ERMAC v3.0`（含 PHP/Laravel 后端、React 前端面板、Golang 数据回传服务器、`obfuscapk` Android 构建器）
  * **报告披露核心文件与包名**：
    * 完整源码归档 `Ermac 3.0.zip`（SHA-256：`175d4adc5fc0b0d8eb4b7d93b6f9694e4a3089e4ed4c59a2828d0667a9992aaa`）
    * 编译后 Go 窃密回传二进制 `server_go`（SHA-256：`8c81cebbaff9c9cdad69257f50af0f5208a0d5923659b4e0c3319333f9e8d545`）
    * 构建器默认典型包名：`com.amazon.zzz`（同时通过 `obfuscapk` 对每个构建进行类名、字符串与 Manifest 混淆）
  * **活跃 C2 / 面板 / 回传服务器（Hunt.io 追踪）**：
    * 开放目录源码泄露点：`141[.]164[.]62[.]236:443` / `:80`（AS20473）
    * `ERMAC 3.0 Panel`：`43[.]160[.]253[.]145:80`、`91[.]92[.]46[.]12:80`（旧版 `v1.0–2.0`：`206[.]123[.]128[.]81:80`）
    * `ERMAC Exfiltration Server`：`43[.]160[.]253[.]145:8080`、`121[.]127[.]231[.]163:8082`、`121[.]127[.]231[.]198:8082`、`121[.]127[.]231[.]161:8082`
    * `ERMAC C2 Server`：`43[.]160[.]253[.]145:8089`、`172[.]191[.]69[.]182:8089`、`98[.]71[.]173[.]119:8089`、`20[.]162[.]226[.]228:8089`（源码提及旧址 `5[.]188[.]33[.]192:443`）
  * **关联本地实测 ERMAC 在野样本**：
    * `Ermac` 仿 `Google Chrome`（包名 `com.lojibiwawajinu.guna`，大小 `3,448,133` 字节，SHA-256：`c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`）
      * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_c5996e7a701f_c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_c5996e7a701f1154.apk`
    * `Ermac` 仿 `QR CreatorScanner`（包名 `com.tag.right`，大小 `8,252,146` 字节，SHA-256：`fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02`）
      * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_fd7e7e23db5f645d.apk`
  * **同赛道本地对照银行覆盖样本（各自独立家族）**：
    * `Escobar`（Aberebot 演进家族，仿 `McAfee`，包名 `com.escobar.pablo`，SHA-256：`a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`，路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Escobar_a9d1561ed0d23a54.apk`）
    * `EventBot`（独立家族，仿 `Flash Update`，包名 `com.example.eventbot`，SHA-256：`07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f`，路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_07897d02689c2b0a.apk`）
  * **高危权限与系统组件**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web 构建器定制混淆与仿冒应用侧载投放

* **行为序列与强迫交互**：
  1. 运营者登录 `"ERMAC 3.0 BUILDER"` Web 面板，配置伪装应用名称、AES 加密密钥与 C2 服务器地址，后台自动调用 `obfuscapk` 对 Kotlin 编写的 Android 后门执行类名、字符串与 Manifest 属性混淆，并默认采用如 `com.amazon.zzz` 等仿冒知名应用的包名生成独立哈希的 APK 载荷。
  2. 在野分发时，木马常伪装为 `Google Chrome`、`QR CreatorScanner` 等常见工具或购物客户端诱导用户侧载安装。
  3. 样本启动初始化阶段会先检查设备运营商国家/地区（地理围栏主动屏蔽 `[ua][ru][by][tj][uz][tm][az][am][kz][kg][md]` 等独联体国家）以及是否运行于模拟器环境中；一旦命中任一规避条件，立即自动卸载自身并退出；若环境安全，则删除或隐藏桌面启动图标（如本地实样 `c5996e7a701f` 注册了 11 个 `CATEGORY_LAUNCHER` 活动别名以动态切换伪装身份）。

![阶段 1 实景（报告原图）：Hunt.io 在开放目录 141.164.62.236:443 捕获的 ERMAC v3.0 完整源码泄露文件清单（含 236 MB 的 Ermac 3.0.zip 与 79 MB 的 src.rar）](../../assets/report_screenshots/p2_cred/hunt-io-e97b544c8e_bbc2f817.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：诱导开启无障碍与系统权限，禁用 Google Play Protect

* **行为序列与强迫交互**：
  1. 通过初始化检测后，ERMAC 弹出高仿系统权限或无障碍引导页诱导用户开启高危权限（包括无障碍服务、设备管理器 `startadmin`、短信读取与后台保活）。
  2. 在本地实测的 `ERMAC` 仿 `Google Chrome` 实样（`c5996e7a701f`）中，应用呈现高仿系统 `Accessibility Service` 设置页：顶部提示启用 `Google Chrome`，下方列表伪造出 `Switch Access`、`TalkBack`、`Google Chrome` 均为 `OFF` 状态，并配有指向 `Google Chrome` 的手形点击光标和底部蓝色 `"Open Settings"` 按钮。
  3. 同赛道本地对照样本亦采用类似权限铺垫策略：例如 `Escobar`（`a9d1561ed0d2`）仿冒 `McAfee` 展示高仿无障碍列表，诱导用户点击后借空页面跳转真实系统设置；`EventBot`（`07897d02689c`）则仿冒 `Flash Update` 弹窗申请文件媒体与短信访问权（`"Choose what to allow Flash Update to access"`），并在获权后自动点击授予电池优化豁免。
  4. ERMAC 一旦获得无障碍服务权限，立即利用无障碍自动操作禁用 `Google Play Protect`，以降低后续被系统安全扫描清除的概率，并通过 `StartReceiver` 与 `ActivityManager` 维持后台常驻。
* **真实诱骗原话 / 界面文案**：

> **【本地实测 ERMAC 实样 `c5996e7a701f` 假无障碍引导页原文】**
> * `"Google Chrome"` / `"Enable Google Chrome"`（Google Chrome / 启用 Google Chrome）
> * `"Accessibility Service"` / `"DOWNLOADED SERVICES"` / `"Switch Access OFF"` / `"TalkBack OFF"` / `"Google Chrome OFF"`（无障碍服务 / 已下载的服务 / 开关控制关闭 / TalkBack 关闭 / Google Chrome 关闭）
> * `"Open Settings"`（打开设置 [蓝色按钮]）
>
> **【同赛道对照实样 `Escobar a9d1561e` / `EventBot 07897d02` 权限页原文】**
> * `Escobar`（`a9d1561e`）：`"Please enable Accessibility for McAfee"` / `"McAfee needs to be enabled to work correctly."`（请为 McAfee 启用无障碍 / McAfee 需要启用才能正常运行。）
> * `EventBot`（`07897d02`）：`"Choose what to allow Flash Update to access"`（选择允许 Flash Update 访问的内容 — `Files and media`、`SMS`）

![阶段 2 实景（本机实拍）：ERMAC 实样 c5996e7a701f 运行截图，伪造 Accessibility Service 界面列出 Switch Access、TalkBack 与 Google Chrome，并用指向手势光标与 "Open Settings" 按钮诱导授权](../../assets/samples/android/c5996e7a701f_emu_step1.png)

![阶段 2 实景（本机实拍）：同赛道对照样本 EventBot 07897d02689c 运行截图，以 "Choose what to allow Flash Update to access" 诱导同时开放文件媒体与短信权限](../../assets/samples/android/07897d02689c_emu_step1.png)

#### 阶段 3：动态覆盖 700+ 银行与加密应用注入高仿 HTML 登录表单

* **行为序列与强迫交互**：
  1. ERMAC 上传设备信息与已安装应用列表（`getinstallapps`），从 C2 同步目标注入清单（`updateinjectandlistapps`）或响应面板的 `startinject` / `smartInjections` 指令。
  2. 后台按 `banks`（银行）、`credit_cards`（信用卡）、`shops`（购物）、`wallets`（钱包）、`emails`（邮箱）与 `crypt`（加密货币，如 `cc.bitbank.bitbank.html`、`com.binance.dev.html`、`com.coinbase.android.html`、`com.bybit.app.html` 等）分类托管超过 700 款应用的 HTML 覆盖模板（存放在后端 `public/injects` 目录，运营者可在 React 面板随时启停或上传修改）。
  3. 当受害者打开任一目标金融或加密应用时，木马立即拉起 Android WebView 全屏覆盖层渲染对应高仿登录或绑卡页面，诱骗受害者输入银行账号密码、信用卡号、CVV 或钱包凭据；提交后表单通过 JS 回调 `Android.send_log_injects` 实时捕获。此外，在野实样 `c5996e7a701f` 还具备将屏幕亮度调至归零（`screen_brightness_zero`）的黑屏掩护能力，配合全局按键记录（Keylogging）和短信/通知拦截窃取双因素验证码（2FA）。
* **真实诱骗原话 / 界面文案**：原文报告主要披露后端模板目录与回调代码结构，未逐字刊登单个银行 HTML 页面的具体提示文本。

![阶段 3 实景（报告原图）：ERMAC v3.0 后端 public/injects/html/crypt 目录与 Laravel 更新控制器代码，展示针对 Binance、Coinbase、Bybit 等大量金融与加密应用的 HTML 表单注入模板池](../../assets/report_screenshots/p2_cred/hunt-io-e97b544c8e_9c42abe5.png)

#### 阶段 4：AES-CBC 加密回传至独立 Go 窃密服务器与全量设备控制

* **行为序列与强迫交互**：
  1. 捕获到的账密表单数据、短信收件箱（`getsms`）、通讯录（`getcontacts`）、已注册谷歌等账户（`getaccounts`/`logaccounts`）、Gmail 邮件标题与正文（`gmailtitles`、`getgmailmessage`）、本地文件系统目录与文件（`fmmanager` `ls`/`dl`）及前置摄像头偷拍照片（`takephoto`），均使用 AES-CBC PKCS5 填充与硬编码初始向量 `"0123456789abcdef"` 加密。
  2. 为隐藏主 C2 面板，窃取数据被独立回传至采用 Basic Auth（响应头 `Www-Authenticate: Basic realm="LOGIN | ERMAC"`）的 Golang 数据接收服务器（`server_go`）。
  3. 运营者可在 `"ERMAC 3.0 PANEL"` 中进一步向受控终端下发 `sendsms` / `sendsmsall`（群发短信）、`startussd`（执行 USSD 转账或查询）、`forwardcall`（设置呼叫转移）、`push`（伪造自定义系统通知）、`calling`（发起拨号）、`deleteapplication`（卸载安全或目标应用）或 `killme`（自毁）指令完成账户盗刷与资金转移。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

1. **ERMAC v3.0 全栈源码与基础设施特征（Hunt.io 逆向）**：
   * **后端（PHP / Laravel）**：核心接口包括 `/api/v1/sign-in`、`/api/v1/smartInjections/{sessionId}`、`/api/v1/injects/createInjection`、`/api/v1/sendBotsCommand`、`/api/v1/{bot}/injects/updateBotInjections` 等；使用 `ermac_session` Cookie 进行鉴权，HTML 页面标题分别为 `'ERMAC 3.0 PANEL'` 与 `'ERMAC 3.0 BUILDER'`。源码存在硬编码 JWT 密钥 `"h3299xK7gdARLk85rsMyawT7K4yGbxYbkKoJo8gO3lMdl9XwJCKh2tMkdCmeeSeK"`、硬编码默认 `root` 密码 `changemeplease` 及开放注册接口漏洞。
   * **表单注入回调与后端校验**：覆盖页 HTML 通过 `Android.send_log_injects` 将表单提交至客户端回传；后端支持按 `banks,credit_cards,shops,wallets,emails,crypt` 六大分类上传 `html` 与 `png` 图标模板。
   * **加密与规避机制**：端云通信全程采用 AES-CBC PKCS5 + 硬编码 IV `"0123456789abcdef"`；源码变量与字符串采用俄文及 Base64 编码混淆；构建器集成 `obfuscapk` 对每次生成的 APK 进行类/字符串/Manifest 混淆；检测规则特征 YARA 如下：
```yara
rule Ermac_v3 {
  meta:
    author      = "@huntio"
    date        = "2025-08-09"
    description = "ERMAC Android Backdoor"
    version     = "1.0"
  strings:
    $str0  = "com.amazon.zzz" fullword
  condition:
    uint32be(0) == 0x504B0304
      and filesize < 1MB
      and $str0
}
```

2. **本地实测 ERMAC 样本静态特征**：
   * **`c5996e7a701f`（`com.lojibiwawajinu.guna`，仿 `Google Chrome`）**：含 3 个未加壳 DEX（共 `2,623,520` 字节），在 Manifest 中注册 11 个 `CATEGORY_LAUNCHER` 活动别名动态变脸隐藏；同时声明无障碍服务、设备管理器与通知监听，DEX 命中 `screen_brightness_zero`（屏幕亮度归零黑屏掩护）与 `dynamic_dex_loader`，ARSC 保留专门说服文案 `text_accessibility_service_description`，使用泄露 AOSP 密钥签名。
   * **`fd7e7e23db5f`（`com.tag.right`，仿 `QR CreatorScanner`）**：含 1 个未加壳外层 DEX（`1,136,648` 字节），将核心银行覆盖层与无障碍引导逻辑加密藏于 `6.2 MB` 资产中，运行时通过 `DexClassLoader` 反射加载；无障碍服务故意留空 `android:description`，大量 Activity 使用随机小写标签（如 `papqnkmarfmphne`、`sunittdioldpnl`）并设置 `excludeFromRecents`，使用泄露 AOSP 测试公钥 `android@android.com` 签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ERMAC v3 Banking Trojan Source Code Leak - Hunt.io](https://hunt.io/blog/ermac-v3-banking-trojan-source-code-leak)
* **真实下载样本**：
  * `Ermac`（仿 `Google Chrome`，包名 `com.lojibiwawajinu.guna`，SHA-256：`c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`）：
    * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_c5996e7a701f_c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip`
    * 样本总库解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_c5996e7a701f1154.apk`
    * 本地样本剖析：[samples/[sample] Android_Ermac_GoogleChrome_11Aliases_BlackScreen_38Perm_c5996e7a.md](%5Bsample%5D%20Android_Ermac_GoogleChrome_11Aliases_BlackScreen_38Perm_c5996e7a.md)
  * `Ermac`（仿 `QR CreatorScanner`，包名 `com.tag.right`，SHA-256：`fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02`）：
    * 样本总库解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_fd7e7e23db5f645d.apk`
    * 本地样本剖析：[samples/[sample] Android_Ermac_6MBEncryptedQRScanner_fd7e7e23.md](%5Bsample%5D%20Android_Ermac_6MBEncryptedQRScanner_fd7e7e23.md)
  * 同赛道对照实样（各自独立家族）：
    * `Escobar`（仿 `McAfee`，包名 `com.escobar.pablo`，SHA-256：`a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Escobar_a9d1561ed0d23a54.apk` ｜ [samples/[sample] Android_Escobar_EmptyHTMLTrigger_a9d1561e.md](../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/Android/02_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%98%BB%E6%96%AD%E4%B8%94%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Escobar_EmptyHTMLTrigger_a9d1561e.md)
    * `EventBot`（仿 `Flash Update`，包名 `com.example.eventbot`，SHA-256：`07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f`）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_07897d02689c2b0a.apk` ｜ [samples/[sample] Android_EventBot_12PermFlashUpdateTTF_07897d02.md](../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/Android/02_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%98%BB%E6%96%AD%E4%B8%94%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF%E6%8B%89%E8%AE%BE%E7%BD%AE/%E4%BC%AA%E9%80%A0%E6%95%85%E9%9A%9C%E6%8A%A5%E9%94%99%E4%B8%8E%E7%B4%A7%E8%BF%AB%E6%81%90%E5%90%93%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_EventBot_12PermFlashUpdateTTF_07897d02.md)
