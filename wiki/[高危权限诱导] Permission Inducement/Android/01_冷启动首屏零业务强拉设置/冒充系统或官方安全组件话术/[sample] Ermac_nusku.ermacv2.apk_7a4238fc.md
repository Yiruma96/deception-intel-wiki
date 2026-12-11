# [sample] ERMAC v2（`nusku.ermacv2.apk` / `7a4238fc`）10 品牌动态图标顶替与 Base64 30 语种假无障碍设置浮层压栈剖析

* **攻击类型**：密码框诱导（Android 移动网银 WebView 覆盖层木马 + 10 品牌动态图标顶替 + Base64 30+ 语种克隆系统无障碍列表页 + `TYPE_APPLICATION_OVERLAY` 压栈与 2 秒拒权反拽死循环）
* **活跃时间与地区**：2024 年捕获（MalwareBazaar 在野样本） · 面向全球 30+ 语种 Android 移动银行及加密钱包用户 · 未加壳标准 APK（1 个 DEX，体积 `700,444` 字节，Manifest 声明 `32` 项权限，`targetSdk=28`）
* **涉事软件与样本**：
  * **恶意家族**：ERMAC（v2/v3 演进系）
  * **应用包名与默认名称**：`nusku.ermacv2.apk` / `Ermac-V2 Apk`（Builder 默认占位名，运行期可动态顶替为 10 个头部品牌）
  * **SHA-256**：`7a4238fc6f5d3c7731c2eb33911298eaa36986040858af56e76628c5dc83e265`
  * **10 个预埋休眠伪装 `activity-alias`**：`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`（初始均为 `enabled=false`，`targetActivity` 全部指向隐形入口 `nepesi`）
  * **核心组件与服务**：隐形入口 `nepesi`（`Theme.Translucent.NoTitleBar` + `gawago.xml` 高度 `0dip`）、返回键锁死中继 `hisuli`、前台服务 `kozoxirohizuge`、跳转器 `zafewo`、浮层压栈 `serezupifurizu`、无障碍服务 `com.cisojemopatude.yazi.nopofoyuwure.pozetinawo`（无 `android:description`）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：10 品牌动态图标顶替与 0 像素隐形入口劫持

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中预埋 10 个初始禁用（`enabled=false`）的 `activity-alias`（覆盖 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`），运行期可扫描本机已装应用并通过 `setComponentEnabledSetting` 动态切换为受害者常用大厂图标与名称（真机 UTG 中曾以 Chrome 图标配合 `Ermac-V2 Apk` 名称现身）。
  2. 受害者点击图标后，透明入口 `nepesi#onCreate` 加载 `visibility=gone`、高度 `0dip` 的空白布局 `gawago.xml`，随即跳转至中继组件 `hisuli#onCreate`。
  3. `hisuli` 在启动瞬间注册 `AlarmManager.setRepeating(10000ms)` 10 秒周期保活广播、拉起前台服务 `kozoxirohizuge`，并重写 `hisuli#onBackPressed()` 直接重新跳转自身，彻底封堵受害者按返回键退出应用的通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Base64 内嵌 30+ 语种高仿系统无障碍列表热身页

* **行为序列与强迫交互**：
  1. 隐形中继随即拉起跳转器 `zafewo`，从 DEX 内 `zafewo.a()` 硬编码的 Base64 字符串解码并加载克隆自 Android 原生“无障碍设置”界面的本地 HTML（按设备 `Locale` 自动适配 30+ 语种）。
  2. 真机 UTG 首屏（捕获 `13` 处界面元素、`125` 字符）直接渲染高仿系统列表：顶部标题与占位符显示 `..Accesname..`，下方列出 `DOWNLOADED SERVICES`、`Switch Access (OFF)`、`TalkBack (OFF)` 与高亮的 `..Accesname.. (OFF)`（附带手指点击动画图标），底部放置唯一蓝色按钮 `Open Settings`。
  3. 与此同时，应用在状态栏挂出 `Enable tag` 常驻探针通知横幅，引导受害者点击 `Open Settings` 进入下一步。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍列表 HTML 页面原文】**
> * `"..Accesname.."` / `"Accessibility Service"` / `"DOWNLOADED SERVICES"` / `"Switch Access"` / `"OFF"` / `"TalkBack"` / `"Open Settings"`（占位名称 / 无障碍服务 / 已下载的服务 / 开关控制 / 关闭 / TalkBack / 打开设置；模板另含 `%Enable_Accessibility_Service%` 动态占位符）
>
> **【状态栏催权探针通知原文】**
> * `"Ermac-V2 Apk"` / `"Enable tag"`（Ermac-V2 Apk / 启用标签）

![阶段 2 实景（本机实拍）：`zafewo` 渲染的高仿 Android 无障碍服务列表页面高清单帧（显示 ..Accesname..、DOWNLOADED SERVICES、Switch Access OFF、TalkBack OFF、带点击手势的高亮条目与底部蓝色 Open Settings 按钮）](../../../../assets/samples/android/7a4238fc6f5d_raw_frame.png)

#### 阶段 3：真设置页 `TYPE_APPLICATION_OVERLAY` 底部压栈与 2 秒拒权死循环

* **行为序列与强迫交互**：
  1. 用户点击 `Open Settings` 后，`zafewo#onCreate` 调用 `startActivityForResult(ACCESSIBILITY_SETTINGS, 12345)` 跳转至真系统无障碍列表页；与此同时，`serezupifurizu` 以 `FLAG_ACTIVITY_NO_ANIMATION` 无动画方式通过 `WindowManager.addView(WebView, type=2038, flags=262456, gravity=80)` 在屏幕底部直接压栈叠加 WebView 引导浮层（绑定 JS 桥接 `onclick="Android.onData();"`）。
  2. 在真系统无障碍列表与服务详情页中，条目显示为 Chrome 图标的 `Ermac-V2 Apk (Off)`，详情页开关为 `Use Ermac-V2 Apk`，其服务描述完全空白（系统提示 `No description provided.`），顶部通知栏仍持续悬挂 `Enable tag`。
  3. 真机 UTG 测试中，当系统弹出高危权限警告框 `Allow Ermac-V2 Apk to have full control of your device?`（含 `View and control screen` 与 `View and perform actions` 说明）并点击 `Deny` 拒绝返回无障碍列表后，**仅 `+2.0s` 即触发 `RELAUNCHED_A11Y_SETTINGS`**——恶意代码利用 `zafewo#onActivityResult` 结合 10 秒 Alarm 立刻强行重新拉起系统无障碍设置页，形成拒权反拽死循环。
* **真实诱骗原话 / 界面文案**：原文未披露额外诱导描述（该样本无障碍配置未填 `android:description`，系统详情页显示 `"No description provided."`）。

![阶段 3 实景（本机实拍）：真机 UTG 7 帧全链路实采（高仿无障碍列表 -> 真系统列表页 Ermac-V2 Apk Off -> 服务详情页 No description provided -> 完全控制警告框点 Deny -> +2.0s 触发 RELAUNCHED_A11Y_SETTINGS 重新拉起设置页）](../../../../assets/samples/android/7a4238fc6f5d_utg_storyboard.png)

#### 阶段 4：自动确认授权与 700+ 银行及加密钱包覆盖层窃密

* **行为序列与强迫交互**：
  1. 一旦受害者在循环逼迫下同意授权，无障碍服务 `pozetinawo` 即自动检索并点击系统弹窗中的 `action_button` 确认各类附加权限（如设备管理器、悬浮窗、默认短信等）。
  2. 随后木马利用 `QUERY_ALL_PACKAGES` 与无障碍窗口监控，在受害者打开目标银行或加密货币钱包应用时叠加全屏 WebView 覆盖层表单，窃取网银账密、银行卡/CVV 信息、钱包助记词及 Google Authenticator 二次验证码，并同步拦截短信 OTP。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（以下两图为同类 Android WebView 账密及银行卡核验覆盖层行为序列参照）。

![阶段 4 实景（同序列参照实拍）：Android 恶意样本 WebView 登录表单覆盖层行为序列参照（页面显示 Hey, Login Now、输入框、Next 提交按钮及 Forgot password? 链接）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列参照实拍）：二阶段银行卡核验 WebView 覆盖层参照（白底页面显示 Enter card details、American Express/Visa/MasterCard 等卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态取证锚点**：
  * 未加壳标准 APK（1 个 DEX，体积 `700,444` 字节，无加壳特征），Manifest 声明 `32` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
* **Manifest 多品牌休眠别名矩阵**：
  * 在 `AndroidManifest.xml` 中声明 10 个初始 `android:enabled="false"` 的 `activity-alias`（`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`），`targetActivity` 均指向隐形透明入口 `nepesi`（`Theme.Translucent.NoTitleBar`，布局 `gawago.xml` 设为 `visibility=gone, height=0dip`）。
* **核心组件与 DOM/JS 桥接锚点**：
  * 返回键屏蔽与保活：`hisuli#onCreate`（`AlarmManager.setRepeating(10000ms)` + 前台服务 `kozoxirohizuge`）与 `hisuli#onBackPressed()`（强跳自身）。
  * Base64 克隆设置页：`zafewo.a()` 解码 30+ 语种 HTML（含 `%Enable_Accessibility_Service%`、`..Accesname..`、内联 PNG/SVG 数据 URI `MH1LDiZuzhiYqAAAAAElFTkSuQmCC` / `svg%3E`），通过 `zafewo#onCreate` 调用 `startActivityForResult(ACCESSIBILITY_SETTINGS, 12345)` 并借助 `zafewo#onActivityResult` 在拒权后秒级重拉。
  * 底部浮层压栈：`serezupifurizu` 使用 `WindowManager.addView(WebView, type=2038, flags=262456, gravity=80)`（`TYPE_APPLICATION_OVERLAY`）并挂载 `onclick="Android.onData();"`。
  * 无障碍服务：`com.cisojemopatude.yazi.nopofoyuwure.pozetinawo`（`canRetrieveWindowContent=True`、`canPerformGestures=True`，自动点击 `action_button`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本档案为本地在野 APK 静态逆向与真机 UTG 双模实测记录，母事件详见同目录 `[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）
* **真实下载样本**：
  * 完整 SHA-256：`7a4238fc6f5d3c7731c2eb33911298eaa36986040858af56e76628c5dc83e265`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/ERMAC_7a4238fc6f5d3c77.apk`
  * 本地磁盘路径：[Ermac__7a4238fc6f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__7a4238fc6f.apk) ｜ 真机 UTG 目录：[Ermac__7a4238fc6f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__7a4238fc6f)
