# [sample] APT-C-23（Arid Viper）SpyC23 样本分析：Settings/PureTalk 三重身份错位、不可见字符 U+FFF8 别名与 Privacy Center 窃取 USSD 案（2ed77be5）

* **攻击类型**：国家级 APT 移动端定向间谍攻击（`Settings` / `PureTalk` / `Privacy Center` 三重身份错位 + `activity-alias` 植入不可见控制符 `U+FFF8` 隐匿桌面入口 + 不可跳过「隐私权限向导」连环索取录屏/通知监听/自启动 + 远端推送触发全量监听无障碍服务自动代点系统按钮并屏蔽 USSD 话费弹窗）
* **活跃时间与地区**：2020 年捕获活跃（2020 年 9 月由 ESET WeLiveSecurity 披露 `APT-C-23` 演进活动） · 中东地区（重点定向 `056` / `059` 号段移动用户） · 具体受害人数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族与威胁组织**：`SpyC23`（`SpyC23-APT-C-23`） / Arid Viper（APT-C-23）
  * **包名、版本与体量**：`com.puretalk` · `targetSdk=22` · APK 体积 `6,162,169` 字节（未加壳标准 APK，含 2 个 DEX 共 `3,589,596` 字节）
  * **多重伪装身份与无障碍服务名**：
    * 应用名（`app_name`）：`Settings`
    * 默认启用桌面启动别名（`net.axel.app.Launcher`）：`PureTalk`
    * 其余桌面别名（`net.axel.app.Extra`、`net.axel.app.Extra_Non_Trans`）：标签引用 `@string/sys_name`，值设为不可见控制符 `\ufff8`（`U+FFF8`）
    * 小米自启动跳转伪装标签（`package_label`）：`Dev Tools`
    * 无障碍服务类与列表显示名：`net.axel.app.serses.SERS_037` / `Privacy Center`（`res/xml/serviceconfig.xml` 未配置 `android:description`）
  * **签名证书主题**：`Email Address: lorenz@londatiga.net, Common Name: Lorensius W. L. T, Organizational Unit: AndroidDev, Organization: Londatiga, Locality: Bandung, State/Province`
  * **高危权限（Manifest 声明 35 项 / 核心敏感能力）**：`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103`
  * **本地归档路径**：
    * 样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_2ed77be505cd246c.apk`
    * 原始恶意样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__2ed77be505.apk`
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多重身份错位、不可见字符别名隐匿与冷启动分流

* **行为序列与强迫交互**：
  1. 样本在桌面入口与系统内部构造三重身份错位：应用总名称 `app_name` 伪装为系统组件 `"Settings"`，默认启用的启动器别名 `net.axel.app.Launcher` 显示为通讯应用 `"PureTalk"`，而 `Extra` 与 `Extra_Non_Trans` 两个别名标签则分别引用 `@string/sys_name`（值为不可见 Unicode 字符 `\ufff8`）和 `@string/app_name`（`"Settings"`）。
  2. 用户点击桌面 `PureTalk` 图标启动 `net.axel.app.activities.Main`（配置 `excludeFromRecents=true` 以避免在最近任务栏留痕）。
  3. `Main.onCreate()` 加载界面后，若检测到 `SDK >= 29` 且本地标记 `INSTA_APP_DONE` 已置位，则直接调用 `k.f()` 切换别名并跳转系统设置总页 `android.settings.SETTINGS` 后立即 `finish()` 退出；否则拉起 `Perms_Home`、`PureTalk`、`Fb_Home`、`Gplus_Home` 等引导入口。
  4. 当触发更新或异地安装恐吓窗口（`Update_dialog` / `Uninstall_Another`）时，应用弹出伪装的系统威胁检测或付费副本冲突提示诱导用户交互。
* **真实诱骗原话 / 界面文案**：

> **【桌面别名与无障碍列表伪装名称】**
> * `"Settings"`（`app_name` 及 `Extra_Non_Trans` 别名名称——设置）
> * `"PureTalk"`（默认启动器别名 `net.axel.app.Launcher` 显示名称）
> * `"\ufff8"`（`Extra` 别名标签 `@string/sys_name` 的不可见控制符 `U+FFF8`，使桌面图标名称呈现空白隐身）
> * `"Privacy Center"`（`net.axel.app.serses.SERS_037` 在系统无障碍服务列表中的显示名称——隐私中心）
>
> **【假系统威胁检测与账号冲突恐吓弹窗（`Update_dialog` / `Uninstall_Another`）】**
> * `"Android system detected some potential threats that might hack your phone.Click on the app to remove it"`（Android 系统检测到可能入侵您手机的一些潜在威胁。点击该应用将其移除）
> * `"Settings paid copy is installed in another device , It Will Be Uninstalled!"`（Settings 付费副本已安装在另一台设备上，它将被卸载！）

#### 阶段 2：不可跳过「隐私权限向导」与连环强索录屏、通知监听及自启动权

* **行为序列与强迫交互**：
  1. `net.axel.app.activities.Perms_Home`（`res/layout/activity_perms_home.xml`）作为本包唯一可见的强引导页面，以“保护隐私与正常运行”为由，在页面顶部展示提示语，并在下方依据 `Main.t` 列表动态展示 4 项功能开关：`Private Video Chat`、`Messages Encryption`、`Private Messages` 与 `Power Optimization`。
  2. 页面不提供任何「取消」或「跳过」按钮，底部主按钮初始显示 `"0/4"`（由 `setText("0/" + u)` 动态设置，覆盖布局默认 `"0/3"`）并处于禁用状态 `setEnabled(false)`，仅在全部开关完成后才允许替换为 `"NEXT"`。
  3. **强索屏幕录制（`Private Video Chat`）**：用户开启该开关后，`Perms_Home$g.a` 调用 `Perms_Home.l()` 触发 `MediaProjectionManager.createScreenCaptureIntent`（`requestCode = 31`）拉起系统投屏授权框。若用户拒绝或取消返回，`onActivityResult` 将失败计数置位或递增 `s`；在 `s <= 12` 范围内会自动再次调用 `l()` 循环拉起系统投屏授权框（前 2 次伴随 Toast 提示），最多连续逼迫 12 次。
  4. **强索通知监听（`Messages Encryption`）**：用户开启该开关后，`Perms_Home$h.a` 先调用 `o()` 检查 `enabled_notification_listeners`，随后跳转系统通知使用权列表 `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS`（`requestCode = 11`）。若用户未勾选即返回，`onActivityResult` 写入 `q.a("AUTH_STATE", false)` 并自动取消勾选该开关，底部按钮保持禁用，将用户死锁在向导页中。
  5. **强跳应用详情与国产 OEM 自启动页（`Private Messages` / `Power Optimization`）**：`Private Messages` 跳转本应用系统详情页 `APPLICATION_DETAILS_SETTINGS`；`Power Optimization` 由 `Perms_Home$j.a`（`requestCode = 41`）按设备厂商定向拉起小米安全中心 `com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`（同时通过 `putExtra("package_label", "Dev Tools")` 伪造页面标签掩盖真实包名）或华为/荣耀 `com.huawei.systemmanager` 启动管理页。
  6. 此外，`c.b.e` 模块通过 `android.settings.action.MANAGE_OVERLAY_PERMISSION` 申请悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【`Perms_Home` 隐私权限向导顶部与开关行文案（`res/values/strings.xml`）】**
> * 顶部引导语（`perms_header`）：`"Settings requirs following permissions in order to function properly and protect your privacy."`（Settings 需要以下权限才能正常工作并保护你的隐私。）
> * 开关 1（`virtual_perm`）：`"Private Video Chat"`（私人视频通话——实际对应系统媒体投屏录屏授权）
> * 开关 2（`noti_perm`）：`"Messages Encryption"`（消息加密——实际对应系统通知监听使用权）
> * 开关 3（`gp_protect_perm`）：`"Private Messages"`（私密消息——实际对应系统应用详情设置页）
> * 开关 4（`xiaomi_autostart`）：`"Power Optimization"`（电源优化——实际对应小米/华为/荣耀后台自启动管理页，并伪造 `package_label="Dev Tools"`）
> * 服务条款校验提示（`Invalid_checkbox`）：`"You must agree to the Terms of Service"`（您必须同意服务条款）
> * 底部按钮文案：`0/4` → 全部授权后变为 `"NEXT"`（下一步）

#### 阶段 3：远端推送驱动的无障碍激活检测与无描述服务潜伏

* **行为序列与强迫交互**：
  1. 该 APK 全量代码中不包含 `ACTION_ACCESSIBILITY_SETTINGS` 跳转动作，也不包含自绘无障碍教学页或悬浮遮罩。
  2. 无障碍服务 `net.axel.app.serses.SERS_037` 在 `AndroidManifest.xml` 中以 `exported="true"` 和 `android:label="Privacy Center"` 注册，其配置文件 `res/xml/serviceconfig.xml` 刻意不设置 `android:description` 说明，因此系统无障碍列表中仅显示温和的 `"Privacy Center"` 名称，不向用户提示任何读取屏幕或控制设备的能力摘要。
  3. 样本内部仅由 `k.u()` 读取系统 `enabled_accessibility_services` 被动检测无障碍是否已被启用，并由 `FirebaseMessagingService` 及其关联 `Receiver` 接收远端指令驱动后续状态流转与开启触发。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项显示名称】**
> * `"Privacy Center"`（`net.axel.app.serses.SERS_037` 的 `android:label`，`serviceconfig.xml` 中无 `android:description` 描述文本）

#### 阶段 4：自动点击系统确认按钮、屏蔽话费 USSD 弹窗与隐藏桌面图标

* **行为序列与强迫交互**：
  1. 无障碍服务 `SERS_037` 获权并触发 `onServiceConnected()` 后，调用 `setServiceInfo(eventTypes=2089, flags=2)`，配置 `canRetrieveWindowContent=true` 全局读取屏幕窗口内容。
  2. 当 `SERS_037.onAccessibilityEvent()` 接收到 `TYPE_WINDOW_STATE_CHANGED`（`eventType == 32`）事件时，自动查找节点 `com.android.settings:id/left_button` 与 `android:id/button1` 并调用 `performAction(16)`（`ACTION_CLICK`），实现在系统设置及确认对话框上替用户自动点击确认或拦截撤权操作。
  3. 当检测到包含 `056` 或 `059` 号段的 `android.app.AlertDialog`（运营商话费查询或本机号码 USSD 弹窗）时，服务立即提取内容并记录 `MOBILE_NUMBER_USSD`（同时监听 `OUTGOING_WHATSAPP_CALL` 通话事件），随即执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）关闭弹窗，使受害者无法察觉号码已被窃取。
  4. 后台 `SERS_017.onHandleIntent()` 在打印 `Application Icon Hidden` 日志后调用 `k.t()` 执行 `setComponentEnabledSetting(..., state=2)`（`COMPONENT_ENABLED_STATE_DISABLED`）禁用桌面入口组件，隐藏桌面图标以阻止受害者定位和卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（代点确认按钮、USSD 弹窗拦截及隐藏桌面图标均在无障碍服务与后台组件中静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **关键组件与类名混淆架构**：
  * 核心组件采用大批量同构命名掩护：包路径 `net.axel.app.serses.*` 与接收器包含 `40` 个 `SERS_*` / `RES_*` 同构命名组件。
  * 无障碍服务类：`net.axel.app.serses.SERS_037`；图标隐藏服务：`net.axel.app.serses.SERS_017`；引导页：`net.axel.app.activities.Main`、`net.axel.app.activities.Perms_Home`、`PureTalk`、`Fb_Home`、`Gplus_Home`、`Update_dialog`、`Uninstall_Another`。
* **Manifest 身份伪装与多别名配置**：
  * `activity-alias` 矩阵：`net.axel.app.Launcher`（默认启用，硬编码 `label="PureTalk"`）；`net.axel.app.Extra`（引用 `@string/sys_name` = `\ufff8`）；`net.axel.app.Extra_Non_Trans`（引用 `@string/app_name` = `Settings`）。
  * 主入口 `net.axel.app.activities.Main` 配置 `excludeFromRecents="true"`。
* **无障碍配置（`res/xml/serviceconfig.xml`）**：
  * `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`accessibilityEventTypes="typeAllMask"`（运行期 `setServiceInfo` 设置 `eventTypes=2089, flags=2`）、监听包名 `packageNames="@null"`（全局通配），且**缺失 `android:description` 属性**。
* **关键代码与行为锚点**：
  * `net.axel.app.activities.Main#onCreate`：检测 `SDK >= 29` 且 `INSTA_APP_DONE` 后跳转 `android.settings.SETTINGS` 并 `finish()`。
  * `net.axel.app.activities.Perms_Home#onCreate / #l / #onActivityResult / #o`：不可取消向导逻辑、`0/4` 禁用按钮校验、`createScreenCaptureIntent`（`requestCode=31`，`s <= 12` 最多 12 次循环拉起）、`ACTION_NOTIFICATION_LISTENER_SETTINGS`（`requestCode=11`）及 `enabled_notification_listeners` 校验。
  * `net.axel.app.activities.Perms_Home$j#a`：按设备厂商拉起小米 `com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`（携带 `putExtra("package_label", "Dev Tools")`）或华为/荣耀 `com.huawei.systemmanager` 启动管理页（`requestCode=41`）；`catch` 异常分支直接将开关置为已勾选并计数 `+1`。
  * `net.axel.app.utils.k#u / #t / #f`：`k.u()` 读取 `enabled_accessibility_services` 状态（被 `FirebaseMessagingService.a` 及多个 Receiver 调用）；`k.t()` 禁用组件隐藏桌面图标；`k.f()` 切换活动别名。
  * `net.axel.app.serses.SERS_037#onServiceConnected / #onAccessibilityEvent`：当 `eventType == 32` 时，按 ViewId 自动点击 `com.android.settings:id/left_button` 与 `android:id/button1`（`performAction(16)`）；捕获含 `056` / `059` 的 `android.app.AlertDialog` 记录 `MOBILE_NUMBER_USSD` 后调用 `performGlobalAction(1)` 退回关闭。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: APT-C-23 group evolves its Android spyware](https://www.welivesecurity.com/2020/09/30/aptc23-group-evolves-its-android-spyware/)
* **真实下载样本**：
  * **SpyC23 `com.puretalk` 实样**：SHA-256 `2ed77be505cd246ca41bba218d8a5c59ae6049eff2c3b72ca91433ad4fe3b103` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_2ed77be505cd246c.apk`（原样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__2ed77be505.apk`）
