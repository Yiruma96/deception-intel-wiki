# [sample] Hook直接以系统词Accessibility命名无障碍服务并预置13个品牌别名样本（d37a1745）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`Hook` 家族）· 冷启动单空格透明入口直跳设置、系统级 `type=2006` 全屏 WebView 悬浮引导、无障碍服务直命名为系统通用词 `Accessibility` 混淆视听、`PendingIntent` 2–3 秒定时重拉死循环、13 组主流品牌 `activity-alias` 动态变脸及网银/加密资产凭据窃密。
* **活跃时间与地区**：2024 年捕获并完成真机 UTG 复现（来源池 `MalwareBazaar_2022_2026`）· 面向全球多语种 Android 用户（HTML 遮罩模板动态随系统 `<html lang>` 切换语言；原档案未披露该单包具体感染规模与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Hook`
  * **包名与桌面显示名**：`com.yogadisodoxatuse.fapeze` / `HOOK`（鱼钩图标）
  * **无障碍服务组件与列表显示名**：服务类名 `com.vuraxafixihi.paferazo.suhuzulexoliro.cabobohadamino`；系统无障碍列表服务名直接伪装为系统通用词 `Accessibility`
  * **核心引导与覆盖组件**：透明单空格启动页 `com.yogadisodoxatuse.fapeze.hazusovahivi`、悬浮窗引导主控页 `com.vuraxafixihi.paferazo.yifakunuvaka`（`window type=2006`，JS 桥 `"Android"`）、设置页叠加 WebView 遮罩 `com.vuraxafixihi.paferazo.kimugiceyitu.segipadewezise`、定时重拉调度 `e1.k.c` / `e1.e.run`、13 个默认禁用的 `activity-alias`（`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`YouTube`、`Chrome`、`Instagram`、`TikTok`、`Telegram` 等）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`MediaProjection`
  * **SHA-256**：`d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8`（未加壳单 DEX 结构，APK 压缩体积 `1,144,704` 字节，解压后 DEX `1,525,024` 字节，共 35 项权限）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_d37a174544220e93.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__d37a174544.apk`；本地真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__d37a174544`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动单空格全透明空白入口与常驻通知引流

* **行为序列与强迫交互**：
  1. 样本以 `HOOK` 名称及鱼钩图标安装到设备后，冷启动入口 `com.yogadisodoxatuse.fapeze.hazusovahivi` 使用全透明无标题主题（`Theme.Translucent.NoTitleBar`、`noHistory`、`excludeFromRecents`）。
  2. `onCreate` 末尾直接创建仅包含单个空格字符的 `TextView`（`textView.setText(" "); setContentView(textView)`），界面无任何正常业务内容、功能说明或取消按钮，同时在系统通知栏常驻推送 `"HOOK / Enable Accessibility"` 横幅引导，随即进入权限校验与强迫跳转链。
* **真实诱骗原话 / 界面文案**：

> **【冷启动入口与常驻通知栏诱导文案（代码与真机 UTG 实测）】**
> * 应用展示名称：`"HOOK"`
> * 冷启动入口界面文本：`" "`（仅单个空格字符，无任何说明或跳过控件）
> * 常驻通知栏横幅：`"HOOK"` / `"Enable Accessibility"`（启用无障碍）

#### 阶段 2：基于悬浮窗状态的 `type=2006` 全屏 WebView 引导与直接跳设置分支

* **行为序列与强迫交互**：
  1. 引导流程进入 `com.vuraxafixihi.paferazo.yifakunuvaka.r()`，先调用 `a0.b0(this)` 检查 `SYSTEM_ALERT_WINDOW` 悬浮窗权限是否就绪。
  2. 若已获悬浮窗权限，应用在 `window type=2006` 窗口中加载全屏 WebView（`LayoutParams(-1, -1, 2, 262144, -2)`），从 `z2.d(yifakunuvaka$b.e)` 解码 Base64 HTML 并按设备语言替换 `<html lang>` 后通过 `loadDataWithBaseURL` 渲染，同时暴露名为 `"Android"` 的 JS 桥（`yifakunuvaka$g`）供页面按钮触发跳转；若尚未获悬浮窗权限，则调用 `yifakunuvaka.q()` 移除遮罩并直接转入 `e1.k.c()` 强制跳转系统无障碍设置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `yifakunuvaka` 运行期 Base64 解码后的 HTML 引导页具体正文（静态 DEX 中未见明文，需运行期拦截 `loadDataWithBaseURL` 获取）。

#### 阶段 3：系统词 `Accessibility` 命名混淆、“先关再开”话术与设置页 WebView 压栈遮罩

* **行为序列与强迫交互**：
  1. `e1.k.b()` 构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(335544320)` 将用户送至系统无障碍服务列表，并紧接着启动 `com.vuraxafixihi.paferazo.kimugiceyitu.segipadewezise`，在其 `onCreate` 中创建启用 JS 的 WebView，通过 `WindowManager.addView(..., LayoutParams(-1, -2, 2, 262152, -3))` 作为 `TYPE_APPLICATION_OVERLAY` 全屏遮罩压栈于系统设置页之上（若设备为小米且 SDK≥29 则额外附加 `CLEAR_TOP | SINGLE_TOP` 适配），且绑定 `setOnClickListener`/`setOnTouchListener` 接管屏幕点击。
  2. 在系统无障碍服务列表（`DOWNLOADED APPS`）中，该恶意服务不显示 `HOOK`，而是直接将 `android:label` 设为系统通用能力词 `"Accessibility"`（图标仍为鱼钩），诱导用户将其误认为系统自带辅助选项。
  3. 点击进入服务详情页后，描述文本（`res/values/strings.xml` 第 33 行 `text_accessibility_service_description`）仅提示“如果无障碍权限已开启，请先关闭再重新开启”，将全量读屏与手势控制权限包装成常规开关重启排障操作。随后弹出系统级高危警示框 `"Allow Accessibility to have full control of your device?"`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名与“先关再开”欺骗说明原文（`strings.xml` 与真机 UTG 实测）】**
> * 系统无障碍列表服务名：`"Accessibility"`
> * 无障碍服务说明（`text_accessibility_service_description`）：`"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已处于开启状态，请先关闭再重新开启。）
> * 设备管理器说明（`adm`）：`"Add application to admin"`（将应用添加到设备管理器）

![阶段 3a 实景（本机实拍）：本样本（d37a17454422）真机 7 帧 UTG 完整流转，展示系统 Accessibility 列表中同名条目 Accessibility（鱼钩图标）、常驻通知栏 "HOOK / Enable Accessibility"、服务详情页 "If accessibility permission has been on, please turn off then turn on." 文案及系统全控制授权弹窗](../../../../assets/samples/android/d37a17454422_utg_storyboard.png)

![阶段 3b 实景（本机实拍）：本样本（d37a17454422）在 Android 系统 Accessibility 列表页将恶意无障碍服务伪装为系统词 "Accessibility (Off)" 的高清单帧画面](../../../../assets/samples/android/d37a17454422_raw_frame.png)

#### 阶段 4：2–3 秒 `PendingIntent` 强迫重拉循环与动态 13 品牌图标换脸隐身

* **行为序列与强迫交互**：
  1. 在代码静态路径上，`e1.k.c()` 的 `gotoAccessibilityService` 通过 `Handler.postDelayed` 分别以 `2000ms` 和 `3000ms` 延迟排入 `e1.e` 与 `e1.h` 任务，`e1.e.run()` 执行 `PendingIntent.getActivity(...).send()` 强行拉起自身重回引导流，在完整无障碍开启前形成无取消入口的循环（注：在本次真机 UTG 实验中，点击系统警示框 `Deny` 后样本返回桌面并保持 `"HOOK / Enable Accessibility"` 常驻通知，呈现温和停留特征）。
  2. 攻击者在 `AndroidManifest.xml` 中预置 13 个 `enabled=false` 的 `activity-alias`（涵盖 `Facebook`、`Google Play`、`Gmail`、`WhatsApp`、`Chrome`、`Instagram`、`TikTok`、`Telegram`、`YouTube`、`Contacts` 等主流应用图标与名称），并在运行期由 `hazusovahivi.s()` 检测受害者机上已安装应用后调用 `setComponentEnabledSetting` 动态切换桌面入口身份，另有多个 `label=""` 且 `Theme.NoDisplay` 的透明 Activity 用于隐藏入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面弹窗文字（13 个别名直接使用上述被冒充大厂应用名称）。

#### 阶段 5：全局读屏、网银 WebView 覆盖层窃密、加密钱包正则监测与防卸载自启

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务 `cabobohadamino`（配置 `res/xml/hejemagarahinu.xml`）开启 `typeAllMask`、`canRetrieveWindowContent`、`canPerformGestures` 与 `flagRequestFilterKeyEvents`，配合 `MediaProjection` 录屏、`BIND_DEVICE_ADMIN` 设备管理器、短信读写与 `PACKAGE_USAGE_STATS`，监测金融应用切前台并注入 WebView 登录/银行卡核验覆盖层窃取凭据，同时在无障碍服务类内嵌 `BTC/ETH` 钱包地址正则表达式实施剪贴板或界面资产劫持监测。
  2. 服务 `onDestroy` 中调用 `e1.k.d` 自动重新拉起 `yifakunuvaka` 界面以维持驻留。
* **真实诱骗原话 / 界面文案**：原文未披露运行期动态下发的银行覆盖层表单正文。

![阶段 5 实景（同行为序列机制参照）：移动木马监测目标应用切前台后压栈的全屏 WebView 登录表单机制参照（图示为另一样本的 "Hey, Login Now" / "Employee ID" 输入框与 "Next"、"Forgot password?" 界面流转）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 5 实景（同行为序列机制参照）：网银覆盖层串联二阶段银行卡信息核验 WebView 覆盖层参照（白底网页展示 "Enter card details" 标题、卡组织标识、"Card number" 输入框与蓝色 "Continue" 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **单空格透明启动器与 `PendingIntent` 定时重拉代码特征**：
   * 样本未加壳（1 个 DEX 共 `1,525,024` 字节），包名（`com.yogadisodoxatuse.fapeze`）与服务类包名（`com.vuraxafixihi.paferazo.suhuzulexoliro.cabobohadamino`）全量随机拼音化。
   * 关键入口与重拉调用：
     ```java
     // hazusovahivi.onCreate 单空格透明占位界面
     TextView textView = new TextView(this);
     textView.setText(" ");
     setContentView(textView);

     // e1.k.b() 跳转系统无障碍设置
     new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(335544320);

     // e1.e.run() 2~3 秒 PendingIntent 强制重拉自身
     PendingIntent.getActivity(activity, 0,
         new Intent(activity, activity.getClass()).setFlags(603979776), 67108864).send();
     ```
2. **双层悬浮 WebView 遮罩与 JS 桥**：
   * `segipadewezise.onCreate` 调用 `WindowManager.addView(..., new LayoutParams(-1, -2, 2, 262152, -3))` 将 `loadDataWithBaseURL(null, strK0, "text/html", "UTF-8", null)` 渲染的网页遮罩压在系统设置之上；`yifakunuvaka.r()` 则在 `window type=2006` 中执行 `WebView.addJavascriptInterface(new yifakunuvaka$g(this, this), "Android")`。
   * **分析边界说明**：跳转逻辑、遮罩装载、定时重拉、服务权限及 13 个 `activity-alias` 均在未加壳 DEX 与 Manifest 中完整静态可证；唯一静态未见明文的部分是 `z2.d(yifakunuvaka$b.e)` 惰性持有的 Base64 引导 HTML 正文，需运行期抓取 `loadDataWithBaseURL` 参数补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `MalwareBazaar_2022_2026` 样本池实样静态逆向与本地真机 UTG 实测整理）。
* **真实下载样本**：
  * **样本实体（`Hook` · `HOOK` / 无障碍名 `Accessibility`）**：
    * 完整 SHA-256：`d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_d37a174544220e93.apk`
    * 本地实样实体与实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__d37a174544.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__d37a174544`
