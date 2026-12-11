# [sample] 2026年首份 Android 16（SDK 36）BotApp 实样：伪装 Blokada VPN 俄语错拼避检与显式引导解除受限设置

* **攻击类型**：Android 高危权限诱导 / 恶意无障碍服务滥用与受限设置（Restricted Settings）引导绕过
* **活跃时间与地区**：2026 年捕获（MalwareBazaar 2022–2026 样本池）；界面采用俄语本地化诱饵（面向俄语区用户）；具体感染量、受害人数与涉案金额未披露。
* **涉事软件与样本**：
  * **恶意家族**：`BotApp-SDK36-2026`（未归因家族 / `Unattributed`）
  * **伪装身份（三方身份割裂）**：桌面显示名 `BotApp`、系统无障碍服务名 `MyAccessibility`、本地引导页宣称品牌 `Blokada VPN`
  * **包名与目标版本**：`pgurou.iyqbx.jjzbszxo`（`targetSdk=36` / Android 16）
  * **签名证书主题**：`CN=Builder, OU=Development, O=AppBuilder, L=City, ST=State, C=US`
  * **C2 基础设施**：硬编码端点 `144[.]31[.]148[.]234:8081`
  * **高危权限与能力位**：`AndroidManifest.xml` 实测声明 17 项权限（核心权限摘要 15 项），含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；无障碍配置声明 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=true`，监听范围为全局通配（未限定 `packageNames`）
  * **文件体积与哈希**：APK 体积 `296,096` 字节（含 1 个未加壳 `classes.dex`，`225,044` 字节）；APK SHA-256：`9450373187894925be70cc62b7d91adefda11b369e39c524f8cb6fad7e6302d8`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BotApp-SDK36-2026_9450373187894925.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载投递与无界面冷启动初始化

* **行为序列与强迫交互**：
  1. 样本以 `BotApp` 为桌面图标名、伪装具备广告拦截功能的 `Blokada VPN` 工具向受害者投递安装。
  2. 用户点击桌面图标启动后，入口组件 `p4cjy.s9z8od0z7448p.gdttzt.pk9zaojld` 使用 `Theme.NoDisplay` 静默启动（用户仅见短暂黑屏过渡），在后台初始化 C2 地址 `144[.]31[.]148[.]234:8081`、无障碍服务标签 `MyAccessibility` 及施压通知标题 `MyApp Need Accessibility`，随后拉起主界面 `vkgzna2i44r` 进入权限索取流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内连续索取敏感权限、设备管理器与后台保活豁免

* **行为序列与强迫交互**：
  1. `vkgzna2i44r` 在 `callPermissions` 分支下依次触发 `requestCode 100` 运行期权限弹窗，集中索取短信读写（`READ_SMS`、`SEND_SMS`）、通讯录读取（`READ_CONTACTS`）及拨号（`CALL_PHONE`）权限。
  2. 紧接着通过 `android.app.action.ADD_DEVICE_ADMIN` 发起设备管理器激活请求，并跳转 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 要求忽略电池优化以实现后台常驻。
  3. 即便用户在系统对话框中选择拒绝，应用仍会继续推进下一阶段的网页引导流程；若 `onResume` 检测到特定状态位为 `"1"`，还会重新驱动整套权限索取链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段自定义弹窗话术（该阶段调用系统标准权限与设备管理器授权框）。

#### 阶段 3：伪装 Blokada VPN 本地俄语网页强制诱导开启无障碍

* **行为序列与强迫交互**：
  1. 前置权限流程结束后，`vkgzna2i44r.c()` 将 DEX 中硬编码的 Base64 俄语 HTML 解码写入应用缓存目录 `cacheDir/nf4OLVGkAyI3Qli9T5H4wp3COqqz5TxD.html`，并以全屏 `WebView`（`file://` 协议）加载。
  2. 页面冒充 `Blokada VPN` 广告拦截工具，宣称需要授予特殊权限才能启用广告拦截，同时在页脚打出「无追踪（Без отслеживания）」隐私承诺；全屏页面不提供任何「取消」「跳过」或「稍后」按钮。
  3. 页面截获返回键：`onBackPressed()` 仅记录日志而不关闭页面，并在 Android 13+（`SDK >= 33`）额外注册 `OnBackInvokedCallback` 拦截系统返回手势，强迫用户点击唯一正向按钮。
  4. 用户点击按钮触发 JS 桥 `Android.requestPermissionAccessibility()`，直接跳转至系统 `android.settings.ACCESSIBILITY_SETTINGS`；系统无障碍服务列表中仅显示 `MyAccessibility`，且 `android:description` 完全为空，向用户隐瞒其全局读屏与手势模拟能力。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 全屏诱导页 · 伪装 Blokada VPN 广告拦截与隐私承诺（俄语原文）】**
> * `"Blokada VPN"`（网页 `<title>` 与主标题 `<h1>`：Blokada VPN）
> * `"Настройка доступа · Приватность"`（副标题：访问设置 · 隐私）
> * `"Для включения блокировки рекламу необходимо предоставить разрешение специальных возможностей."`（正文说明：为启用广告拦截，需要授予特殊（无障碍）权限。）
> * `"Предоставить доступоочип"`（唯一主按钮：提供访问权限；其中 `доступоочип` 为刻意错拼词汇）
> * `"Blokada VPN · Без отслеживания"`（页脚声明：Blokada VPN · 无追踪）

![阶段 3 实景（同行为序列真机 UTG 参照）：9 步真机 UTG 流转（`Lucy` 家族 `Streaming Video Optimization (SVO)` 样本对照，展示以功能借口弹出无取消入口 `Attention` 诱导框、跳转系统 `Accessibility` 服务列表与 `Allow ... to have full control of your device?` 授权弹窗，以及拒权返回后反复重弹同一诱导框的强迫行为序列）](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：面向 Android 13–16 的显式「绕过受限设置」教唆拆盾

* **行为序列与强迫交互**：
  1. 针对 Android 13–16 对侧载应用启用无障碍服务的「受限设置（Restricted Settings）」系统拦截，页面内预先埋设了隐藏区块 `#bypassBlock`（初始 `display:none`）。
  2. 当页面加载完成回调 `o.k#onPageFinished` 检测到开关位开启时，通过 `evaluateJavascript` 注入执行 `showBypass()`，在页面下方平滑展示「需要手动解锁 / 绕过限制」警告卡片。
  3. 用户点击警告卡片中的按钮，触发 JS 桥 `Android.bypassRestrictedSettings()`，直接拉起系统应用详情页 `android.settings.APPLICATION_DETAILS_SETTINGS`（指向包名 `pgurou.iyqbx.jjzbszxo`），引导用户通过详情页右上角菜单手动开启「允许受限设置」，随后返回无障碍列表开启 `MyAccessibility`。
* **真实诱骗原话 / 界面文案**：

> **【WebView 注入区块 `#bypassBlock` · 显式教唆绕过受限设置（俄语原文）】**
> * `"Требуется ручная разблокировка"`（区块标题：需要手动解锁）
> * `"Ваше устройство требует рузной разблокировки для продолжения."`（引导说明：您的设备需要手动解锁才能继续；其中 `рузной` 为刻意错拼词汇）
> * `"Обойти ограничениэ"`（操作按钮：绕过限制；其中 `ограничениэ` 为刻意错拼词汇）

#### 阶段 5：拒权后 15 秒通知栏高频施压与获权后静默接管

* **行为序列与强迫交互**：
  1. 若用户未开启无障碍服务，`r.b#run` 会持续检测服务状态；一旦判定未授权，便先取消旧通知再重新推送标题为 `MyApp Need Accessibility` 的通知，并通过 `postDelayed(this, 15000L)` 每 15 秒循环重发一次施压，点击通知即重新拉回引导页。
  2. 一旦用户最终在系统设置中启用 `MyAccessibility`，`c7pfdxr93oo.onServiceConnected()` 立即置位状态标志、记录设备窗口尺寸并启动后台周期线程 `r.h#run` 向 C2 上报状态，随后进入 `onAccessibilityEvent`（包含 2,073 条指令）执行读屏与 `dispatchGesture` 模拟点击。
* **真实诱骗原话 / 界面文案**：

> **【拒权后每 15 秒循环推送的通知栏施压文案】**
> * `"MyApp Need Accessibility"`（通知标题：MyApp 需要无障碍权限）

---

### 真实样本静态逆向与代码对抗特征

* **AndroidManifest 与无障碍组件静默伪装**：
  * `AndroidManifest.xml` 实测声明 17 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；无障碍服务类为 `p4cjy.s9z8od0z7448p.gdttzt.fi3x9jnp.c7pfdxr93oo`，`android:label` 为 `MyAccessibility`，但关联配置文件 `@xml/e2x68525z6hm` 缺失 `android:description`，在系统设置列表不显示任何功能说明，同时声明 `canRetrieveWindowContent="true"`、`canPerformGestures="true"` 与 `isAccessibilityTool="true"`（伪造辅助工具标记）。
  * 启动 Activity `p4cjy.s9z8od0z7448p.gdttzt.pk9zaojld` 配置 `Theme.NoDisplay` 实现无界面静默转发。
* **DEX 硬编码 Base64 HTML 与俄语刻意错拼规避**：
  * 样本未加壳（单个 `classes.dex` 共 `225,044` 字节），但诱导 HTML 不存放在 `assets/` 目录，而是以 Base64 常量硬编码在 `vkgzna2i44r.c()`（`w.a(...)`）中，运行期解码写入 `cacheDir/nf4OLVGkAyI3Qli9T5H4wp3COqqz5TxD.html` 后加载，规避常规静态资产目录扫描；同时保留远端 HTML 覆盖开关通道（配置键 `G4N832w3q5hwhMlJoohbA5EWwBMjfam6`）。
  * HTML 故意将俄语高敏关键词刻意错拼为 `доступоочип`（原应为 `доступ` 相关词）、`рузной`（`ручной`）、`ограничениэ`（`ограничения`），以穿透基于精确关键字匹配的静态或网络正则规则。
* **JS 桥直连拆盾与返回键劫持锚点**：
  * `o.g#requestPermissionAccessibility` → `o.e#run`（case 0）→ `r.j#l` 负责拉起 `ACCESSIBILITY_SETTINGS`。
  * `o.k#onPageFinished` 在条件开关 `f4mMTFnlnlAC50Kx7qCosu6hBHsrp3Lv == "1"` 时注入 `showBypass()`；`o.g#bypassRestrictedSettings` → `o.e#run`（default 分支）→ `startActivity(APPLICATION_DETAILS_SETTINGS, package=pgurou.iyqbx.jjzbszxo)`。
  * `vkgzna2i44r.onBackPressed()` 吞掉返回事件，并在 Android 13+ 注册 `OnBackInvokedCallback` 阻断系统返回手势；`r.b#run` 实现 15,000 ms 通知栏循环施压。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 2022–2026 样本池归档（2026 年捕获），SHA-256：`9450373187894925be70cc62b7d91adefda11b369e39c524f8cb6fad7e6302d8`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BotApp-SDK36-2026_9450373187894925.apk`
  * 本地原始样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__9450373187.apk`
