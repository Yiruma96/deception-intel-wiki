# [sample] 南亚 DoNot（APT-C-35）盗用 WhatsApp 创始人证书签发 Google Play Services 静默键录木马实样（920f18c5）

* **攻击类型**：APT 定向间谍攻击 · Android 系统品牌冒充（`Google Play Services`）、静默自隐身与无障碍服务跨应用键盘记录
* **活跃时间与地区**：2018 年 · 南亚地区（DoNot Team / APT-C-35 定向情报行动；由 360 威胁情报中心在《Analysis of DoNot Android Sample》中披露）
* **涉事软件与样本**：
  * **伪装应用名 / 桌面显示名 / 无障碍服务展示名**：`Google Play Services`（快捷方式卸载广播硬编码名称 `ServiceUpdate`）
  * **包名与组件**：`com.system.android.updateleica`（冷启动入口 `com.system.android.updateleica.MainActivity`、后台主控服务 `com.system.android.updateleica.ten.ten`、无障碍服务 `com.system.android.updateleica.nine.ninere`；`targetSdkVersion: 22`，体积 `1,296,213` 字节）
  * **伪造签名证书**：`Common Name: Brian Acton, Organizational Unit: WhatsApp Inc., Organization: Engineering, Locality: US, State/Province: California, Country: 95050`（罕见盗用 WhatsApp 联合创始人 Brian Acton 名义签发）
  * **恶意家族**：`DoNot Team`（`APT-C-35`）
  * **静态外联 URL**：`https://www.geoip-db.com/json`
  * **高危权限（共 22 项）**：含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **APK SHA-256**：`920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c`
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_920f18c5ffb59856.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造证书打包与外部投递落地

* **行为序列与强迫交互**：
  1. 攻击者构建 22 权限的恶意 APK（`com.system.android.updateleica`），将桌面显示名、无障碍服务 `android:label` 与系统说明 `android:description` 全部设为 `Google Play Services`，并采用盗用 WhatsApp 联合创始人 `Brian Acton`（`WhatsApp Inc.` / `Engineering` / `California`）名义生成的自签证书签名。
  2. 静态逆向确认该 APK 内不含任何远程下载页、应用内跳转设置代码或 `WebView` 引导资源（`assets` 目录为空），初始投递与安装前段的诱导步骤完全发生在应用外部（如定向鱼叉投递与社工话术）。
* **真实诱骗原话 / 界面文案**：原文与本地实样均未披露本阶段应用外投递话术。

#### 阶段 2：冷启动无界面拉起服务与退出隐身

* **行为序列与强迫交互**：
  1. 受害者点击桌面 `Google Play Services` 图标后，冷启动入口 `com.system.android.updateleica.MainActivity.onCreate(Bundle)` 不调用 `setContentView`，不加载任何布局、对话框或网页，仅静默执行 `startService(new Intent(this, ten.class))`。
  2. 后台主控服务 `ten.onStartCommand` 初始化数据库、`SharedPreferences`、闹钟调度及 `One`、`two`、`three`、`four`、`five`、`six`、`nine`、`eleven`、`thirteen`、`zero` 等多个数据采集模块。
  3. 在 `MainActivity` 触发 `onPause`、`onBackPressed` 或 `onDestroy` 时，立即调用 `MainActivity.removeShortcut()`，通过 `setComponentEnabledSetting(component, COMPONENT_ENABLED_STATE_DISABLED=2, DONT_KILL_APP=1)` 禁用自身 Launcher 组件，并发送 `com.android.launcher.action.UNINSTALL_SHORTCUT` 广播移除名为 `ServiceUpdate` 的桌面快捷方式，令应用在用户退出或返回后迅速从桌面消失。
* **真实诱骗原话 / 界面文案**：本阶段主界面为空白无 UI 展示，仅快捷方式卸载广播中硬编码目标名称 `"ServiceUpdate"`（对应桌面快捷方式标识）。

#### 阶段 3：系统无障碍列表品牌冒充与被动等待授权

* **行为序列与强迫交互**：
  1. 与 DoNot 家族另一分支“单按钮强弹窗直跳设置页”不同，本样本 DEX 中不存在 `android.settings.ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转逻辑（虽存在 `nine.isAccessibilitySettingsOn()` 读取 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` 并比对 `包名/ninere`，但全 DEX 无任何调用点）。
  2. 样本将无障碍服务 `com.system.android.updateleica.nine.ninere` 的服务名称与说明文字统一伪装成系统核心组件 `Google Play Services`，且不含任何实际功能描述，被动等待受害者在外部社工引导或误认下进入系统无障碍设置页手动打开开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称与说明（`AndroidManifest.xml` / `res/xml/accessibility.xml`）】**
> * `"Google Play Services"`（无障碍服务 `android:label` 与 `android:description` 均直接复用 `@string/app_name`，借系统组件名降低用户戒备，无任何功能说明）

#### 阶段 4：跨应用实时输入窃听与多维隐私采集

* **行为序列与强迫交互**：
  1. 无障碍服务 `ninere` 声明 `canRetrieveWindowContent="true"`，未限定监听 `packageNames`（全局通配），监听 `typeViewClicked | typeViewFocused | typeViewTextChanged | typeWindowStateChanged`（`notificationTimeout=100`）。
  2. 当用户在任意应用（短信、聊天、搜索等）输入文本触发 `TYPE_VIEW_TEXT_CHANGED`（`eventType == 16`）且后台开关 `ten.fg.klog.wm` 为真时，`ninere.onAccessibilityEvent()` 将 `event.getText()` 按时间序列累积至 `ninelo`，并启动 `keyclass` 线程进行外传。
  3. 同时，配合已授予的短信、通话记录、通讯录、麦克风录音与系统设置修改等 22 项权限，以及硬编码的地理定位接口 `https://www.geoip-db.com/json`，在无桌面图标状态下长期后台驻留实施全量窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的界面文案（服务获权后全程静默运行，仅在 `logcat` 输出 `"***ACCESSIBILITY IS ENABLED*** -----------------"`、`"-------------- > accessibilityService :: "`、`"***ACCESSIBILITY IS DISABLED***"`、`"Nine Text"`、`"keyoff"` 等内部日志标识）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构与数字类名混淆**：
  * APK 内含 1 个未加壳 `classes.dex`（`2,175,744` 字节），逻辑静态全明文可读；内部包与类大量采用英文数字命名（`zero`、`One`、`two`、`three`、`four`、`five`、`six`、`nine`、`ninere`、`ten`、`eleven`、`thirteen`）进行轻度结构混淆。
  * 虽在 `MainActivity` 中声明了 `WebView wev`、`TextView loadingt` 与 `CustomWebViewClient`，但 `onCreate` 中从未初始化布局或加载 URL，表现为“零界面被动埋伏型”变体。
* **无障碍配置与三方身份错配（`res/xml/accessibility.xml` & `res/values/strings.xml`）**：
  * `res/values/strings.xml` 定义 `app_name` 为 `Google Play Services`，被应用桌面名（`application android:label`）、无障碍服务名（`service android:label`）以及无障碍说明（`android:description`）三处共同复用，与实际包名 `com.system.android.updateleica` 完全不符。
  * 无障碍能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局无包名过滤。
* **关键代码锚点与反移除逻辑**：
  * `com.system.android.updateleica.MainActivity#onCreate`：直接拉起 `ten` 服务并保持无界面。
  * `com.system.android.updateleica.MainActivity#removeShortcut`：在 `onPause`/`onBackPressed`/`onDestroy` 中调用 `setComponentEnabledSetting(..., 2, 1)` 禁用 Launcher 入口，并广播 `com.android.launcher.action.UNINSTALL_SHORTCUT`（名称 `ServiceUpdate`）隐藏图标，增加受害者发现与撤权难度。
  * `com.system.android.updateleica.nine.nine#isAccessibilitySettingsOn`：未接线的遗留状态检测函数，仅读取 `Settings.Secure` 无障碍配置字段。
  * `com.system.android.updateleica.nine.ninere#onAccessibilityEvent`：按键文本聚合与 `keyclass` 线程外传入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 威胁情报中心：Analysis of DoNot Android Sample](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)
* **真实下载样本**：
  * 样本 SHA-256：`920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_920f18c5ffb59856.apk`
  * 本地样本库与静态审计目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__920f18c5ff.apk`（关联静态审计：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__920f18c5ff/静态审计报告.md)）
