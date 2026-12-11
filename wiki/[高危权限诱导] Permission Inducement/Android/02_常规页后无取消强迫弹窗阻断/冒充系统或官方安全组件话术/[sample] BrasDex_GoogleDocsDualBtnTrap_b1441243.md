# [sample] BrasDex 冒充 Google Docs 冷启动弹窗“继续”与“取消”双按钮同绑强制跳转无障碍设置逆向分析（com.mydocs.documents / b1441243）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（冒充 Google Docs 品牌 + 透明无标题弹窗“假取消按钮”同绑强制跳无障碍设置 + 反模拟器指纹静默退出 + 获权后自动点击与关闭 Google Play 保护）
* **活跃时间与地区**：2023 年 · 巴西（拉丁美洲地区，巴西葡萄牙语界面；属 `BrasDex` 即时支付劫持木马家族实测样本）
* **涉事软件与样本**：伪装应用名 `Google Docs` · 包名 `com.mydocs.documents` · 目标 SDK `29` · 恶意家族 `BrasDex` · 无障碍服务类名 `com.mydocs.documents.Services.serviceMagic`（服务列表标签 `Ativar Google Docs`，配置文件 `res/xml/serviceconfig.xml` 未声明 `android:description`，启用 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews`、`flagReportViewIds`、`typeWindowContentChanged` 且未限定 `packageNames`） · C2 服务器 `http://brasdex.com:3000`（`/mobile`、`/accs`、`cmds`、`activation_hash`） · Manifest 声明权限含 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED` 等 · 文件大小 `1,160,423` 字节 · SHA-256 `b14412435de7ebe13c434eef79a5c24dc2c48e5483d9db2aef30b569738f4b32` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_b14412435de7ebe1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：环境指纹校验与透明跳板冷启动

* **行为序列与强迫交互**：
  1. 恶意应用桌面名称与图标伪装为 Google 官方文档产品 `Google Docs`（实际包名为 `com.mydocs.documents`，与 Google 官方毫无关联），且启动 Activity `mainActivity` 携带 `android.app.role.SMS` category。
  2. 冷启动进入 `com.mydocs.documents.mainActivity#onCreate` 后，程序首先检查 `Build.DEVICE`、`FINGERPRINT`、`MODEL`、`BOARD`、`MANUFACTURER`、`HOST`、`BRAND`、`HARDWARE`、`PRODUCT` 等系统环境指纹以甄别模拟器或沙箱环境——若命中分析环境则静默 `return` 退出，不渲染任何诱导界面。
  3. 在真实用户设备上通过校验后，`mainActivity` 立即拉起后台服务 `serviceConnect`、`serviceUpdate` 与前台服务 `serviceLoop`，随即通过 `startActivity(activityToast)` 拉起引导窗口并调用 `finish()` 销毁自身。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`mainActivity` 为透明跳板 Activity，无可见界面文案）。

#### 阶段 2：透明无标题窗口弹出“假取消按钮”双按钮同绑强制框

* **行为序列与强迫交互**：
  1. 引导载体 `com.mydocs.documents.Acts.activityToast` 配置为空标签（`android:label=""`）并叠加 `Theme.Translucent.NoTitleBar` 透明无标题主题，使弹窗看起来如同系统或 Google 原生组件发出。
  2. `activityToast#onCreate` 构造原生 `AlertDialog`，将 Base64 常量 `com.mydocs.documents.a#R` 经 `f.a` 解码为葡萄牙语诱导文本，声称必须开启无障碍才能启用 Google Docs，并在底部同时放置 `Continuar`（继续）与 `Cancelar`（取消）两个按钮。
  3. 逆向控制流实证：**`setPositiveButton("Continuar", d)` 与 `setNegativeButton("Cancelar", d)` 传入的是同一个 `DialogInterface.OnClickListener` 实例（`activityToast$1`）**。无论受害者点击“继续”还是“取消”，`onClick` 均无条件执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，彻底剥夺拒绝出口。
* **真实诱骗原话 / 界面文案**：

> **【原生 `AlertDialog` 诱导弹窗原文（巴西葡萄牙语，`com.mydocs.documents.a#R` 解码与 `activityToast#onCreate`）】**
> * `"É necessário ativar a acessibilidade para habilitar o Google Docs."`（直译：“需要启用无障碍功能才能启用 Google Docs。”）
> * 正向按钮：`"Continuar"`（直译：“继续”）
> * 负向按钮：`"Cancelar"`（直译：“取消”，实际与 `Continuar` 绑定同一跳转监听器，点击同样强跳系统无障碍设置）

![阶段 2 实景（本样本模拟器 UTG 实测 8 帧记录）：在模拟器真机运行环境中，`mainActivity` 触发反沙箱环境指纹校验并静默退出，全程停留在桌面未渲染 `activityToast` 诱导弹窗，实证其环境规避机制](../../../../assets/samples/android/b14412435de7_utg_storyboard.png)

#### 阶段 3：留空无障碍服务说明并引导开启 `Ativar Google Docs`

* **行为序列与强迫交互**：
  1. 由于应用 `targetSdkVersion=29`，无需经过 Android 13+ 受限设置步骤即可由 `activityToast$1#onClick` 直接跳转系统无障碍设置页（`android.settings.ACCESSIBILITY_SETTINGS`）。
  2. 在系统已安装服务列表中，恶意无障碍服务 `serviceMagic` 显示为命令式葡萄牙语标签 `Ativar Google Docs`（启用 Google Docs），同时配置文件 `res/xml/serviceconfig.xml` 刻意不声明 `android:description`，导致用户在详情页看不到任何权限用途说明。
  3. 若用户未授权并返回，`activityToast.onStop` 写入 `accVisible` 标记，由 C2 通道（`http://brasdex.com:3000` 的 `accs`/`cmds` 接口）及冷启动 `mainActivity` 再次拉起弹窗，应用在授权前无任何可用文档功能。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务条目名称（巴西葡萄牙语，`AndroidManifest.xml`）】**
> * `"Ativar Google Docs"`（直译：“启用 Google Docs”；`android:description` 刻意留空）

#### 阶段 4：自动点击系统授权、关闭 Google Play 保护与 C2 远控

* **行为序列与强迫交互**：
  1. 用户开启 `Ativar Google Docs` 后，`serviceMagic#onServiceConnected` 与 `onAccessibilityEvent`（监听 `typeWindowContentChanged`、`typeViewClicked`）立即启动节点检索与自动化点击，并持有 `WindowManager` 悬浮窗对象（`RelativeLayout`、`TextView`、`ProgressBar`）用于叠层遮蔽与提示。
  2. 静态逆向在代码中提取出明确的节点定位字符串：`com.android.settings.SubSettings`、`com.android.settings:id/action_button`、`com.android.settings:id/left_button`、`android:id/button1`、`com.android.packageinstaller:id/permission_allow_button`，以及针对 Google 安全机制的 `com.android.vending:id/play_protect_settings` 和 `com.google.android.gms.security.settings.verifyappssettingsactivity`，用于在获权后自动点击系统确认弹窗并关闭 Google Play Protect 应用扫描保护。
  3. 同时样本结合 `BOOT_COMPLETED`、`PACKAGE_ADDED` 自启接收器、电池优化豁免（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）及 `WATCH_SETTINGS` / `WATCH_PKG_INSTALLER` / `PERFORM_GLOBAL_ACTION` 配置对抗撤权与卸载，并向 `http://brasdex.com:3000` 回传激活状态与接收远端指令（`cmds`、`activation_hash`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **欺骗性双按钮控制流（Deceptive Cancel Trap）**：
  * `activityToast#onCreate`：`new AlertDialog.Builder(this).setMessage(a.R).setPositiveButton("Continuar", d).setNegativeButton("Cancelar", d).show()`
  * 监听器 `com.mydocs.documents.Acts.activityToast$1#onClick` 对 `BUTTON_POSITIVE` 与 `BUTTON_NEGATIVE` 无分支区分，统一执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
* **Base64 弹窗常量与透明无标签载体**：
  * 弹窗文本以 Base64 常量存放于 `com.mydocs.documents.a#R`（`w4kgbmVjZXNzw6FyaW8gYXRpdmFyIGEgYWNlc3NpYmlsaWRhZGUgcGFyYSBhIGhhYmlsaXRhciBvIEdvb2dsZSBEb2NzLg==`），运行时由 `f.a` 解码；
  * `activityToast` 使用 `android:label=""` 与 `Theme.Translucent.NoTitleBar` 隐藏来源标识。
* **反沙箱指纹与无障碍节点自动点击锚点**：
  * 环境检测：`com.mydocs.documents.mainActivity#onCreate` 检查 `Build.DEVICE`、`FINGERPRINT`、`MODEL`、`BOARD`、`MANUFACTURER`、`HOST`、`BRAND`、`HARDWARE`、`PRODUCT`。
  * 自动化定位与 C2 通信：`com.mydocs.documents.Services.serviceMagic#onServiceConnected`、`com.mydocs.documents.a#aB`；C2 端点 `http://brasdex.com:3000`（`/mobile`、`/accs`、`cmds`、`activation_hash`）。
* **无障碍配置与权限命中**：
  * `res/xml/serviceconfig.xml` 声明 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews`、`flagReportViewIds`、`typeWindowContentChanged`，未设 `android:description` 且未限定 `packageNames`。
  * 字节与清单实测确认申请 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`RECEIVE_BOOT_COMPLETED`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；DEX 命中 `AccessibilityService`、`AccessibilityNodeInfo`（本样本未在本地资源中检出银行覆盖层 HTML 或密码框 UI，核心诱骗与劫持完全依托无障碍服务与后续远端指令链）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 复现的单包实证档案；家族背景参见同目录 `[事件] BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马.md`）。
* **真实下载样本**：
  * SHA-256：`b14412435de7ebe13c434eef79a5c24dc2c48e5483d9db2aef30b569738f4b32`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_b14412435de7ebe1.apk`
  * 原始落盘样本与真机 UTG 取证目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BrasDex__b14412435d.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BrasDex__b14412435d`
