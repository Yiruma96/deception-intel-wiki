# [sample] APT_Monokle_TrojanBBMXposedZeroManifest_14aa69e6（俄罗斯 STC APT Monokle 木马化 BBM：Manifest 零无障碍声明+Xposed 篡改 Settings.Secure+HideApp 隐身）

* **攻击类型**：APT 定向移动间谍木马 · Android 主流即时通讯软件二次打包木马，采用 Manifest 零无障碍注册 + Xposed Zygote 钩子篡改系统设置返回值实现零交互静默劫持无障碍
* **活跃时间与地区**：2019 年 · 俄罗斯特种技术中心（STC）关联样本（隶属 MalRadar 同池 25 个 Monokle 样本之一，与同批木马化 Skype `024beb65`、Telegram `6eae6ac1` 构成跨 IM 重打包实证；具体受害地区与感染数量本样本档案未单独披露）
* **涉事软件与样本**：重打包冒充正版软件 `BBM`（BlackBerry Messenger） · 包名 `com.bbm` · `targetSdk 23` · 恶意家族 `Monokle-STC-APT` · 内部伪系统载荷命名空间 `com.system.security_update` 与 `com.smartagents.system_service` · 自签占位证书主体：`Email Address: en@en.en, CN=en, OU=en, O=en, L=en, ST=en, C=en`（非 BlackBerry 官方签名） · 共现高危权限：`CALL_PHONE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`（`AndroidManifest.xml` 确定性审计检出 35 项权限声明，原旧档案标注 62 权限） · APK 体积 `39,479,875` 字节（含 3 个未加壳 DEX 共 `17,727,188` 字节） · SHA-256：`14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_14aa69e661332da6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：正版 IM 应用二次打包与外壳掩护

* **行为序列与强迫交互**：
  1. 攻击者将正版 `com.bbm`（BlackBerry Messenger）APK 解包重打包，注入 `com.system.security_update` 与 `com.smartagents.system_service` 间谍载荷及 `HideApp` 隐身模块，并使用全 `en` 占位字段的自签证书重新签名。
  2. 用户安装并冷启动后，`com.bbm.ui.activities.StartupActivity`（`LAUNCHER`）跳转至 `MainActivity`，前台仅呈现正常的 BBM 登录与聊天界面，全程不弹出任何无障碍权限申请弹窗、引导 Dialog 或悬浮遮罩。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（外壳仅保留 BBM 原生业务界面文案，如 `'A newer version of BBM is required.'`）。

#### 阶段 2：Zygote 阶段 Xposed 钩子注入与模块隐藏

* **行为序列与强迫交互**：
  1. 在已 Root 且安装 Xposed 框架的受控设备上，载荷通过 `com.system.security_update.xposed.XposedEntryPoint.initZygote()` 与 `KeyLogger.handleLoadPackage()` 在 Zygote 进程阶段完成注入，并经 `hookContextAttach` 钩住 `Application.attach`。
  2. `AndroidManifest.xml` 中完全不声明 `BIND_ACCESSIBILITY_SERVICE` 权限与 `<service>` 无障碍组件，也不存在 `ACTION_ACCESSIBILITY_SETTINGS` 跳转调用；同时配套 `HideApp` 模块（`HideApp.ActivityHider`、`FileConstructorModule`、`RuntimeModule`）隐藏组件与本地文件，避免被用户或常规检查发现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：篡改 `Settings.Secure` 返回值实现零交互静默授权

* **行为序列与强迫交互**：
  1. 当系统或任意调用方调用 `Settings.Secure.getStringForUser` 查询无障碍开关状态时，`com.system.security_update.xposed.keylogger.KeyLogger$10#afterHookedMethod` 拦截并按键值直接覆写返回值。
  2. 将 `enabled_accessibility_services` 的读取结果篡改为 `"com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService"`，并将 `accessibility_enabled` 覆写为 `"1"`，使系统认为该服务已开启。
  3. 由于服务从未在 Manifest 注册，系统“无障碍”设置列表中不会出现任何条目，受害者无法在设置页看到或手动关闭该服务；在未 Root 或无 Xposed 环境下该路径不会触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（零交互纯进程 Hook 授权）。

#### 阶段 4：全局事件截取与后台持久化驻留

* **行为序列与强迫交互**：
  1. 钩子伪造授权生效后，`com.system.security_update.xposed.keylogger.AccessService#onServiceConnected` 随即触发，将拦截参数设为 `info.eventTypes = -1`、`info.flags = 1`（监听全局所有应用的全部事件类型，未限定 `packageNames`）。
  2. `AccessService#onAccessibilityEvent` 重点捕获事件 `16`（`TYPE_VIEW_TEXT_CHANGED`）、`32`（窗口状态变化）以及 `8`/`16384`/`1`，持续维护 `sForegroundPackage` 与 `sAppToAccessBuffer`，静默截取各前台应用界面文本与输入内容。
  3. Manifest 另声明 `com.system.security_update.BackgroundService`（使用自定义权限 `com.system.security_update.permission.SERVICE`）及 7 个 `com.system.security_update.receivers.*` 广播接收器维持后台常驻。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DEX、SO 与资源静态结构**：
  * APK 内含 3 个未加壳标准 DEX（共 `17,727,188` 字节，无商用加壳特征），`AccessService` 与 Xposed 钩子类完整位于 `#1.dex1` 中明文可读。
  * 包含 16 个 `.so` 动态库（主要为 `libcurl`、`libssl`、`libsqlite3`、`gnustl` 及 `libbbmcore.so` 等传输与媒体业务库）及 15 份 `assets/html-*/*.html` BBM 原生扫描/帮助页面。
  * `res/values*/strings.xml` 中 `accessib` 仅命中 1 处无关业务文案 `msg_unmount_usb = "Sorry, the SD card is not accessible."`；`assets/` 中无任何无障碍引导资源。
* **关键 Xposed 钩子与组件锚点（`#1.dex1`）**：
  * `com.system.security_update.xposed.XposedEntryPoint#initZygote`
  * `com.system.security_update.xposed.keylogger.KeyLogger#handleLoadPackage`
  * `com.system.security_update.xposed.keylogger.KeyLogger$10#afterHookedMethod`（硬编码覆写键名 `enabled_accessibility_services` → `"com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService"`、`accessibility_enabled` → `"1"`）
  * `com.system.security_update.xposed.keylogger.AccessService#onServiceConnected` / `#onAccessibilityEvent`
  * `HideApp.ActivityHider`、`FileConstructorModule`、`RuntimeModule`
  * `AndroidManifest.xml` 驻留组件：`com.system.security_update.BackgroundService` 及 7 个 `com.system.security_update.receivers.*`；DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Discovers Monokle Threat Report](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
  * 归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md`
* **真实下载样本**：
  * 完整 SHA-256：`14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_14aa69e661332da6.apk`
  * 其他本地留存路径：[Monokle__14aa69e661.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Monokle__14aa69e661.apk) · [静态审计报告.md](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/Monokle__14aa69e661/%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1%E6%8A%A5%E5%91%8A.md)
