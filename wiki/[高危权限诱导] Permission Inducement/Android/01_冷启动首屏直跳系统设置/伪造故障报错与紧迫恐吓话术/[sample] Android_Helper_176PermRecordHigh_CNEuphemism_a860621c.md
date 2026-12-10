# [sample] Android Helper（firewey）176 项极度越权与中文“辅助权限”委婉诱导样本

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 / 清理大师伪装 / 透明无界面启动与加密模块加载 / 中文委婉话术漂白）
* **活跃时间与地区**：2020 年在野样本（源自 Kaspersky Securelist 披露的 `xHelper / Helper` 家族研究集群） · 面向中文及国际 Android 用户（包内内置英文及简体中文 `values-zh-rCN` 双语诱导资源） · 单包静态清单共涉 176 项权限声明（同类实测样本库最高权限数纪录）
* **涉事软件与样本**：伪装桌面名与无障碍列表服务名 `firewey`（引导页宣称品牌 `Clean Master` / 清理大师与内存加速工具） · 包名 `com.mufc.fireymn`（`targetSdkVersion=21`，体积 `2,057,931` 字节） · 签名证书 `Common Name: Android Debug, Organization: Android, Country: US` · 恶意家族 `Helper-Cleaner`（`Helper` 家族） · 无障碍服务类 `com.superman.moduleshell.cleanmaster.AccessibilityDetectService`（索引 `ModuleConstants.AccessibilityDetectService=10`、`ModuleConstants.CM="com.superman.cleanmaster"`） · 远端模块升级接口 `https://pgmd.leostat.com/leoads/api/m-p-upgrade` · 高危权限与能力命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_INSTALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS` 与 `MediaProjection`（配置 `canRetrieveWindowContent=true`、`flagRequestFilterKeyEvents`、`flagRequestEnhancedWebAccessibility`、`isAccessibilityTool=false`） · SHA-256 `a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-Cleaner_a860621ca11cd660.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明无界面冷启动与 XOR 加密模块加载

* **行为序列与强迫交互**：
  1. 受害者点击桌面应用图标 `firewey`，或系统在 `BOOT_COMPLETED` 开机广播及外部组件调用下唤醒入口 `com.mufc.fireymn.MainActivity`。
  2. 该入口在 `AndroidManifest.xml` 中声明为透明无标题主题 `@android:style/Theme.Translucent.NoTitleBar`，且开启 `excludeFromRecents="true"` 与 `exported="true"`；进入 `onCreate` 后立即调用 `finish()`，并在 `onStart` 中执行 `moveTaskToBack(true)`，不向用户展示任何可交互的清理工具主界面，也不在最近任务列表留痕。
  3. 进程随即通过 `ModuleManager` 反射分发 `cleanmaster` 模块（`ModuleConstants.CM = "com.superman.cleanmaster"`、`AccessibilityDetectService.getIndex() = 10`），在运行期对 `assets/firehelper.jar` 执行 XOR `0x37` 解密并通过 `DexClassLoader` 动态加载；框架同时保留了向 `https://pgmd.leostat.com/leoads/api/m-p-upgrade` 请求模块更新的远端下发通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：清理大师伪装与中文“辅助权限”委婉诱导弹窗

* **行为序列与强迫交互**：
  1. 解密加载的 `cleanmaster` 模块通过 `AccessibilityManager` 查询到无障碍服务尚未启用后，即刻拉起原生权限引导对话框或引导页（Dialog/Activity），以清理后台卡慢应用与垃圾文件为由，集中索要无障碍与悬浮窗权限，静态代码中未见取消或跳过退出按钮。
  2. 在简体中文资源（`res/values-zh-rCN/strings.xml`）中，攻击者刻意将敏感的系统权限名称「无障碍」委婉漂白为「开启辅助权限」（键名 `sa__permission_open_accessibility`），并配合「您的手机异常卡慢」与红色 HTML 高亮垃圾告警文案制造紧迫感。
* **真实诱骗原话 / 界面文案**：

> **【应用内原生权限引导弹窗（英文资源 `res/values/strings.xml`）】**
> * `"Please turn on permission"`（请开启权限）
> * `"Granting permissions"`（正在授予权限）
> * `"Enable Accessibility"`（开启无障碍权限）
> * `"Grant Floating Window permission"`（开启悬浮窗权限）
> * `"Floating Window"`（悬浮窗）
>
> **【简体中文资源委婉漂白与卡慢告警文案（`res/values-zh-rCN/strings.xml`）】**
> * 「开启辅助权限」
> * 「您的手机异常卡慢」
>
> **【悬浮窗与红色高亮垃圾告警文案（`res/values/strings.xml`）】**
> * `"Found a lot of junk files in the phone,<font color=#ff0606>Clean up now! </font>"`（发现手机中存在大量垃圾文件，立即清理！）
> * `"Click here to clean up the background apps"`（点击此处清理后台应用）

![阶段 2 实景（同序列系统/机制真实界面参照）：伪装安全清理工具以系统风险告警（RISKY/IN DANGER）及开启防护按钮（GRANT/ENABLE NOW）制造紧迫感并引导前往权限设置，呼应本样本以清理卡慢话术前置催权的流转形态](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：跳转系统设置与“右上角开关”分步教学说明

* **行为序列与强迫交互**：
  1. 受害者点击「开启辅助权限 / Enable Accessibility」或「Grant Floating Window permission」后，由解密后的 `cleanmaster` 模块拉起系统悬浮窗授权页（`ACTION_MANAGE_OVERLAY_PERMISSION`）及系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`）。
  2. 在系统无障碍服务列表中，服务对外显示名称为与桌面一致的 `firewey`，但其内部服务类名伪装为良性探测语义 `cleanmaster.AccessibilityDetectService`。
  3. 样本直接在系统无障碍条目说明（`android:description`，引用 `sa__detection_service_des`）的开头写入操作指引，要求用户“打开右上角的开关”，同时声称仅用于强力清理占用内存的后台应用并承诺“不会收集任何个人数据”，借此降低受害者对系统隐私警示的警惕。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`android:description` 英文原文）】**
> * `"Please turn on the button in the top-right corner. Powerful clean the background apps that use memory. Notice: We will NOT collect any personal data."`（请打开右上角的开关。强大的清理占用内存的后台应用。注意：我们不会收集任何个人数据。）
>
> **【系统无障碍列表服务说明（简体中文资源 `res/values-zh-rCN/strings.xml`）】**
> * 「打开右上角的开关。」

#### 阶段 4：获权后全局读屏、按键捕获与高危权限协同收割

* **行为序列与强迫交互**：
  1. 一旦受害者打开右上角开关，无障碍服务即通过 `res/xml/sa__detection_service_config.xml` 获得 `canRetrieveWindowContent="true"`、`flagRequestFilterKeyEvents` 与 `flagRequestEnhancedWebAccessibility` 权限，且未配置限定包名，处于全局通配监听状态。
  2. 服务通过 `RTemplateAccessibilityService` 持续接收 `typeWindowStateChanged`、`typeWindowContentChanged`、`typeViewScrolled` 与 `typeNotificationStateChanged` 事件，可实时读取任意前台应用界面节点并监听按键输入。
  3. 结合清单中申请的 `SYSTEM_ALERT_WINDOW`（悬浮窗叠加）、`MediaProjection`（屏幕录制）、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`（短信截获与发送）、`READ_CONTACTS`、`RECORD_AUDIO` 与 `REQUEST_INSTALL_PACKAGES`（配合代理组件 `RiInstallProxyActivity` / `TipInstallActivity`），解密后的加密模块可在后台执行隐私窃取、静默点击与二阶段载荷投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **透明无界面冷启动对抗**：`com.mufc.fireymn.MainActivity` 使用 `@android:style/Theme.Translucent.NoTitleBar` 与 `excludeFromRecents="true"`、`exported="true"`，启动后立即 `finish()` 并调用 `moveTaskToBack(true)`，使桌面入口不留可视化交互界面。
* **空壳服务与 XOR 加密模块化载荷**：`com.superman.moduleshell.cleanmaster.AccessibilityDetectService` 自身为空壳转发器，仅覆写 `getIndex() -> 10` 与 `getModulePackageName() -> ModuleConstants.CM`（`"com.superman.cleanmaster"`），真实 `onAccessibilityEvent` 分发至 `com.superman.module.api.template.RTemplateAccessibilityService`；核心跳转（`ACTION_ACCESSIBILITY_SETTINGS`）及拒权循环逻辑位于 XOR `0x37` 加密的 `assets/firehelper.jar` 内，运行期解密后经 `DexClassLoader` 动态加载，主 DEX 内无相关设置页跳转明文字面量。
* **无障碍配置过度授权与资源文案伪装**：`res/xml/sa__detection_service_config.xml` 声明 `canRetrieveWindowContent="true"`、`flagRequestFilterKeyEvents` 及 `flagRequestEnhancedWebAccessibility`；`res/values-zh-rCN/strings.xml` 将 `sa__permission_open_accessibility` 改写为「开启辅助权限」，并将 `sa__detection_service_des` 设为引导用户点击系统开关的教学文句与隐私保证承诺。
* **本地二进制封装特征**：APK 内含 1 个未加壳 `classes.dex`（`1,918,476` 字节），无商用加壳特征；在全包声明 176 项权限的极度越权基础上，静态字节明确命中无障碍服务、录屏、悬浮窗、使用情况统计、短信收发与通讯录读取等高敏能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unkillable xHelper and a trojan matryoshka (Kaspersky Securelist)](https://securelist.com/unkillable-xhelper-and-a-trojan-matryoshka/96487/)
* **真实下载样本**：
  * 完整 SHA-256：`a860621ca11cd660118a4127c12e91b64f3dca7caea137b2a15b39001184b203`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-Cleaner_a860621ca11cd660.apk`
