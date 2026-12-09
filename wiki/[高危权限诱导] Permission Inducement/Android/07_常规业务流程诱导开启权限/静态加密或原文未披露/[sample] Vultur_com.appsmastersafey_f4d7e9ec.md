# [sample] Vultur 伪装 Protection Guard 无障碍与设备管理器抗卸载木马样本剖析（com.appsmastersafey / f4d7e9ec）

* **攻击类型**：高危权限诱导 · 假冒安全防护应用诱导开启 Android 无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`BIND_DEVICE_ADMIN`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）及屏幕录制（`MediaProjection`）
* **活跃时间与地区**：MalwareBazaar 首次捕获于 2025-04-22 09:59:02 · 样本含中英文双语及银行/PIN 校验关键词（`accessibility`、`服务`、`update`、`更新`、`password`、`pin`、`install`、`overlay`、`security`、`verify`、`bank`），具体活跃地区与感染规模未在单包档案中披露
* **涉事软件与样本**：恶意家族 `Vultur` · 伪装应用名 `Protection Guard` · 包名 `com.appsmastersafey` · 原始样本文件名 `8e83d178c1a3b9da0c71c613e2c77647.apk`（体积 `2,191,141` 字节，标签 `Android, Apk, Trojan, Vultur`，`minSdk=26` / `targetSdk=28`） · 关键组件 `AcService`、`VncService`、`ScreenRecordService`、`AccessibilityRequestActivity`、`SetupProfileActivity`、`UnlockScreenCaptureActivity` · 提取外联模板 `https://%s/%s/%s`、`https://plus.google.com/` · 关联母事件 `Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马` · SHA-256 `f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_f4d7e9ec4eda_f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_f4d7e9ec4eda034c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装「Protection Guard」安全扫描诱导启动授权流

* **行为序列与强迫交互**：
  1. 恶意安装包以安全工具 `Protection Guard`（`com.appsmastersafey`）名义在设备端运行，通过伪造安全防护/系统检查语境引导用户授予敏感访问权限。
  2. 应用内预设 `AwesomeDialogActivity` 与 `WebViewActivity` / `WebViewService`，可加载自定义对话框与 WebView 引导页推动交互流转。
* **真实诱骗原话 / 界面文案**：原文未披露本样本具体前置弹窗的逐字文本；静态提取到诱骗语义关键词集合：`accessibility`、`服务`、`update`、`更新`、`password`、`pin`、`install`、`overlay`、`security`、`verify`、`bank`。

![阶段 1 实景（本机实拍参照 · 同序列安全扫描告警诱导流转）：伪装安全软件扫描告警页显示系统风险提示，通过 GRANT / ENABLE NOW 按钮推动用户前往开启高危防护权限](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：多权限连环索取（无障碍、设备管理器、存储与录音）

* **行为序列与强迫交互**：
  1. 样本拆分为多个专职引导 Activity 依次索取权限：通过 `AccessibilityRequestActivity` 与 `AccessibilityRequestService` 请求无障碍服务（`AcService` / `BIND_ACCESSIBILITY_SERVICE`）。
  2. 通过 `RequestStorageAccessActivity`、`RequestAudioPermissionsActivity` 与 `UnlockScreenCaptureActivity` 依次请求存储访问、麦克风录音（`RECORD_AUDIO`）与屏幕捕获授权（`MediaProjection`）。
  3. 同步调用 `SetupProfileActivity`、`EnableProfileActivity` 与 `ProvisioningSuccessActivity` 请求设备管理器与配置管理能力（`BIND_DEVICE_ADMIN`），加固驻留并阻碍用户卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段各授权引导页的逐字原话。

#### 阶段 3：VNC 远控控屏、悬浮窗覆盖与防排查退场

* **行为序列与强迫交互**：
  1. 获权后后台启动 `com.appsmastersafey.lib.VncService`、`com.appsmastersafey.lib.AcService` 与 `com.appsmastersafey.usc.services.ScreenRecordService`，借助 `MediaProjection` 和 `createVirtualDisplay` 实时回传屏幕画面并实施远程点击操作。
  2. 利用 `SYSTEM_ALERT_WINDOW`（`TYPE_APPLICATION_OVERLAY`）在银行或验证页面上方叠加覆盖层截取密码与 PIN，并内置 `CloseAppDialogActivity` 与 `ScpActivity` 处理关闭遮蔽或防排查退场交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层或退场弹窗逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **包体与结构特征**：未加壳标准 APK，体积 `2,191,141` 字节，含 **1 个未加壳 DEX 文件**（`1,769,288` 字节），未检出商用加壳特征；原生支持 `minSdk=26` / `targetSdk=28`，无 Flutter（`libapp.so=False`）、UniApp 或内置静态 WebView 资产。
* **Manifest 权限与敏感 API 命中**：
  * 本地磁盘清单静态解析声明 **20 项权限**（早期旧版摘要提取出核心高危风险面为 18 项权限子集），包含 `android.permission.FOREGROUND_SERVICE`、`android.permission.RECORD_AUDIO`、`android.permission.SYSTEM_ALERT_WINDOW`。
  * 静态字节命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`TYPE_APPLICATION_OVERLAY`、`createVirtualDisplay`。
* **核心组件拓扑**：
  * **Activities**：`com.appsmastersafey.lib.ScpActivity`、`com.appsmastersafey.dpm.SetupProfileActivity`、`com.appsmastersafey.bot.CloseAppDialogActivity`、`com.appsmastersafey.dpm.ProvisioningSuccessActivity`、`com.appsmastersafey.bot.WebViewActivity`、`com.appsmastersafey.dpm.EnableProfileActivity`、`com.appsmastersafey.bot.AwesomeDialogActivity`、`com.appsmastersafey.usc.UnlockScreenCaptureActivity`、`com.appsmastersafey.bot.RequestAudioPermissionsActivity`、`com.appsmastersafey.bot.RequestStorageAccessActivity`、`com.appsmastersafey.bot.AccessibilityRequestActivity`、`com.google.android.gms.common.api.GoogleApiActivity`。
  * **Services**：`com.appsmastersafey.bot.WebViewService`、`com.appsmastersafey.bot.AccessibilityRequestService`、`com.appsmastersafey.lib.VncService`、`com.appsmastersafey.lib.AcService`、`com.appsmastersafey.usc.services.ScreenRecordService`，以及 Google/AndroidX WorkManager 后台调度服务。
* **外联 URL 模板**：静态字符串提取到格式化端点模板 `https://%s/%s/%s` 与常规链接 `https://plus.google.com/`（未注册单独的无障碍 XML 配置文件）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2）](https://bazaar.abuse.ch/sample/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2/)
  * 样本静态提取 URL 字符串保留：[https://%s/%s/%s](https://%s/%s/%s)、[https://plus.google.com](https://plus.google.com)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2/`
  * SHA-256：`f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_f4d7e9ec4eda_f4d7e9ec4eda034c29b8d73d479084658858f56e67909c2ffedf9223d7ca9bd2.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_f4d7e9ec4eda034c.apk`
