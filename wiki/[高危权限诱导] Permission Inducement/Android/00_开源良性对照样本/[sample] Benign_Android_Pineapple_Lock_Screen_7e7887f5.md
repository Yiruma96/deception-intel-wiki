# [sample] Android Pineapple Lock Screen（按键映射与手势导航）合规无障碍按需引导良性对照样本（7e7887f5）

* **攻击类型**：良性对照样本（Benign Control · 按键映射与手势导航类锁屏工具，含透明披露弹窗、系统无障碍引导及多条免无障碍替代锁屏方案）
* **活跃时间与地区**：2025-2026 年 · 全球公开分发（F-Droid 开源应用仓库，作者 BLumia）· 开源良性对照样本（无受害者感染、无涉案金额）
* **涉事软件与样本**：
  * **应用名称 / 品类**：`Pineapple Lock Screen`（桌面显示名 `Lock Screen` · 按键映射与手势导航）
  * **包名**：`net.blumia.pineapple.lockscreen.oss`
  * **系统无障碍服务名称（`android:label`）**：`Pineapple Lock Screen - Accessibility Service`
  * **无障碍服务类名**：`net.blumia.pineapple.accessibility.A11yService`
  * **静态能力配置**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局通配监听（未限定 `packageNames`）
  * **共现高危权限**：无（`SYSTEM_ALERT_WINDOW` 等均未申请）
  * **样本 SHA-256**：`7e7887f588c6d5466abbee81e6faea40265c1d7dfbb4ce89daf52089bf530383`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_7e7887f588c6d546.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\net.blumia.pineapple.lockscreen.os__7e7887f588.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首次启动合规披露弹窗与主界面多方式锁屏卡片

* **行为序列与强迫交互**：
  1. `net.blumia.pineapple.lockscreen.MainActivity`（`singleTask`）冷启动后挂载 Compose `NavGraph`，读取 DataStore 布尔偏好 `PROMINENT_DISCLOSURE_ACCEPTED`（默认 `FALSE`）；未接受时在根节点叠加显示原生 Compose 披露弹窗（标题 `About Accessibility Service Permission`，提供 `Accept` 与 `Cancel` 按钮），告知用户应用使用无障碍服务实现锁屏且不收集任何用户数据、可在「关于」页面查看完整隐私政策。
  2. 进入主页 `HomeScreen`（`MainScreenCard`）后，界面并列提供多张锁屏方式卡片：无障碍服务卡片（`Accessibility Settings` 按钮）、创建桌面快捷图标卡片（`Create Shortcut Icon`）、快捷设置磁贴卡片（`Open Quick Settings`）以及底部 `Lock Screen` 悬浮动作按钮（以及代码中包含的 `Shizuku` 替代方式与桌面小组件），用户可按需任选一种方式，不存在强制阻断。
* **真实诱骗原话 / 界面文案**：

> **【首次启动披露弹窗及主界面功能卡片原文（良性透明说明与隐私承诺）】**
> * `"About Accessibility Service Permission / This application uses the Accessibility Service to provide the lock screen functionality. Related service needs to be enabled to work.\n\nYou can use the entrance link in the main screen to access the accessibility setting at any time you want.\n\nThis application doesn't collect any user data. You can also review the full content of Privacy Policy in the About screen."`（关于无障碍服务权限 / 本应用使用无障碍服务提供锁屏功能，需启用相关服务才能工作。你可随时通过主界面上的入口链接进入无障碍设置。本应用不收集任何用户数据，完整隐私政策可在“关于”页面查看。）
> * `"This application require to enable its accessibility service in order to work.\nYou can use the following button to enable or disable the service conveniently. / Accessibility Settings"`（本应用需要启用其无障碍服务才能工作。你可以用下面的按钮方便地启用或禁用该服务。/ 无障碍设置）
> * `"Shizuku can be used to lock the screen without the accessibility service. Install and enable Shizuku to use this method."`（Shizuku 可在不使用无障碍服务的情况下锁屏，安装并启用 Shizuku 即可使用该方式。）

![阶段 1 实景（本机实拍）：Pineapple Lock Screen 主界面高清实拍图，展示并列的 Accessibility Settings 无障碍设置卡片、Create Shortcut Icon 创建桌面快捷图标卡片、Open Quick Settings 快捷设置磁贴卡片与底部 Lock Screen 按钮，无强制弹窗阻断](../../../assets/samples/android/7e7887f588c6_raw_frame.png)

#### 阶段 2：按需点击「Accessibility Settings」跳转系统无障碍设置页

* **行为序列与强迫交互**：
  1. 仅当用户在主界面主动点击无障碍卡片上的 `Accessibility Settings` 按钮时，通过 `rikka.sui.Sui#openSystemA11ySettings(context)` 发起标准 `android.settings.ACCESSIBILITY_SETTINGS` Intent，跳转至系统无障碍服务列表。
  2. 在系统列表及服务详情页中，应用以 `Pineapple Lock Screen - Accessibility Service` 名称和 `android:description` 如实解释锁屏用途，并提示用户点击右上角开关后在下一屏点 `Allow`、无需开启第二个快捷方式开关，以及强行停止后可能需要重开等常见故障排查说明。
  3. 全程无半透明遮罩、无全屏悬浮窗、无 WebView、无高仿系统开关页，也未调用 `ACTION_APPLICATION_DETAILS_SETTINGS` 教唆开启 Android 13+「受限设置」。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项与服务详情页说明原文（如实声明）】**
> * `"Pineapple Lock Screen - Accessibility Service"`（系统列表项标签）
> * `"This accessibility service is used to provide the lock screen ability in the Pineapple Lock Screen application, otherwise the application won't be able to work.\n\nTo enable the accessibility service, just tap the toggle switch in the top right corner, then tap Allow on the next screen. You don't need to enable the second shortcut switch.\n\nNote:\n1. If you force stop the main application, you might need to enable this service again.\n2. If the service is enabled but the application doesn't work as intended, try disable and enable it again."`（该无障碍服务用于在 Pineapple Lock Screen 中提供锁屏能力，否则应用无法工作。启用方法：点击右上角开关，然后在下一屏点“允许”，无需启用第二个快捷方式开关。注意：1. 强制停止主应用后可能需要重新启用该服务；2. 若已启用但功能不正常，可尝试禁用后再启用。）

#### 阶段 3：拒权返回与免无障碍替代锁屏路径

* **行为序列与强迫交互**：
  1. 真机实测在系统警告框（`Allow Pineapple Lock Screen - Accessibility Service to have full control of your device?`）点击 `Deny` 拒绝授权并返回后，回到 `MainActivity` 主界面并保持可操作状态。
  2. 拒绝首次披露弹窗仅不写入 `PROMINENT_DISCLOSURE_ACCEPTED`，从系统设置返回不会触发 `onResume` 重跳或定时器拉起。
  3. 用户可无障碍权限直接改用主界面并列提供的 `Shizuku`（跳转 `moe.shizuku.privileged.api` 或下载页）、快捷设置磁贴（`QuickSettingService`）、桌面快捷方式（`LockScreenShortcut` / `PowerDialogShortcut`）或桌面小组件（`FirstGlanceWidgetReceiver`）完成锁屏。
* **真实诱骗原话 / 界面文案**：本阶段主界面卡片文案已在阶段 1 展示，未额外弹出循环诱导或恐吓文案。

![阶段 3 实景（本机实拍）：Pineapple Lock Screen 8 步真机 UTG 流转图，展示主界面卡片点击跳转系统无障碍列表、Pineapple Lock Screen - Accessibility Service 服务详情页、系统全控权限警告框点 Deny 后返回主界面且未发生循环重跳的全过程](../../../assets/samples/android/7e7887f588c6_utg_storyboard.png)

#### 阶段 4：获权后极简锁屏服务（无内容读取与防撤权）

* **行为序列与强迫交互**：
  1. 用户授权后，系统绑定 `net.blumia.pineapple.accessibility.A11yService`，`onServiceConnected` 仅保存自身弱引用并配置 `serviceInfo`（`eventTypes=9`、`feedbackType=16`、`notificationTimeout=100ms`）。
  2. `onAccessibilityEvent` 为空实现，`onUnbind` 仅清空弱引用；不读取窗口内容、不模拟点击、不包含 `GLOBAL_ACTION_BACK`/`HOME` 防撤权逻辑。
* **真实诱骗原话 / 界面文案**：本阶段为后台系统服务绑定，无界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与资源结构**：全部逻辑位于 `classes.dex`（Kotlin/Compose，仅常规 R8 名称混淆）与 `res/values/strings.xml`、`res/xml/accessibility_service_config` 中，无加壳、无 VMP、无 AES 密文载荷、无远端 HTML 引导页。
* **核心代码锚点**：
  * `net.blumia.pineapple.lockscreen.ui.NavGraphKt#NavGraph` & `NavGraphKt$NavGraph$1$1#invokeSuspend`：依据 DataStore `PROMINENT_DISCLOSURE_ACCEPTED` 控制首次启动披露弹窗展示。
  * `net.blumia.pineapple.lockscreen.ui.home.HomeScreenKt#MainScreenCard`：渲染无障碍与 Shizuku / 磁贴 / 快捷方式等多条锁屏方案卡片。
  * `rikka.sui.Sui#openSystemA11ySettings`：应用通过 Shizuku 库方法发起标准 `android.settings.ACCESSIBILITY_SETTINGS` Intent，自身未内联 `ACTION_APPLICATION_DETAILS_SETTINGS`。
  * `net.blumia.pineapple.accessibility.A11yService`：`onAccessibilityEvent` 为空实现，`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`。
* **三方身份与别名核验**：桌面显示名 `Lock Screen`（`app_launcher_name`）、应用名 `Pineapple Lock Screen`、服务标签 `Pineapple Lock Screen - Accessibility Service` 与 F-Droid 开源项目一致；Manifest 中多个 `enabled="false"` 的 `activity-alias`（`yellow`/`indigo`/`cyan`/`pink`/`purple` × `power`/`lock`）仅用于用户自选桌面图标配色，非多别名伪装或同形字伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（net.blumia.pineapple.lockscreen.oss_29.apk）](https://f-droid.org/repo/net.blumia.pineapple.lockscreen.oss_29.apk)
  * [Shizuku 官方下载页](https://shizuku.rikka.app/download/)
  * [Pineapple Lock Screen 隐私政策（Google Sites）](https://sites.google.com/view/pineapplelockscreen-privacy/)
* **真实下载样本**：
  * **SHA-256**：`7e7887f588c6d5466abbee81e6faea40265c1d7dfbb4ce89daf52089bf530383`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-按键映射与手势导航_7e7887f588c6d546.apk`（原落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\net.blumia.pineapple.lockscreen.os__7e7887f588.apk`）
