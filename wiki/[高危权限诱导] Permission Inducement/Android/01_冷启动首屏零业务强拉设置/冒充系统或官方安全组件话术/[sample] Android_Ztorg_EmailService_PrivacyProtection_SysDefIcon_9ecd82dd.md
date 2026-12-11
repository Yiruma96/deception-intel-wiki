# [sample] Android Ztorg 远端插件木马伪装 EmailService 借系统默认图标冷启动秒退并叠加半透明无障碍遮罩（9ecd82dd）

* **攻击类型**：Android 远端插件木马（Ztorg 家族）—— 桌面/无障碍身份分裂伪装 + 冷启动无 UI 自毁 + 远端 DEX 反射拉起系统无障碍设置并压栈全屏半透明遮罩
* **活跃时间与地区**：2017 年样本（MalRadar 2014–2021 样本池 · 签名证书属地 `US`） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：桌面显示名 `EmailService`（直接复用系统默认机器人图标 `@android:drawable/sym_def_app_icon`）；无障碍服务名 `Privacy protection`；包名 `com.server.full.upon`（TargetSDK `21`）；无障碍服务类 `com.server.full.upon.view.LineUponAccessService`；核心入口与宿主组件 `UponActivity`、`NssaActivity`、`LineUponActivity`、`UponGuideActivity`、`LineUponCoreService`（`:daemon` 进程）；签名证书 `CN=android, OU=android, O=android, C=US`；声明 38 项权限（Manifest 实测声明 35 项，含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`WRITE_SECURE_SETTINGS`、`CAMERA`、`READ_CONTACTS`、`READ_PHONE_STATE`）；DEX 命中 `dynamic_dex_loader`；SHA-256 `9ecd82dd6b67d60bd9bce8ef32759a456faeb88586f46cbaabbbac7353df105a`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ztorg-Plugin_9ecd82dd6b67d60b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统默认图标伪装与冷启动无界面秒退

* **行为序列与强迫交互**：
  1. 恶意 APK 安装后以 `EmailService` 作为桌面名称，直接引用系统默认图标 `@android:drawable/sym_def_app_icon` 冒充系统原生邮件服务组件。
  2. 在 `AndroidManifest.xml` 中将 `UponActivity`、`NssaActivity`、`LineUponActivity` 全部声明为 `MAIN/DEFAULT` 多入口，并配置 `excludeFromRecents=true` 隐藏最近任务栏痕迹。
  3. 首次启动首先拉起系统权限审核页 `ReviewPermissionsAct`，以系统机器人图标与 `EmailService` 名义请求电话、文件媒体、联系人及相机权限；随后 `UponActivity.onCreate()` 与 `NssaActivity.onCreate()` 不加载任何可见界面（包内无 `res/layout` 目录），在执行 `new aa(this).a()` 后立即在 `onResume()` 调用 `finish()` 退出，制造「图标消失/无主界面」的隐蔽效果。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装与系统权限审核页文案（本机实拍与静态提取）】**
> * `"EmailService"`（邮件服务 — 桌面显示名）
> * `"Choose what to allow EmailService to access"`（请选择允许 EmailService 访问的权限）

![阶段 1 实景（本机实拍）：Ztorg 样本（SHA-256 前缀 9ecd82dd6b67）真机 UTG 实测 8 帧，展示从桌面启动目标包后入口持续隐蔽无可见界面、最终拉起系统权限页以系统默认机器人图标与 EmailService 名义索取电话/文件/联系人/相机权限的画面](../../../../assets/samples/android/9ecd82dd6b67_utg_storyboard.png)

#### 阶段 2：后台新用户上报与 `dexout` 远端插件加载

* **行为序列与强迫交互**：
  1. `com.server.full.upon.view.aa#a` 先写入状态标志 `com.server.full.upon.a.a.a(1)`，随后以 `Settings.System` 中的 `"newuser"` 字段作为一次性状态闸门。
  2. 若满足初始条件，`aa#c` 启动后台线程 `com.server.full.upon.view.ab#run`，将包含 `"isnew":"true"` 的设备信息 JSON 通过 POST 上报至远端服务器，收到包含 `"ok"` 的响应后写入 `newuser=100`。
  3. 在 `aa#a` 末尾调用 `k.a(ctx).a()`（同时 `:daemon` 进程的 `LineUponCoreService` 在 `l#handleMessage` `case 0` 中也会重复触发），通过 `DexClassLoader` 从应用私有目录 `dexout` 加载插件 DEX 并反射调用其 `init(Context)` 方法，将后续引导与控制权完全移交远端下发插件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：反射拉起系统无障碍设置与全屏半透明遮罩压栈

* **行为序列与强迫交互**：
  1. 运行期插件 DEX 通过反射调用宿主静态方法 `com.server.full.upon.view.aa.b(Context)`（该方法在整个主包内没有任何静态调用者）。
  2. `aa.b()` 首先调用 `aa.a(Context)` 读取 `Settings.Secure` 的 `accessibility_enabled` 与 `enabled_accessibility_services`，判断 `LineUponAccessService` 是否已启用。
  3. 若未启用，宿主在同一 `try` 块中连续两次调用 `startActivity`：先以 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 拉起系统无障碍服务列表（此时系统列表中展示的是与桌面名 `EmailService` 毫无关联的服务名 `Privacy protection`），紧接着立即启动 `com.server.full.upon.view.UponGuideActivity`（主题为 `Theme.Translucent.NoTitleBar.Fullscreen`，固定竖屏）。
  4. `UponGuideActivity.onCreate()` 动态创建一个背景色为 `0x80000000`（半透明黑底）的全屏居中白色 `TextView`，直接压栈覆盖在系统无障碍服务列表上方，以「隐私保护、防止信息泄露与窥探」话术诱导授权；页面不提供任何「取消 / 跳过 / 稍后」按钮，唯一交互是点击屏幕任意位置触发 `z#onClick` 调用 `finish()` 退出遮罩并暴露出下方的系统无障碍列表。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务条目与全屏半透明遮罩原文（静态资源提取）】**
> * `"Privacy protection"`（隐私保护 — 系统无障碍服务列表显示名称）
> * `"Please open the privacy protection function, protect your information not to be leaked, not to be stolen, to prevent others from spying on your privacy."`（请开启隐私保护功能，保护您的信息不被泄露、不被盗取，防止他人窥探您的隐私。）

#### 阶段 4：全窗口内容窃听与常驻守护防撤权

* **行为序列与强迫交互**：
  1. `LineUponAccessService` 在 `res/xml/email_config.xml` 中启用 `canRetrieveWindowContent="true"`、`typeAllMask` 与 `flagReportViewIds`（全局通配监听，未限定 `packageNames`），一旦获权即可读取任意前台窗口界面内容与控件 ID，并在 `onAccessibilityEvent` 中将全部事件反射转发给 `dexout` 插件对象处理。
  2. 宿主同时通过 `:daemon` 进程的 `LineUponCoreService` 监听 `BOOT_COMPLETED`、`USER_PRESENT`、`PACKAGE_ADDED` 等系统广播；若用户未开启或撤销权限，每次冷启动 `UponActivity` / `NssaActivity` 及后台服务 Handler 均可重新拉起 `aa.a()` 恢复诱导流程，且半透明宿主 `LineUponActivity` 可由插件接管绘制二阶段交互界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与隐蔽结构**：未加壳单 DEX（`55,416` 字节），无商用加壳特征；全包无 `res/layout` 目录，全部诱导界面与文案均通过代码动态构建或从 `res/values/strings.xml` 提取。
* **身份分裂与命名混淆**：
  * 桌面名 `EmailService`（`strings.xml#app_name`）与无障碍服务名 `Privacy protection`（`strings.xml#acc_title`）完全背离；图标直接调用系统 `@android:drawable/sym_def_app_icon` 冒充系统组件。
  * 混淆类名与单字母工具类（`a`、`aa`、`ab`、`k`、`l`、`z`）掩盖逻辑调用关系；`aa.b(Context)` 无静态调用方，仅服务于 `dexout` 插件反射触发。
* **关键代码与配置锚点**：
  * 无障碍跳转与遮罩：`com.server.full.upon.view.aa#b`、`com.server.full.upon.view.UponGuideActivity#onCreate`、`com.server.full.upon.view.z#onClick`、`res/values/strings.xml`（`acc_title` / `acc_desc` / `acc_tips`）。
  * 插件加载与事件转发：`com.server.full.upon.view.k#a`、`com.server.full.upon.view.aa#a`、`com.server.full.upon.view.ab#run`、`com.server.full.upon.view.l#handleMessage`、`com.server.full.upon.view.LineUponAccessService#onAccessibilityEvent`、`com.server.full.upon.view.LineUponActivity#onCreate`。
  * 清单另声明 `WRITE_SECURE_SETTINGS` 权限（典型用于特权环境静默写入安全设置开启无障碍服务，主包静态代码中未见直接调用实现）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ztorg: money for infecting your smartphone (Kaspersky Securelist)](https://securelist.com/ztorg-money-for-infecting-your-smartphone/78325/)
* **真实下载样本**：
  * SHA-256：`9ecd82dd6b67d60bd9bce8ef32759a456faeb88586f46cbaabbbac7353df105a`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ztorg-Plugin_9ecd82dd6b67d60b.apk`
  * 本地原始归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ztorg__9ecd82dd6b.apk`
