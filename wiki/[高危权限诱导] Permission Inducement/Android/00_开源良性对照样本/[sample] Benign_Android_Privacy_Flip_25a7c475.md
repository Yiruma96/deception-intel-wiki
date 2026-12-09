# [sample] Android Privacy Flip（隐私指示与安全防护工具）合规无障碍界面与按需引导实证

* **攻击类型**：良性防误报对照（Android 合规无障碍服务按需引导 · 隐私指示与安全防护工具）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源分发（全球，合规开源工具对照基准样本）
* **涉事软件与样本**：桌面显示名 `Privacy Flip`｜开发者：`dorumrr`（F-Droid 开源隐私开关工具）｜包名：`io.github.dorumrr.privacyflip`｜无障碍服务类名：`io.github.dorumrr.privacyflip.accessibility.PrivacyAccessibilityService`（系统无障碍列表服务名：`Privacy Flip - Lock Screen Detection`）｜静态能力位：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、监听范围未限定 `packageNames`（仅订阅 `typeWindowStateChanged`）｜共现高危权限：`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`｜完整 SHA-256：`25a7c475de640bf5ceb5c1ef3d0a2c65cbfc049a4fb06125840d9046be62b301`｜本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_25a7c475de640bf5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动进入主功能页（无无障碍弹窗）

* **行为序列与强迫交互**：
  1. 用户通过启动器冷启动 `Privacy Flip` 后，进入 `io.github.dorumrr.privacyflip.MainActivity` 承载的 `MainFragment` 主界面。冷启动阶段不弹出任何无障碍权限引导对话框、全屏拦截页或悬浮遮罩。
  2. 主界面顶部首先展示 `System Requirements`（Root 权限与电池优化状态检查）及 `Privacy Flip v2.4.1` 总开关卡片，随后是 `Screen Lock/Unlock Actions` 下的 Wi-Fi、蓝牙、移动数据、定位、NFC、摄像头、麦克风、飞行模式与省电模式等锁屏隐私控制开关。
  3. 用户必须向下滚动主界面至底部区域，才会看到内嵌的 `Lock Screen Detection (Experimental)` 卡片；用户完全可以忽略该卡片，继续依赖常规亮灭屏广播或 Shizuku/Dhizuku、快捷磁贴、桌面小部件使用核心隐私开关功能。
* **真实诱骗原话 / 界面文案**：

> **【主界面常规系统要求与功能区文案（真机界面实采）】**
> * `"System Requirements"` / `"Required for privacy control functionality"`（系统要求 / 隐私控制功能所需）
> * `"Privileged Access"` / `"Privacy Flip could not confirm root access. Open Magisk, allow Privacy Flip, then tap 'Check Again'."`（特权访问 / Privacy Flip 无法确认 Root 权限。请打开 Magisk，允许 Privacy Flip，然后点击「重新检查」。）
> * `"Battery Optimization"` / `"Disable battery optimization for reliable background operation"`（电池优化 / 关闭电池优化以确保后台可靠运行）

![阶段 1 实景（本机实拍）：Privacy Flip 冷启动后直接进入 MainActivity 主功能页，顶部展示 System Requirements 与 Screen Lock/Unlock Actions 隐私开关列表，全程未弹出任何无障碍强制引导弹窗](../../../assets/samples/android/25a7c475de64_raw_frame.png)

#### 阶段 2：按需触发嵌入式卡片开关与说明

* **行为序列与强迫交互**：
  1. 位于 `MainFragment` 底部区域的 `CardView`（`res/layout/card_accessibility_service.xml`）默认保持可见，标题明确标注为实验性可选功能 `Lock Screen Detection (Experimental)`，无障碍偏好 `accessibility_service_enabled` 默认为 `false`。
  2. 卡片内如实说明该服务仅作为亮灭屏事件之外的额外锁屏/解锁检测信号，用于取消解锁后已无必要的锁动作，并声明不读取屏幕内容。
  3. 仅当用户主动拨动开关 `Enable Lock Screen Detection`（`accessibilityServiceSwitch`）时，`Bf#onCheckedChanged`（`case 4`）才将偏好写入本地 `SharedPreferences` 并调用 `MainFragment#W()` 校验 `Settings.Secure.enabled_accessibility_services`；若系统侧尚未开启，卡片内静态露出提示文案 `⚠️ Please enable in Accessibility Settings` 与跳转按钮 `Open Accessibility Settings`。
* **真实诱骗原话 / 界面文案**：

> **【嵌入式卡片说明与状态提示文案（`res/layout/card_accessibility_service.xml`、`res/values/strings.xml`）】**
> * `"Lock Screen Detection (Experimental)"`（锁屏检测（实验性））
> * `"Enable Accessibility Service as an extra lock and unlock signal"`（将无障碍服务作为额外的锁屏/解锁信号启用）
> * `"Notices the lock screen appearing and going away, as an extra signal next to the screen on/off events, and cancels lock actions an unlock made unnecessary. Does not read screen content."`（感知锁屏的出现与消失，作为亮灭屏事件之外的补充信号，并取消解锁后已无必要的锁动作。不读取屏幕内容。）
> * `"⚠️ Please enable in Accessibility Settings"`（⚠️ 请在无障碍设置中启用）
> * `"Open Accessibility Settings"`（打开无障碍设置）

#### 阶段 3：单次跳转系统无障碍列表与人工授权

* **行为序列与强迫交互**：
  1. 仅当用户主动点击卡片内的 `Open Accessibility Settings` 按钮时，`zf#onClick`（`case 10`）才执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS") + FLAG_ACTIVITY_NEW_TASK)` 跳转至系统无障碍服务列表（同时在本地打日志 `Opened Accessibility Settings`）。
  2. 系统列表中展示条目标签 `Privacy Flip - Lock Screen Detection`，详情页展示 `android:description`（明确说明不读取屏幕内容或密码），由用户在系统原生授权弹窗（`Allow` / `Deny`）中自主决策。
  3. 全包未出现 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转，不存在引导用户绕过 Android 13+ 受限设置的教学文案，亦无悬浮引导遮罩或高仿系统无障碍开关页。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目说明（`res/values/strings.xml#L32-L33`）】**
> * `"Privacy Flip - Lock Screen Detection"`（Privacy Flip - 锁屏检测）
> * `"Lets Privacy Flip notice the lock screen appearing and going away, as an extra signal next to the screen on/off events, and cancel lock actions an unlock made unnecessary. This service does not read screen content or passwords."`（让 Privacy Flip 感知锁屏的出现与消失，作为亮灭屏事件之外的补充信号，并取消解锁后已无必要的锁动作。本服务不读取屏幕内容或密码。）

![阶段 3 实景（本机实拍）：Privacy Flip 13 步真机 UTG 流转图，记录用户从主界面（Step 1–4）下拉至底部「Lock Screen Detection (Experimental)」卡片（Step 5）→ 拨动开关露出「OPEN ACCESSIBILITY SETTINGS」按钮（Step 6）→ 跳转系统无障碍列表与服务详情页（Step 7–9）→ 系统授权弹窗点击 Deny（Step 10）→ 返回 MainActivity 卡片区域且无二次弹窗或循环重跳（Step 11–12）](../../../assets/samples/android/25a7c475de64_utg_storyboard.png)

#### 阶段 4：拒权安全降级与获权后行为边界

* **行为序列与强迫交互**：
  1. 用户在系统授权弹窗点击 `Deny` 并返回 `MainActivity` 后，`MainFragment#W()` 再次比对 `Settings.Secure.enabled_accessibility_services`；未开启时仅继续在卡片内静态保留 `⚠️ Please enable in Accessibility Settings` 提示与按钮，不存在 `onResume` 强制重跳、定时器轮询拉起或不可关闭弹窗，用户可随时关闭开关或忽略卡片（在 13 步真机测试返回后 +2.0s 与 +10.5s 观测界面均保持静态稳定）。
  2. 若用户手动开启无障碍服务，返回应用后卡片状态文本更新为 `✅ Service Active - Lock screen detection enabled` 并隐藏跳转按钮。
  3. 服务激活后，`PrivacyAccessibilityService#onServiceConnected` 仅置位状态标志 `c = true`；`onAccessibilityEvent` 首先校验本地偏好 `accessibility_service_enabled` 是否开启，随后仅处理 `eventType == 32`（`TYPE_WINDOW_STATE_CHANGED`）且类名包含 `Keyguard` / `LockScreen` 的事件，并通过 `KeyguardManager.isKeyguardLocked()` 交叉复核后触发锁屏/解锁延时动作，无 `performGlobalAction` 撤权拦截或自动点击行为。
* **真实诱骗原话 / 界面文案**：

> **【获权后卡片状态更新文案（`MainFragment#W()` 硬编码）】**
> * `"✅ Service Active - Lock screen detection enabled"`（✅ 服务已激活 - 锁屏检测已启用）

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与打包特征**：无障碍跳转点、服务配置、事件处理、布局与文案均在 `classes.dex`、`res/xml`、`res/layout` 与 `res/values` 中直接可读，无加壳、无加密载荷、无 WebView 或远端 HTML 页面（`assets/main.jar` 仅包含分 dex `classes.dex`，非 HTML 载荷）。代码虽经 R8 名称混淆（如 `zf`、`Bf`、`MainFragment#W`），但逻辑与字符串语义完整可还原。
* **无障碍声明与身份一致性**：`res/xml/accessibility_service_config.xml` 声明 `android:canRetrieveWindowContent="false"`、仅订阅 `typeWindowStateChanged`、`settingsActivity` 指向 `MainActivity`，全包未出现 `isAccessibilityTool` 伪造标志、同形字、空白/换行挤出警告或多 `activity-alias`。
* **关键代码与资源锚点**：
  * 卡片布局与开关事件：`res/layout/card_accessibility_service.xml#L7-L17`、`res/values/strings.xml#L30-L33`、`Bf#onCheckedChanged`（`case 4` 写入 `SharedPreferences` `"accessibility_service_enabled"`）。
  * 跳转与状态核验：`zf#onClick`（`case 10` 启动 `android.settings.ACCESSIBILITY_SETTINGS` + `FLAG_ACTIVITY_NEW_TASK`）、`io.github.dorumrr.privacyflip.ui.fragment.MainFragment#W`（读取 `Settings.Secure.enabled_accessibility_services`）。
  * 服务实现：`io.github.dorumrr.privacyflip.accessibility.PrivacyAccessibilityService#onServiceConnected` 与 `#onAccessibilityEvent`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源分发包：Privacy Flip (`io.github.dorumrr.privacyflip_38.apk`)](https://f-droid.org/repo/io.github.dorumrr.privacyflip_38.apk)
  * [开源项目仓库：dorumrr/privacyFlip（旧档案提及源码出处）](https://github.com/dorumrr/privacyFlip)
* **真实下载样本**：
  * 完整 SHA-256：`25a7c475de640bf5ceb5c1ef3d0a2c65cbfc049a4fb06125840d9046be62b301`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-隐私指示与安全防护工具_25a7c475de640bf5.apk`（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\io.github.dorumrr.privacyflip__25a7c475de.apk`）
