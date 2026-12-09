# [事件] Beyond the Surface（NDSS 2024）系统挖掘AOSP未保护系统窗口可被悬浮窗覆盖诱点篡改默认拨号器、省电白名单与ADB调试权限

* **攻击类型**：高危权限诱导 · Android 系统级组件缺失防覆盖标志（`SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS` / HNSOW）导致的跨应用悬浮窗点击劫持（Overlay Attack / Tapjacking）
* **活跃时间与地区**：2021 年 11 月至 2022 年 12 月（研究团队提取 5 大主流手机厂商共 8 套商用 Android 10–13 原厂固件开展系统审计）→ 2024 年 2 月 26 日–3 月 1 日（研究成果《Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack》发表于美国圣地亚哥 NDSS Symposium 2024）。波及全球 Android 生态，定量披露指标如下：
  * **审计规模**：共分析 8 套商用系统固件（AOSP 10/11/12/13 分别含 75、102、197、212 个系统应用；Samsung OneUI 12 含 311 个、Vivo OriginOS 12 含 289 个、Xiaomi MIUI 12 含 245 个、Honor MagicUI 12 含 357 个）。
  * **检出漏洞总量**：在 AOSP 10–13 中分别发现 **27、16、10、7 个**未启用 HNSOW 保护的系统敏感窗口；在 4 套第三方厂商 ROM（Android 12）中共额外检出 **39 个**未保护窗口（OneUI 26 个、OriginOS 22 个、MIUI 22 个、MagicUI 14 个，且 AOSP 12 中未保护窗口在四家第三方系统中均未修复）；AOSP 12/13 与第三方 ROM 合计报告 **49 个**（10 + 39）存在覆盖劫持风险的系统窗口。
  * **厂商确认与 CVE 评级**：截至论文发表时共 **15 个**漏洞获厂商确认、分配 **5 个 CVE**（其中 **3 个为高危**），Google（确认 3 个并评定 3 个高危 CVE）、Samsung（确认 OneUI 4 个并分配 2 个中危 CVE）与 Vivo（确认 OriginOS 8 个且全部评为高危）均已发放漏洞赏金。
* **涉事软件与样本**：
  * **分析工具与方法**：自动化静态检测与 PoC 构造工具 `OverlayChecker`（基于 8,000+ 行 Java 与约 1,000 行 Python，集成 ADB、Apktool、Soot、Z3 符号求解、Fax 与 uiautomator2）。
  * **高危攻击权限**：`SYSTEM_ALERT_WINDOW`（非系统悬浮窗权限）。
  * **暴露未受保护的高危系统组件与特权变更点（精选代表案例）**：
    * **Honor MagicUI 4（Android 12 / Honor 60）**：`com.android.settings/DialerDefaultDialog`（调用 `TelecomManager.setDefaultDialer` 篡改系统默认拨号器）、`com.android.settings/RequestIgnoreBatteryOptimizations`（调用 `IDeviceIdleController.addPowerSaveWhitelistApp` 将恶意应用加入省电白名单）、`com.android.systemui/HwUsbDebuggingActivity`（调用 `IAdbManager.allowDebugging` 批准 ADB 调试授权）、`com.android.settings/BluetoothQuickDialogActivity`（`BluetoothAdapter.startDiscovery`）。
    * **Xiaomi MIUI 12（Android 12 / Xiaomi 11）**：`com.android.systemui/UsbDebuggingActivity`（`IAdbManager.allowDebugging` 授权 ADB 调试）、`com.android.settings/MiuiSmsDefaultDialog`（`SmsApplication.setDefaultApplication` 篡改默认短信应用）、`com.android.settings/PaymentDefaultDialog`（`Settings$Secure.putString` 篡改默认支付应用）、`com.android.phone/MiuiPhoneAccountSettingsActivity` 与 `com.android.settings/SimDialogActivity`（`TelecomManager.setUserSelectedOutgoingPhoneAccount` 篡改呼出电话账户）、`com.android.settings/ManageApplicationsActivity`（`NetworkPolicyManager.setUidPolicy`）。
    * **Google AOSP 12/13（Pixel 6）**：`android/HarmfulAppWarningActivity`（诱导点击 `"OPEN ANYWAY"` 绕过 Google Play Protect 有害应用警告）、`com.android.settings/RequestManageCredentials`（`KeyChain.setCredentialManagementApp` 篡改凭据管理应用）、`com.android.permissioncontroller/ReviewPermissionsActivity`（`PermissionManager.startOneTimePermissionSession`）、`com.android.managedprovisioning/PreProvisioningActivity`（`DevicePolicyManager.wipeData`）、`com.android.vpndialogs/ManageDialog`（`VpnManager.prepareVpn` 劫持 VPN 控制权）。
    * **Vivo OriginOS 12（Vivo iQOO 8）与 Samsung OneUI 12（Galaxy S21）**：`com.android.bluetoothsettings/BluetoothPermissionActivity`（静默授权蓝牙配对、PBAP 通讯录、短信与 SIM 卡访问）、`com.vivo.permissionmanager/DefaultAppConfirmActivity`（篡改默认应用）、`com.android.permissioncontroller/AppsPermissionsActivity`（`AppOpsManager.setUidMode`）、`com.android.settings/RequestToggleWiFiActivity`（Samsung OneUI 未合入 Google CVE-2021-0837 补丁）、`com.android.systemui/SensorUseStartedActivity`（解除摄像头/麦克风传感器隐私限制）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以工具或影音功能名义诱导授予 `SYSTEM_ALERT_WINDOW` 悬浮窗权限

* **行为序列与强迫交互**：
  1. 攻击者通过正规应用市场或第三方渠道分发表面正常的恶意应用（如视频播放器、无障碍辅助工具或实用小组件类 App），由于大量主流应用均合法使用悬浮窗（统计显示 Google Play 前 500 热门应用中约 35.4% 使用悬浮窗），用户极易放松警惕。
  2. 恶意应用在其 `AndroidManifest.xml` 中声明 `SYSTEM_ALERT_WINDOW` 权限，首次启动时引导用户跳转至系统设置页面手动打开「显示在其他应用上层（Display over other apps）」开关。
  3. 当恶意悬浮窗绘制后，Android 8.0+ 仅在下拉通知栏展示一条低存在感的灰色提示（如 `"[APP NAME] is Displaying Over Other Apps."`），且未标明究竟是哪个应用正在覆盖哪个系统窗口，绝大多数用户不会察觉异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段特定诈骗应用诱导文字（威胁模型指出攻击者通常借视频播放或辅助功能名义请求授权）。

#### 阶段 2：后台构造 Intent 一步直达未设防高敏系统授权窗口

* **行为序列与强迫交互**：
  1. 研究人员总结系统窗口需开启 HNSOW（`SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`）的三项充要准则：**C1 一步直达（One-Step Launch）**、**C2 敏感操作（Sensitive Operation，调用受权限保护的系统 API 或 ContentProvider）**、**C3 极简交互（Simplistic Interaction，仅需一次点击等至多一次交互即可触发敏感行为）**。
  2. 在受害者正常使用恶意应用时，恶意应用后台自动构造带有特定 `Action`、`Data`（如 MIME 类型）与 `Extra` 键值对的 `Intent`，绕过前置设置菜单直接一步拉起未设置 HNSOW 标志的系统授权弹窗（或通过不可见的后台接收器/服务间接触发）。
  3. 因跳过多步菜单浏览直接进入确认框，受害者完全缺乏当前交互上下文，无法意识到自己即将与「更改默认拨号器」「加入省电白名单」或「允许 ADB 调试」等高危系统组件交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：精准测量控件坐标并在真实确认键上方投射诱饵覆盖层

* **行为序列与强迫交互**：
  1. 目标系统窗口弹出瞬间，恶意应用依托已获得的 `SYSTEM_ALERT_WINDOW` 权限，立即在对应屏幕区域绘制全覆盖或局部遮罩的伪装界面，使之与恶意应用原有 UI 融为一体、毫无违和感。
  2. 攻击者预先通过逆向分析与 UI 测试框架（如 `uiautomator2`）测算出底层系统窗口中关键同意按钮（如 `"Allow"`、`"OK"` 或 `"OPEN ANYWAY"`）的精确屏幕坐标与尺寸，并在诱饵覆盖层同一坐标位置放置诸如「领奖确认（Congratulations! You get a gift / OK）」或伪装播放/继续按钮的可穿透交互控件。
* **真实诱骗原话 / 界面文案**：

> **【论文实证悬浮窗点击劫持诱饵按钮文案（Fig. 1b）】**
> * `"Congratulations! You get a gift"` / `"OK"`（直译：「恭喜！您获得了一份礼物」/「确定」，精准覆盖在底层系统授权窗口「允许（Allow）」按钮正上方）

#### 阶段 4：触控穿透触发底层敏感 API 完成高危提权或数据接管

* **行为序列与强迫交互**：
  1. **案例 1（Google Pixel 6 — 绕过有害应用拦截）**：针对 `HarmfulAppWarningActivity` 缺失 HNSOW 的漏洞，启动器应用在激活已被 Play 商店标记为有害的恶意应用时同步覆盖该警告窗口，诱导受害者点击底层 `"OPEN ANYWAY"` 按钮，从而在毫不知情下放行运行恶意软件。
  2. **案例 2（Vivo iQOO 8 — 链式诱导交出蓝牙、短信与通讯录）**：针对 `BluetoothPermissionActivity` 缺失 HNSOW 的漏洞，恶意应用精心编排连续 4 步遮罩诱点序列，引导受害者依次点击放行「连接攻击者蓝牙设备」→「访问短信（Access SMS）」→「访问通讯录（Access contacts）」→「访问 SIM 卡信息（Access SIM card）」，随后攻击者通过蓝牙 PBAP 等协议直接远程拉取受害者通讯录与短信。
  3. **案例 3（Honor MagicUI 4 / Xiaomi MIUI 12 — 篡改默认拨号器、省电白名单与 ADB 调试）**：在 MagicUI 与 MIUI 上，恶意应用通过一步拉起与遮罩诱点，分别直接触发 `TelecomManager.setDefaultDialer`（劫持系统默认拨号器）、`IDeviceIdleController.addPowerSaveWhitelistApp`（将自身永久加入省电白名单防杀）、`IAdbManager.allowDebugging`（授权外部或本机 ADB 调试接管设备）以及 `SmsApplication.setDefaultApplication` / `Settings$Secure.putString`（接管默认短信与支付应用）。
* **真实诱骗原话 / 界面文案**：

> **【底层系统界面被诱骗触发的真实交互按钮（Google PoC §IX-A）】**
> * `"OPEN ANYWAY"`（直译：「仍然打开」，受害者受表层覆盖按钮误导而触发该底层有害应用放行按键）

---

### 真实样本静态逆向与代码对抗特征

* **系统窗口防覆盖保护机制对比（HNSOW 正确调用范式 vs 缺失窗口）**：
  * 自 Android 10 起，AOSP 权限管理页面（如 `GrantPermissionsActivity`）通过在 `onCreate` 中调用 `addSystemFlags`、`addPrivateFlags` 或 `setPrivateFlags` 启用 `SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`，强制隐藏所有第三方应用的悬浮窗：
```java
public class GrantPermissionsActivity {
    protected void onCreate(Bundle b) {
        getWindow().addSystemFlags(
            SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS);
    }
}
```
  * 若关键授权 `Activity` 未调用上述标志，任何持有 `SYSTEM_ALERT_WINDOW` 权限的第三方应用均可在其窗口上层绘制遮罩并实施点击劫持。
* **`OverlayChecker` 判定脆弱窗口的三步静态分析特征**：
  1. **一步启动识别（C1）**：解析 `AndroidManifest.xml` 中 `exported="true"` 且 `enabled="true"` 的 `Activity`，或沿着 Soot 调用图回溯 `startActivity` / `Dialog.show` 至外部可触达组件（含 `onCreate`/`onStart`/`onResume`、`BroadcastReceiver.onReceive`、`Service.onStartCommand` 及异步 `Handler`/`AsyncTask`）。
  2. **敏感操作识别（C2）**：追踪事件处理器（如 `onClick`）及父窗口 `startActivityForResult` / `onActivityResult` 跨组件数据流，检查其是否调用了含权限校验的系统服务接口（如 `TelecomManager.setDefaultDialer`、`IDeviceIdleController.addPowerSaveWhitelistApp`、`IAdbManager.allowDebugging`）或通过 `ContentResolver` 修改受权限保护的 `ContentProvider`。
  3. **极简交互验证（C3）**：对事件处理器控制流前置分支进行 Z3 符号/混合执行验证，排除强依赖多步全局状态变更或 `EditText.getText()` / `isChecked()` 等复杂用户输入的界面，锁定单次点击即可触发敏感 API 的高危窗口，并自动解析 `getAction()`、`getType()` 及 29 类 `get*Extra()`（如 `getStringExtra`、`getParcelableExtra`）构造可一步拉起目标窗口的攻击 `Intent`。
* **第三方 ROM 补丁滞后共性**：论文实证对比发现，即便 Google 已在 AOSP 12 修复特定窗口（如修复 `RequestToggleWiFiActivity` 对应 CVE-2021-0837），下游厂商定制系统（如 Samsung OneUI Android 12）仍因未能及时合入补丁而长期暴露同类覆盖攻击面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack - NDSS 2024](https://www.ndss-symposium.org/wp-content/uploads/2024-35-paper.pdf)
