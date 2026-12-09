# [事件] Antidot 伪装Google Play多语种更新诱导无障碍与VNC控机银行木马

* **攻击类型**：高危权限诱导（无障碍服务授权诱骗 + 仿冒系统/应用商店更新诱导） / Android 银行木马与企业员工移动端钓鱼（Mishing）
* **活跃时间与地区**：2024 年 5 月 6 日首次被 Cyble 发现；2024 年 12 月 Zimperium 披露升级企业针对性变种 `AppLite`（`AppLite Banker`）并持续活跃至 2025 年 · 覆盖多语种全球目标地区（初始样本页面覆盖德语、法语、西班牙语、俄语、葡萄牙语、罗马尼亚语、英语；AppLite 变种针对英语、西班牙语、法语、德语、意大利语、葡萄牙语、俄语用户） · 定量指标：初始样本内置 **35 条**远控指令与 **15 种** VNC 动作；AppLite 变种扩展至瞄准 **172 个**目标应用（含 **95 个银行应用**、**62 个加密货币应用**、**13 个其他金融应用**），支持 **18 种** VNC 手势与控制动作
* **涉事软件与样本**：
  * **恶意家族与变种**：`Antidot`（初始 Android 银行木马）、`AppLite` / `AppLite Banker`（升级版企业针对性变种）
  * **伪装载体与钓鱼诱饵**：伪装为 `Google Play` 更新应用（界面显示 `Update`、无障碍服务名 `New Version`）、企业级 CRM 释放器 `EmployeesCRM`、Chrome、TikTok；钓鱼网站仿冒知名企业（`Eminic`、`Euskaltel` / `Euskatel`、`Shipum`、`Distributel`、`Oasis`）及教育机构学生门户
  * **C2 服务器与通信通道**：主 C2 `hxxp://46[.]228.205.159:5055/`、`hxxps://wgona[.]click/`；备用 C2 `hxxp://213.255.246[.]209:5055`、`hxxp://193.181.23[.]70:5055`、`hxxp://188.241.240[.]75:5055`（采用 HTTP + `socket.io` WebSocket 双向长连接，`ping`/`pong` 心跳）
  * **高危权限与系统能力**：`AccessibilityService`（无障碍服务）、`NotificationListenerService`（通知监听）、`MediaProjection`（屏幕捕获/VNC）、`WakeLock`、WebView 覆盖层（Overlay）、短信收发与隐藏（`getSms`、`sendSms`、`hideSms`）、通话控制（`callForward`、`blockCalls`）、USSD 调用（`sendUssd`）、摄像头拍照（`startCamera`）、键盘记录（`getKeys`）、剪贴板读写（`textget`、`textset`）
  * **样本哈希（Cyble IOCs）**：
    * Antidot 银行木马（2024-05-06 首次发现）：SHA-256 `a6f6e6fb44626f8e609b3ccb6cbf73318baf01d08ef84720706b205f2864b116`（SHA-1 `c48240ce763e07b690e4fe79d6dfe69eeeebf8bd`；MD5 `ac79187fd3024fb9cb5d1a872461503c`）
    * Antidot 银行木马样本 2：SHA-256 `7a0664c3a9914531c84d875669f6249b433d09155b1c06ad3654c210a1798ee0`（SHA-1 `13479bb7364b710b2bb4a55ded4877d8232c0d90`；MD5 `0b6f0790c32a16e413c89bf65018ec6d`）
    * Antidot 银行木马样本 3：SHA-256 `9f8a49432e76b9c69d33ea228cc44254bc0a58bfa15eb0c51a302c59db81caa3`（SHA-1 `1c1d2fc881ea0565a372f71baf26454756bd3243`；MD5 `588d01860865256c378715ad728757cf`）
    * Dropper 释放器样本：SHA-256 `654cfe773e92261a7e2c74f4b16bd36be9286a95840b49139cf18c8d4333345b`（SHA-1 `bb2a1b5909f31f1c4d694899d502b1d9f95c66c2`；MD5 `b877636c060e5fb47f467e557acdc9ac`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多语种假更新页与企业招聘 Mishing 引流

* **行为序列与强迫交互**：
  1. **初始多语种更新诱饵（Cyble 披露）**：攻击者搭建伪造 Google Play 更新页面，并针对德语、法语、西班牙语、俄语、葡萄牙语、罗马尼亚语和英语等多语种用户渲染对应语言界面，诱骗 Android 用户下载侧载恶意 APK。
  2. **企业员工招聘 Mishing 链路（Zimperium `AppLite` 变种）**：攻击者冒充知名企业（如 `Eminic`、`Euskaltel` / `Euskatel`、`Shipum`、`Distributel`、`Oasis`）的招聘人员或 HR 代表发送高仿录用通知（Job Offer）或补充信息请求邮件，并同步搭建仿冒教育机构门户页面针对学生群体投毒。
  3. 受害者被邮件引导跳转至恶意落地页继续应聘流程或预约面试，页面诱导其下载安装用于“办公/沟通”的恶意释放器（Dropper）APK。
* **真实诱骗原话 / 界面文案**：原文未披露邮件或落地页的完整引用文本。

#### 阶段 2：Dropper 侧载伪装与二次强制“更新”安装主载荷

* **行为序列与强迫交互**：
  1. 在 AppLite 变种中，释放器安装后在设备桌面伪装为企业应用 `EmployeesCRM`（部分样本亦伪装为 `Chrome` 或 `TikTok`）。
  2. 首次启动 `EmployeesCRM` 时，应用弹出一个登录界面，受害者按照钓鱼网页上的指引创建新账号并登录后，仅看到一个没有任何实际功能的空仪表盘（empty dashboard）。
  3. 从第二次及后续每次启动起，无论用户输入什么凭据，应用都会强制弹出无法绕过的“更新”界面；受害者点击 `Update` 按钮后，界面展示伪造的 Google Play Store 图标并触发下载安装核心银行木马 `AppLite`。
  4. 在运行阶段，木马还可通过 `alertInject` 弹出不可取消的虚假更新 `AlertDialog` 逼迫点击 `Update` 跳转假登录页，或通过 `overlay_2` / `overlay_4` 在屏幕顶部弹出阻断性系统更新遮罩。
* **真实诱骗原话 / 界面文案**：

> **【AppLite 遮罩与伪造系统更新界面原文】**
> * `"Loading…"`（直译：“正在加载…”——`overlay_2` 屏幕遮罩提示）
> * `"Automatic system updates please wait"`（直译：“正在进行自动系统更新，请稍候”——`overlay_4` 覆盖屏幕顶部提示）
>
> **【原文转述话术】**
> * `alertInject` 指令触发不可取消的 `AlertDialog`，告知用户存在应用更新且更新后必须重新登录，迫使其点击 `"Update"` 按钮以打开后续假登录覆盖层。

#### 阶段 3：伪造 Google Play 更新引导开启无障碍服务

* **行为序列与强迫交互**：
  1. 主载荷安装启动后，立即向受害者展示高仿 `Google Play` 更新页面，内置 `Continue` 按钮及 5 步详细操作指引。
  2. 点击 `Continue` 后，应用直接将用户重定向至 Android 系统 `Accessibility`（无障碍）设置菜单，引导用户在 `Downloaded services`（或 `Installed services`）中找到伪装为 `New Version`（附带 Google Play 图标）的条目，并在系统弹窗 `Use New Version?` 中点击 `OK`，授予其观察操作、检索窗口内容及执行手势的最高交互权限。
  3. 一旦拿到无障碍权限，木马即在后台自动为自己授予其余敏感权限，同时借 `appGuardOn` 开启防卸载保护以阻止用户前往设置卸载应用；若木马将设备型号、语言地区与已安装应用列表上传至 C2 后被服务端判定为**非目标受害者**，C2 会返回 `sos` 指令，在设备端弹出提示框诱导用户自行卸载应用并停止后续控制。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Google Play Update 引导页原文（Cyble 实测截图）】**
> * `"Update"`
> * `"1. Tap Continue"`（直译：“1. 点击 Continue（继续）”）
> * `"2. Scroll down the following menu and press (Downloaded apps) or (Installed services) depending on the device manufacturer"`（直译：“2. 向下滚动接下来的菜单，并根据设备制造商点击（已下载的应用）或（已安装的服务）”）
> * `"3. Then press: New Version"`（直译：“3. 然后点击：New Version”）
> * `"4. Agree to Google's policy"`（直译：“4. 同意 Google 的政策”）
> * `"5. Update will take less than a minute"`（直译：“5. 更新耗时不到一分钟”）

![阶段 3 实景（报告原图）：Antidot 伪造 Google Play 更新分步指引界面、无障碍服务列表中的 New Version 伪装项及系统权限确认弹窗](../../../../assets/report_screenshots/p1_perm/cyble-com-28fdebd348_9265495c.png)

#### 阶段 4：WebSocket 双向控管、WebView 覆盖窃密与 VNC 自动解锁控屏

* **行为序列与强迫交互**：
  1. **WebSocket 双向长连接与情报回传**：木马在后台通过 `socket.io` 与 C2（`hxxp://46[.]228.205.159:5055/`）建立实时双向 WebSocket 通信，通过 `ping`（客户端上传 Base64 编码的恶意应用名称、SDK 版本、`MODEL`、`MANUFACTURER`、语言国家代码 `Locale` 及已安装应用包名列表）与 `pong`（服务端下发分配的 Bot ID 与明文指令）交互，并可通过 `setSettings` 获取 3 个备用 C2 地址。
  2. **WebView 钓鱼覆盖层与键盘记录**：C2 依据收集到的已安装应用列表，通过 `setInjections` / `setInjection` 下发目标包名与 Base64 编码的钓鱼 HTML URL。当受害者启动目标列表中的银行、加密货币或金融应用（AppLite 目标库共覆盖 172 个应用：95 个银行、62 个加密货币、13 个其他金融应用及社交应用）时，木马在合法界面上方覆盖 WebView 并注入恶意 JS 扫描所有 `input` 和 `select` 表单元素窃取凭据；同时通过 `getKeys` 实时上传带时间戳和应用名的按键记录，并通过 `getGacc` 打开带 JavaScript 接口的 WebView 窃取 Google 账号。
  3. **锁屏凭据窃取与自动解锁**：AppLite 新增 `getUnlock` 展示高仿锁屏覆盖层窃取用户的 PIN 码、图案（Pattern）或密码；随后可结合 `resetUnlok` 与无障碍服务定位 `com.android.systemui:id/lockPatternView` 将数字密码串映射至 3×3 九宫格并模拟滑动手势，在设备闲置锁屏时无需人工交互直接解锁设备。
  4. **MediaProjection VNC 实时控屏与全量拦截**：收到 `startVnc` 后利用 `MediaProjection` 捕获屏幕编码回传，再通过 `actionVnc` 配合无障碍服务执行点击、滑动、任意坐标手势（`makeGesture`）、系统导航、锁屏及剪贴板读写（`textget`/`textset`）；同步配合 `getSms`/`sendSms`/`hideSms` 窃取与隐藏短信验证码、`callForward`/`blockCalls` 转移或屏蔽指定来电、`sendUssd` 发起 USSD 请求、`startCamera` 静默拍照外传以及 `openProtect`/`openDefaultApps`/`openKeyboards` 操控系统防护与默认应用设置。
* **真实诱骗原话 / 界面文案**：原文未披露 WebView 钓鱼覆盖层内的具体银行登录文案。

---


![阶段 3 实景（报告原图）：PRODAFT 披露的 AntiDot 远控面板界面，显示受控 Pixel 7 屏幕节点树、HVNC/AppGuard 开关、黑屏/更新覆盖指令及手势/输入操控模块](../../../../assets/report_screenshots/p1_perm/thehackernews-com-bf980a9bc4_d749c2be.png)

### 真实样本静态逆向与代码对抗特征

* **反编译源码特征与反调试/混淆（Cyble）**：
  * 样本类名经过无意义混淆处理，字符串采用自定义加密函数 `N0.s(<long>)` 隐藏；在多处 `Log.e(...)` 异常日志中解密后均输出标识字符串 `"Antidot"`。
  * 调用 `Debug.isDebuggerConnected()` 检测调试环境以规避动态分析；通过 `getInstalledApplications(128)` 并过滤 `(applicationInfo.flags & 1) == 0` 枚举非系统已安装应用包名；利用 `NotificationListenerService` 的 `cancelNotification(...)` 与 `snoozeNotification(...)` 静默清除或延后状态栏通知。

![逆向实景（报告原图）：Antidot 反编译源码中的通知监听取消、反调试检查、非系统应用枚举与加密日志标签“Antidot”](../../../../assets/report_screenshots/p1_perm/cyble-com-28fdebd348_0609e5d8.png)

* **APK ZIP 头部加密标志位篡改（Zimperium）**：
  * `AppLite` 变种使用 `JSONPacker` 进行加壳保护，并修改 APK 内 ZIP 归档 **File Header** 与 **Central Directory Header** 的 `Flags` 字段（置位 **Bit 1**），在不破坏 ZIP 实际结构的前提下将文件伪标为“已加密”，使 `JADX` 等静态反编译工具错误弹出密码输入提示从而解析失败，而 Android 系统仍可正常安装运行。
* **WebSocket `ping`/`pong` 通信报文格式（Cyble）**：
  ```text
  客户端 ping：42["ping","1715751904","WyJyZXNTY3JlZW4iLCIxMDgwIiwiMTkyMCJd\n"]
  服务端 pong：42["pong",["sos","1"]]
  ```
* **锁屏图案自动化解锁控件（Zimperium）**：
  * 通过无障碍服务定位系统控件 `com.android.systemui:id/lockPatternView`，将其划分为 `3×3` 网格并按 C2 下发的数字串计算各点坐标与路径，生成触摸手势事件完成自动解锁。
* **C2 远控指令集与 VNC 动作全集（Cyble 35 项基础指令 + Zimperium AppLite 新增指令）**：
  * **基础指令（Cyble）**：`speedMod`、`pauseInject`、`stopAverlay`、`stopCamera`、`setInjections`、`unlockDevice`、`startSleep`、`sleepNow`、`onFocus`、`openApp`、`getSms`、`callForward`、`setSettings`、`offFocus`、`deleteApp`、`deleteBot`、`updateShow`、`getApps`、`getKeys`、`sos`、`actionVnc`、`lockDevice`、`vncShow`、`waitBar`、`resumeInject`、`sendPush`、`sendUssd`、`startVnc`、`treeMode`、`onScreen`、`getContacts`、`stopSound`、`stopSleep`、`startCamera`、`sendSms`。
  * **AppLite 扩展指令（Zimperium）**：`openKeyboards`、`resetUnlok`、`wakeUp`、`appGuardOff`、`appGuardOn`、`brightnessOff`、`brightnessOn`、`overlay_0`（停止覆盖）、`overlay_1`（不可点击穿透阻断覆盖）、`overlay_2`（`"Loading…"` 遮罩）、`overlay_3`（全黑屏覆盖）、`overlay_4`（`"Automatic system updates please wait"` 覆盖）、`openProtect`、`getGacc`、`getUnlock`、`hideSms`、`openSelectKeyboard`、`blockCalls`、`setInjection`、`setGacc`、`openDefaultApps`、`openSetings`、`alertInject`。
  * **VNC 动作指令**：`tap`、`swipe`、`global-recent`、`global-home`、`global-back`、`global-bar`、`global-power`、`global-lock`、`scroll-up`、`scroll-down`、`swipe-up`、`swipe-right`、`swipe-down`、`swipe-left`、`makeGesture`、`pattern`、`textget`、`textset`（Cyble 初始版中为 `textset`/`unknown`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Antidot Android Banking Trojan Masquerading as Fake Google Play Updates - Cyble](https://cyble.com/blog/new-antidot-android-banking-trojan-masquerading-as-google-play-updates)
  * [AppLite: A New AntiDot Variant Targeting Mobile Employee Devices - Zimperium](https://zimperium.com/blog/applite-a-new-antidot-variant-targeting-mobile-employee-devices)
* [New Android Malware Surge Hits Devices via Overlays, Virtualization Fraud, and NFC Theft - The Hacker News](https://thehackernews.com/2025/06/new-android-malware-surge-hits-devices.html)
* [Android Banking Trojan Antidot Disguised as Google Play Update - Dark Reading](https://www.darkreading.com/endpoint-security/android-banking-trojan-antidot-disguised-as-google-play-update)
