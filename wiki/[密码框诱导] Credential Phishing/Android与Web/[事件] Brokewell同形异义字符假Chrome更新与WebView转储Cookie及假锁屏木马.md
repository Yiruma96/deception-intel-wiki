# [事件] Brokewell同形异义字符假Chrome更新与WebView转储Cookie及假锁屏木马

* **攻击类型**：Android 银行木马（Banking Trojan）与设备接管木马（Device Takeover / RAT） / 同形异义字符伪装、WebView 会话 Cookie 转储与假锁屏 PIN 窃取
* **活跃时间与地区**：2024 年 4 月 25 日由 ThreatFabric 首次公开披露（本地实样证书签发日期为 `2024-04-12`；溯源显示早期活动已活跃并持续高频迭代，几乎每日新增指令）；2024–2025 年持续演化 · 波及奥地利（`ID Austria` 数字身份认证）、欧洲「先买后付（BNPL）」金融服务及欧洲、中东和北非（MENA）、美洲、亚太（APAC）多国移动银行用户（幕后作者/团伙代号 `Baron Samedit`，运营 `Brokewell Cyber Labs` 并公开发布配套 Android 13+ 绕过投递器 `Brokewell Android Loader`）。
* **涉事软件与样本**：
  * **伪装应用、包名与 SHA-256 哈希**：
    * `GοοgΙe Chrοme`（混合希腊字母异形字，包名 `jcwAz.EpLIq.vcAZiUGZpK`）：`d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1`
    * `ID Austria`（包名 `zRFxj.ieubP.lWZzwlluca`）：`00d35cf5af2431179b24002b3a4c7fb115380ebda496d78849bf3d10055d8a88`
    * `KıarnaSıgn`（无点 `ı` 字符混淆仿冒 KlarnaSign，包名 `com.brkwl.upstracking`）：`5ebb9e5cfe091ee8e00aa67c50a4aff2da90ce9eb6aa2b703a6e0bb3364359ce`
    * `Chrome`（包名 `zRFxj.ieubP.lWZzwlluca`）：`2ac038c44f1be53a1b652cafa4eba29831c7ebb75aaa00743b11c33665ea`
  * **关联本地核验样本与签名证书**：
    * `Brokewell` / `GοοgΙe Chrοme`（`jcwAz.EpLIq.vcAZiUGZpK`，`minSdk=26` / `targetSdk=33`，35 项权限，伪造自签证书 `CN=NORTHKOREA, O=PYONGYANG, C=KP` 签发于 `2024-04-12`）：SHA-256 `d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1` ｜ 本地总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brokewell_d807070973bd_d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brokewell_d807070973bde0d8.apk`
  * **高危权限与关键组件**：`BIND_ACCESSIBILITY_SERVICE`（`com.brkwl.upstracking.AccSrvc`）、`MediaProjection`（`createScreenCaptureIntent` / `createVirtualDisplay`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、设备管理器（`doActivateAdminPermit`）、定位/通话记录/录音权限，以及内置原生二进制 `toybox-aarch64.so`、`toybox-armv7l.so`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 更新页与多品牌诱饵分发

* **行为序列与强迫交互**：
  1. 攻击者通过高仿 Chrome 浏览器更新网页诱导受害者下载安装 Android 安装包；该虚假页面复刻 Google Chrome 官方下载页版式，将文案替换为强制安全更新提示。
  2. 在此前回溯活动中，攻击者亦直接仿冒奥地利数字身份认证应用 `ID Austria` 以及「先买后付（BNPL）」金融应用 `KıarnaSıgn` 投放同家族样本，并配套使用同源作者开发的 `Brokewell Android Loader` 绕过 Android 13+ 对侧载应用开启无障碍服务的受限设置（Restricted Settings）。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Chrome 更新钓鱼页界面文案】**
> * 主标题：`"An update is required"`（直译：「需要更新」）
> * 按钮文案：`"Update Chrome"`（直译：「更新 Chrome」）
> * 底部标语：`"The secure update is here"`（直译：「安全更新已就绪」）

![阶段 1 实景（报告原图）：正版 Google Chrome 下载页（左）与分发 Brokewell 的高仿 Chrome 更新钓鱼页（右）对比](../../assets/report_screenshots/p2_cred/www-threatfabric-com-47863fcabd_504d546c.png)

![阶段 1 实景（报告原图）：ThreatFabric 监测到的多款 Brokewell.A 伪装样本，包括 ID Austria、KıarnaSıgn 与 Chrome](../../assets/report_screenshots/p2_cred/www-threatfabric-com-47863fcabd_10a946b7.png)

#### 阶段 2：同形异义字符伪装与无障碍全量监听授权

* **行为序列与强迫交互**：
  1. 恶意 APK 在设备桌面与系统设置列表中使用 Unicode 同形异义字符混淆应用显示名（如 `GοοgΙe Chrοme` 混合拉丁字母与希腊字母 `ο`/`Ι`，`KıarnaSıgn` 使用无点 `ı`），视觉上与正版应用极难分辨。
  2. 诱导受害者通过 `askPERMIT` / `doEnableUnknownSourceInstall` / `doActivateAdminPermit` 开启无障碍服务（`com.brkwl.upstracking.AccSrvc`）与设备管理器权限，并通过 `doFlipANTI_UNINSTALL` 激活防卸载保护。
  3. 获权后，木马开启全量无障碍事件日志（`doSetAggressiveACSMASK` 监听 `TYPE_ALL_MASK`），实时采集屏幕上的每一次点击、滑动、显示文本、键盘输入及打开的应用，同时具备收集设备信息（`doINIT`）、SIM 卡信息（`DumpTelephonyInfo`）、通话记录（`doGetCallHistory`）、地理位置（`doGetGeoloc`）及环境录音（`doRecordAudio`）等间谍软件能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗具体话术；应用列表呈现混入希腊字母的视觉仿冒名 `"GοοgΙe Chrοme"`（或 `"ID Austria"` / `"KıarnaSıgn"`）。

#### 阶段 3：三线凭据收割（覆盖层 + WebView Cookie 转储 + 假锁屏 PIN）

* **行为序列与强迫交互**：
  1. **传统网银覆盖层**：当受害者打开目标银行或认证应用时，木马在原应用上方叠加高仿登录覆盖层窃取账号口令。
  2. **自有 WebView 加载正版页面并转储会话 Cookie**：通过 `openWebvInject` 启动恶意应用内置 WebView 直接加载目标服务的合法登录网址；待受害者在正版登录页完成登录并触发 `onPageFinished` 回调后，立即调用系统 `CookieManager` 导出全部会话 Cookie 连同目标 URL 加密回传 C2（路由 `/webv/dump-cookies`），可借此绕过部分多因素认证接管会话。
  3. **假锁屏窃取 PIN 码与假系统更新黑屏遮罩**：下发 `askLOCKPIN` 指令弹出伪造系统锁屏界面强迫受害者输入锁屏 PIN 码（后续可配合 `doPINAutoUnlockScreen` 自动解锁设备）；在后台实施欺诈操作前，下发 `zeroBRIGHTNESS` 与 `zeroVOLUME` 将屏幕亮度和音量归零，并通过 `showOVLAY` 弹出全屏假系统更新提示框遮挡受害者视线。
* **真实诱骗原话 / 界面文案**：

> **【`showOVLAY` 全屏假系统更新遮罩原话】**
> * `"Android is updating... Please dont turn off device."`（直译：「Android 正在更新… 请勿关闭设备。」）

#### 阶段 4：屏幕投流与远程手势接管欺诈（Device Takeover）

* **行为序列与强迫交互**：
  1. 攻击者通过 `doStartProjection`（基于 `MediaProjection` 与 `VirtualDisplay`）开启实时屏幕画面推流，并通过 `doWakeScreen` 唤醒屏幕。
  2. 结合 `dispatchGesture` 与 `performGlobalAction`，远程执行元素点击（`doClickElem`）、坐标点击（`doClickXY`）、滑动（`doSwipeXY` / `DoSwipeUp` 等）、文本自动输入（`doTypingElem`）、返回/桌面/最近任务导航（`DoGlobalActionBack` / `DoGlobalActionHome` / `DoGlobalActionRecents`）及发送短信（`doSendSMS`），直接在受害者本机绕过设备指纹风控完成资金转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面话术。

---


![阶段 2 实景（同行为序列无障碍授权机制参照）：应用引导跳转 Android 系统无障碍列表后诱导点击伪装条目并弹出“Allow ... to have full control of your device?”完全控制授权弹窗](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

![阶段 3 实景（同行为序列机制参照）：目标应用切前台后注入全屏 WebView 登录覆盖层窃取账号凭据（参考画面显示 Hey, Login Now 标题、Employee ID 输入框与 Next 按钮）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同行为序列机制参照）：二阶段银行卡详情 WebView 覆盖层展示 Enter card details 标题、Card number 输入框与 Continue 按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

### 真实样本静态逆向与代码对抗特征

* **WebView 会话 Cookie 转储与核心远控指令（ThreatFabric 逆向分析）**：
  * **Cookie 转储链（`WebvInject`）**：重写 `WebViewClient.onPageFinished(WebView, String)`，在后台线程构造 JSON 对象，写入 `"routing": "/webv/dump-cookies"`、`"apk_id"`、`"mycks": CookieManager.getInstance().getCookie(s)` 及 `"myurl": s`，随即调用 `AccSrvc.encryptAndSendData(...)` 加密外传。
  * **关键 C2 指令集**：`askLOCKPIN`（假锁屏索 PIN）、`doPINAutoUnlockScreen`（自动输入 PIN 解锁）、`showOVLAY` / `doCustomShowOVLAY`（全屏假更新或自定义遮罩）、`openWebvInject`（指定 URL 注入 WebView）、`doStartProjection` / `doStopProjection`（屏幕推流）、`zeroBRIGHTNESS` / `zeroVOLUME`（亮度与音量归零）、`doFlipANTI_UNINSTALL`（防卸载开关）、`runSHELL`（执行 Shell 命令）。
* **本地实样 `d807070973bd` 静态逆向实证**：
  * **Unicode 跨字符集同形字码位**：应用显示名 `GοοgΙe Chrοme` 混合拉丁与希腊字符集（`scripts = ['GREEK', 'LATIN']`），其中小写 `o` (`U+006F`) 被替换为希腊小写 Omicron `ο` (`U+03BF`)，小写 `l` (`U+006C`) 被替换为希腊大写 Iota `Ι` (`U+0399`)，用于规避未做 Confusables 归一化的字符串规则匹配。
  * **证书与二进制载荷**：APK 含 1 个未加壳 DEX（1,624,028 字节）与 35 项清单权限；使用伪造自签证书 `CN=NORTHKOREA, O=PYONGYANG, C=KP`；内置 `toybox-aarch64.so` 与 `toybox-armv7l.so` 原生工具箱；DEX 明文命中 `AccessibilityNodeInfo`、`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`（`MediaProjection`）与 `createVirtualDisplay`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Brokewell — Do Not Go Broke From New Banking Malware (2024-04)](https://www.threatfabric.com/blogs/brokewell-do-not-go-broke-by-new-banking-malware)
* **真实下载样本**：
  * Brokewell（`GοοgΙe Chrοme`）：SHA-256 `d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brokewell_d807070973bd_d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brokewell_d807070973bde0d8.apk`
* 无新增外部 URL（旧档案标注情报来源为 ThreatFabric 与 MalwareBazaar）。
* 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brokewell_d807070973bd_d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brokewell_d807070973bde0d8.apk`
