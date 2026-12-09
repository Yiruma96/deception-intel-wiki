# [sample] Android 2021-09 BRATA 巴西运营商免费流量诱饵 Vivo Internet Gratis（极简权限声明与全栈 DEX 控屏/黑屏/虚拟显示实样）

* **攻击类型**：高危权限诱导 · 仿冒运营商福利应用诱骗侧载与 Android 无障碍服务滥用（伴随屏幕亮度归零与隐藏虚拟显示盗刷）
* **活跃时间与地区**：2021-09-14 捕获 · 主要活跃于巴西并波及欧洲地区
* **涉事软件与样本**：
  * **伪装应用名**：`Vivo Internet Gratis`（冒充巴西电信运营商 Vivo 免费上网福利应用）
  * **恶意家族**：`BRATA`（`BRATA-VivoFreeNet-APK`）
  * **原始样本文件名 / 大小**：`brata.apk` / `1,108,590` bytes
  * **包名与核心组件**：`com.vivointernetgratis` · 无障碍服务 `com.vivointernetgratis.AccService`
  * **伪造签名证书信息**：`O=Google Inc.`
  * **声明权限与高危能力**：早期元数据统计声明 8 项基础权限（磁盘 Manifest 实测声明 11 项权限），明确包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；DEX 完整命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay` 及屏幕亮度归零等全栈控屏能力
  * **SHA-256**：`4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA-VivoFreeNet-APK_4c57c5eae5a1_4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA-VivoFreeNet-APK_4c57c5eae5a1bae1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：福利诱饵接触与引流

* **行为序列与强迫交互**：
  1. 攻击者以巴西大型电信运营商 Vivo 的“免费上网流量”福利弹窗作为社会工程学诱饵，面向目标用户投放恶意下载链接，伪装为名为 `Vivo Internet Gratis` 的官方优惠应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以“巴西 Vivo 免费流量”福利弹窗诱骗用户点击下载。

#### 阶段 2：诱导侧载与极简权限伪装

* **行为序列与强迫交互**：
  1. 诱导用户侧载并安装 `brata.apk`（包名 `com.vivointernetgratis`，体积 1.10 MB）。
  2. 样本在 `AndroidManifest.xml` 中刻意控制权限数量（仅声明 8 项基础权限 / 磁盘实测 Manifest 共 11 项权限），同时伪造 `O=Google Inc.` 证书主体，以此降低用户及部分常规安装检查对权限膨胀的戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内交互与无障碍及录屏权限授权

* **行为序列与强迫交互**：
  1. 应用运行后，以系统风险告警、设备安全或性能优化话术制造紧迫感，并采用分步图文教学引导用户前往系统设置，为 `com.vivointernetgratis.AccService` 开启无障碍服务权限。
  2. 在获取无障碍服务控制权后，样本触发 `MediaProjection` 屏幕录制授权请求，并利用无障碍节点识别与自动点击能力自动确认系统录屏授权弹窗，同时持有 `SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS` 权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用内以系统风险告警或性能优化话术制造紧迫感，引导用户前往系统设置开启无障碍服务以完成“福利激活”或安全校验。

![阶段 3 实景（参考实景 · 同行为序列机制参照）：同序列以系统安全扫描告警页诱导前往开启高危权限的 8 步真机 UTG 流转参照（非本样本自身界面，画面为 DR.SECURITY 扫描告警页 RISKY/IN DANGER 及 ENABLE NOW 跳转无障碍流程）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 4：黑屏掩护、虚拟显示与网银静默盗刷

* **行为序列与强迫交互**：
  1. 样本调用 `screen_brightness_zero` 能力将设备屏幕亮度强制压至零，以黑屏假象掩护后台操作。
  2. 通过 `createVirtualDisplay` 建立隐藏虚拟显示屏，结合 `a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture` 与 `webview_js_interface` 等能力，在后台静默捕获网银界面、读取敏感信息并完成转账盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简清单与全栈能力反差**：样本为未加壳标准 APK，仅含 1 个 DEX（`1,086,928` 字节，无商用加壳特征）。`AndroidManifest.xml` 仅声明少量基础权限（早期特征统计 8 项，实测 Manifest 共 11 项），却在 DEX 中完整集齐控屏与金融盗刷所需的全部 8 项高危能力原语。
* **无障碍与签名伪装**：
  * 无障碍服务组件类名：`com.vivointernetgratis.AccService`（声明 `BIND_ACCESSIBILITY_SERVICE`）。
  * 签名证书主体伪造：`O=Google Inc.`。
* **关键权限与 DEX 行为原语命中清单**：
  * Manifest 高敏权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
  * DEX 静态命中能力与 API：`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`virtual_display`、`webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原存档未关联外部网页报告 URL（本档案依据本地捕获实样静态逆向与运行行为归档整理）。
* **真实下载样本**：
  * MalwareBazaar 来源池（`live_malwarebazaar`）｜SHA-256：`4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8`
  * 本地样本总库原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA-VivoFreeNet-APK_4c57c5eae5a1_4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA-VivoFreeNet-APK_4c57c5eae5a1bae1.apk`
  * 本地语料库索引：`C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c57c5eae5a1bae1/4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.apk`
