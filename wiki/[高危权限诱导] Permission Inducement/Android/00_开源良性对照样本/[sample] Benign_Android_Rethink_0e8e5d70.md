# [sample] [良性对照] Android Rethink 隐私与防火墙工具合规按需无障碍权限引导实证（0e8e5d70）

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 合规按需触发型无障碍权限引导，无诱骗对抗与强迫循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源发行版）· 开源良性防误报对照基准样本（单包静态代码审计与真机 UTG 实测验证，无恶意传播或涉案金额）
* **涉事软件与样本**：
  * **应用名称与宣称身份**：Rethink（`Rethink: DNS + Firewall + VPN`，F-Droid 开源隐私防护与防火墙工具，桌面显示名与系统无障碍服务名均为 `Rethink`，三方身份完全一致）
  * **包名与组件**：`com.celzero.bravedns` · 无障碍服务类 `com.celzero.bravedns.util.BackgroundAccessibilityService`
  * **静态能力与权限**：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`），事件掩码 `typeAllMask` · 共现高危权限 `CAMERA`、`QUERY_ALL_PACKAGES`
  * **样本 SHA-256**：`0e8e5d70496b506038ca4afaef868fadaac6e0b5416b80aa6e139174fa181004`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_0e8e5d70496b5060.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与常规功能导航（全程不索取无障碍权限）

* **行为序列与强迫交互**：
  1. 应用冷启动进入欢迎引导页 `com.celzero.bravedns.ui.WelcomeActivity`，提供 `Skip` 与 `Next` 按钮，介绍 Rethink 的网络监控、绕过审查与应用防火墙功能；用户点击 `Skip` 即可直接跳过，全程未触发任何无障碍授权引导。
  2. 进入单 Task 主界面 `com.celzero.bravedns.ui.HomeScreenActivity`，主界面展示 `NOT PROTECTED`、`DNS · off`、`Proxy Inactive`、`Firewall · off` 与 `START` 按钮，并弹出 `1 OF 7` 功能导览浮卡（`Your Privacy Shield`），提供 `Skip Tour` 与 `Next` 选项；用户可自由浏览应用列表（`AppListActivity`）或切换至 `Configure` 配置页。
  3. 仅当用户主动点击底部 `Configure` → `Firewall`（`FirewallActivity`）→ `Universal firewall rules` 进入通用防火墙设置页 `UniversalFirewallSettingsActivity`，并手动点击 `Block apps when not in use`（实机界面文案为 `Block any app not in use`）开关或该行文字（触发 `$$ExternalSyntheticLambda2.onClick` case 12/13）时，才按需触发无障碍状态检查。
* **真实诱骗原话 / 界面文案**：

> **【欢迎引导页与功能导览原生界面文案】**
> * `"Welcome — Rethink is the easiest way to monitor network activity, bypass Internet censorship, and firewall apps on your Android device."`（欢迎——Rethink 是监控网络活动、绕过网络审查并在 Android 设备上对应用实施防火墙的最简单方式。）
> * `"Your Privacy Shield — Start or stop Rethink's VPN tunnel. When active, your app traffic is routed through your chosen DNS, firewall, and network rules for greater control and privacy."`（你的隐私护盾——启动或停止 Rethink 的 VPN 隧道。启用后，你的应用流量将经由你选择的 DNS、防火墙与网络规则路由，以获得更强控制力与隐私保护。）

#### 阶段 2：端内按需触发原生说明弹窗

* **行为序列与强迫交互**：
  1. 在用户手动打开通用防火墙中的 `Block apps when not in use` 开关后，`UniversalFirewallSettingsActivity#recheckFirewallBackgroundMode(true)` 检测 `Utilities.isAccessibilityServiceEnabled` 与 `isAccessibilityServiceEnabledViaSettingsSecure` 均返回 `false`。
  2. 应用弹出原生 `MaterialAlertDialog`（设置 `AlertController$AlertParams.mCancelable = false`，返回键与点击弹窗外部不可直接关闭，但弹窗内明确提供了正按钮与负按钮两个操作出口）。
  3. 弹窗标题直白标明为权限说明，正文诚实解释无障碍权限仅用于区分正在使用的前台应用与未使用的后台应用，并作出不收集信息、不窥探隐私的数据边界承诺；用户可点击正按钮前往系统设置，也可点击负按钮取消。
* **真实诱骗原话 / 界面文案**：

> **【原生 MaterialAlertDialog 权限说明弹窗原文】**
> * 标题：`"Permission - Accessibility"`（权限 - 无障碍）
> * 正文：`"Rethink uses accessibility service to track which apps are in-use (foreground) versus those that are not in-use (background).\n\nRethink does not collect any information or spy on you in any way."`（Rethink 使用无障碍服务来判断哪些应用正在使用（前台）、哪些未在使用（后台）。Rethink 不会收集任何信息，也不会以任何方式窥探你。）
> * 按钮资源键：`univ_accessibility_dialog_positive`（正按钮：前往设置） / `univ_accessibility_dialog_negative`（负按钮：取消）

![阶段 2 实景（本机实拍）：Rethink 8 步真机 UTG 实测流转（Welcome 页 Skip 跳过引导 → 主页跳过『Your Privacy Shield』功能导览 → Configure 配置页 → Firewall → Universal firewall rules 列表并点击『Block any app not in use』开关，冷启动全程未主动弹出无障碍授权引导）](../../../assets/samples/android/0e8e5d70496b_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置页（无遮罩、无受限设置诱导）

* **行为序列与强迫交互**：
  1. 仅当用户在说明弹窗中主动点击正按钮时，`CaptureManager$$ExternalSyntheticLambda2#onClick`（`$r8$classId == 8` 分支）才构造并执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，跳转至系统无障碍服务列表页。
  2. 若设备环境异常导致 `ActivityNotFoundException`，应用仅弹出常规错误 Toast 提示稍后再试，不进行隐蔽绕过或强拉其他设置页。
  3. 在系统无障碍服务列表中，服务标签如实显示为 `Rethink`，`android:description` 如实声明其用于检测并拦截后台应用且不收集或出售任何信息；应用未叠加任何半透明遮罩或全屏悬浮窗，亦未植入 Android 13+ 受限设置分步解除教学或 Session 安装器绕过逻辑。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（android:description）与异常提示】**
> * 系统服务说明：`"Rethink uses accessibility service to detect and firewall background applications. Rethink does not collect or sell any information."`（Rethink 使用无障碍服务检测并对后台应用实施防火墙。Rethink 不收集、不出售任何信息。）
> * 跳转异常 Toast：`"Failure opening Accessibility Settings. Try again later!"`（打开无障碍设置失败，请稍后再试！）

#### 阶段 4：拒权安全降级与获权后行为边界

* **行为序列与强迫交互**：
  1. **拒权或未开启返回后安全降级**：用户从系统无障碍设置页返回后，`UniversalFirewallSettingsActivity#onResume` 仅回读当前状态；若 `blockAppWhenBackground` 为 `true` 但无障碍服务仍未启用，则弹出一次居中 Toast 提示，随后自动将开关与持久化状态复位为关闭，界面停留在通用防火墙设置页，不存在定时器、后台广播或 `onResume` 死循环重跳。
  2. **免无障碍替代方案**：即使用户拒绝开启无障碍权限，DNS 拦截、按应用联网规则、VPN 隧道与锁定模式等其余防火墙功能仍完全可用。
  3. **获权后正常功能与通知恢复**：服务被系统绑定后，由 `BackgroundAccessibilityService#onAccessibilityEvent` 监听前后台窗口变化并联动 `BraveVPNService#accessibilityServiceFunctional` 实施后台应用阻断，无自点确认、无自授权、亦无监听设置页执行 `GLOBAL_ACTION_BACK/HOME` 防撤权逻辑；仅当服务被系统意外杀死或崩溃时，`BraveVPNService#handleAccessibilityFailure` 发送通知栏提醒用户手动点击恢复。
* **真实诱骗原话 / 界面文案**：

> **【拒权降级 Toast 与服务停止通知栏原文】**
> * `onResume` 降级 Toast：`"Rethink accessibility service has stopped or crashed. No longer blocking backgrounded apps."`（Rethink 无障碍服务已停止或崩溃。不再阻断后台应用。）
> * 服务异常停止通知栏：`"Rethink accessibility service has stopped or crashed. No longer blocking backgrounded apps. Tap to re-enable."`（Rethink 无障碍服务已停止或崩溃。不再阻断后台应用。点击以重新启用。）

---

### 真实样本静态逆向与代码对抗特征

* **全链路静态明文可见（无加壳与动态隐藏）**：无障碍服务声明、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 文案、`UniversalFirewallSettingsActivity#recheckFirewallBackgroundMode` 弹窗、跳转分支与 `onResume` 复位逻辑均在 DEX 与资源文件中完整明文还原，未发现加壳、AES 加密载荷、WebView 或远端 HTML 引导页。
* **关键代码与资源锚点**：
  * `com.celzero.bravedns.ui.HomeScreenActivity#onCreate` / `onResume`：冷启动仅展示主界面与 VPN 状态，无任何无障碍弹窗。
  * `com.celzero.bravedns.ui.activity.UniversalFirewallSettingsActivity$$ExternalSyntheticLambda2#onClick`：用户点击 `Block apps when not in use` 开关后进入检测。
  * `com.celzero.bravedns.ui.activity.UniversalFirewallSettingsActivity#recheckFirewallBackgroundMode`：构建 `MaterialAlertDialog`（`mCancelable = false`），引用 `alert_permission_accessibility`、`alert_firewall_accessibility_explanation`、`univ_accessibility_dialog_positive`、`univ_accessibility_dialog_negative`。
  * `com.journeyapps.barcodescanner.CaptureManager$$ExternalSyntheticLambda2#onClick`（`$r8$classId == 8`）：唯一跳转点，调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * `com.celzero.bravedns.ui.activity.UniversalFirewallSettingsActivity#onResume`：回读无障碍状态并在未开启时复位开关并触发 `accessibility_failure_toast`。
  * `com.celzero.bravedns.util.BackgroundAccessibilityService#onAccessibilityEvent` 与 `com.celzero.bravedns.service.BraveVPNService#accessibilityServiceFunctional` / `#handleAccessibilityFailure`：绑定后仅做前台/后台应用判定；`res/xml/accessibility_service_config.xml` 声明 `typeAllMask`、`canRetrieveWindowContent`、`flagRetrieveInteractiveWindows`。
* **无身份混淆或伪装对抗**：
  * 桌面名、弹窗宣称身份与系统无障碍服务标签均为 `Rethink`，不存在空白/换行挤出警告或同形字伪装。
  * 应用内存在的 `activity-alias`（`com.celzero.bravedns.ui.LauncherAliasHome` / `LauncherAliasAppLock`）仅用于应用锁的桌面图标切换功能，不参与无障碍引导。
  * 唯一轻度交互限制为弹窗设置 `mCancelable = false`（屏蔽返回键与外部点击关闭），但提供明确负按钮与拒权后状态自动复位，未形成强制滞留或循环重跳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发行包：com.celzero.bravedns_709.apk](https://f-droid.org/repo/com.celzero.bravedns_709.apk)
* **真实下载样本**：
  * SHA-256：`0e8e5d70496b506038ca4afaef868fadaac6e0b5416b80aa6e139174fa181004`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_0e8e5d70496b5060.apk`
