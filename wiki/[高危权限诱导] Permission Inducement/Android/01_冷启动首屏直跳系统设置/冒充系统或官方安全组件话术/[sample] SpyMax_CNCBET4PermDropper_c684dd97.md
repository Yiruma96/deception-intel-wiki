# [sample] SpyMax 冒充线上博彩平台 CNCBET 的极简权限 Session 释放器样本剖析（c684dd97）

* **攻击类型**：高危权限诱导（Android 一阶段极简权限释放器 · 假更新加载页诱导放行未知来源安装会话投放二阶段远控）
* **活跃时间与地区**：2025–2026 年归档（界面底部版权标注 `© 2023 CNCBET. All rights reserved.`） · 冒充线上博彩平台 `CNCBET`（`cnc.bet`） · 关联母事件：[SpyMax 衍生木马 Craxs RAT 伪装东南亚电商与反诈及交友应用分步指引诱导开启无障碍远控](<./[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md>)
* **涉事软件与样本**：伪装应用名 `CNCBET`（界面标识 `CNC cnc.bet`） · 包名 `com.appd.instll.load` · 恶意家族 `SpyMax`（`SpyNote / SpyMax`） · `minSdk=21` / `targetSdk=29` · 通用伪造签名证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` · Manifest 极简权限（含 `ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`，未在 Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`） · SHA-256 `c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c684dd975ab9_c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c684dd975ab9900f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒博彩应用更新加载界面接触与拖延诱导

* **行为序列与强迫交互**：
  1. 攻击者面向线上博彩与灰产客群分发包名为 `com.appd.instll.load`（包名直白反映安装加载器意图）、桌面显示名为 `CNCBET` 的一阶段释放器 APK。
  2. 真机运行首屏呈现全黑背景，中央展示绿底黄字 `CNC` 与 `cnc.bet` 图标，下方配合青色文字提示与横向加载进度条，底部印有伪造版权声明 `© 2023 CNCBET. All rights reserved.`，假借正在下载平台更新包诱导用户等待并配合后续安装操作。
* **真实诱骗原话 / 界面文案**：

> **【假冒博彩应用加载页文案（本机实拍真机画面提取）】**
> * `"Downloading updates , please wait"`（中心加载提示文案：「正在下载更新，请稍候」）
> * `"© 2023 CNCBET. All rights reserved."`（底部伪造版权声明：「© 2023 CNCBET. 保留所有权利。」）

![阶段 1 实景（本机实拍）：CNCBET（c684dd975ab9）假冒博彩平台更新加载页，显示 CNC cnc.bet 图标、Downloading updates , please wait 进度条及版权信息](../../../../assets/samples/android/c684dd975ab9_emu_step1.png)

#### 阶段 2：极简权限外壳触发安装会话并诱导放行未知来源安装

* **行为序列与强迫交互**：
  1. 一阶段安装包在 `AndroidManifest.xml` 中刻意压减权限申报规模（仅声明位置、存储与 `REQUEST_INSTALL_PACKAGES` / `REQUEST_DELETE_PACKAGES` 等基础与安装管理权限，不申报 `BIND_ACCESSIBILITY_SERVICE`），借极简权限轮廓降低静态查杀敏感度。
  2. 在假更新加载后，应用通过 `PackageInstaller.Session` 发起内嵌二阶段载荷安装，触发系统未知来源拦截弹窗与 `Install unknown apps` 设置页（需用户手动打开 `Allow from this source` 开关），随后在系统确认框中诱导点击 `Install` 完成二阶段载荷落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内附加话术（安装阻断与开关确认界面由 Android 系统 `PackageInstaller` 与 `Settings` 原生呈现）。

![阶段 2 实景（本机实拍机制参照）：同属两阶段释放器的 Android 系统未知来源安装授权（Allow from this source）与确认安装流转参照（画面样本为 545fb5d571ca Chrome 投放器）](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：二阶段载荷承接无障碍劫持与屏显/锁屏凭据窃取能力

* **行为序列与强迫交互**：
  1. 尽管该一阶段外壳未在 Manifest 中注册无障碍服务，但其 DEX 字节码中已明文携带 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`type_accessibility_overlay` 与 `package_installer_session` 等敏感 API 引用，用于衔接二阶段 SpyMax 远控组件的覆盖层钓鱼、无障碍自动点击与锁屏凭据监听。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与签名特征**：约 `6.9 MB` 单 `classes.dex` 未加壳标准 APK（无 `.so` 库与内置 HTML 资产），`minSdk=21` / `targetSdk=29`；签名采用通用伪造调试证书 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun`。
* **Manifest 极简权限与 DEX 敏感 API**：
  * Manifest 声明极简权限集：`ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`（无 `BIND_ACCESSIBILITY_SERVICE`）。
  * DEX 字符串与 API 命中：`package_installer_session`、`a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`type_accessibility_overlay`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`，并包含静态地图 URL（`maps[.]googleapis[.]com`、`static-maps[.]yandex[.]ru`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **关联事件档案**：
  * [SpyMax 衍生木马 Craxs RAT 伪装东南亚电商与反诈及交友应用分步指引诱导开启无障碍远控](<./[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md>)
* **真实下载样本**：
  * SHA-256：`c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c684dd975ab9_c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c684dd975ab9900f.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c684dd975ab9900f\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip`（密码 `infected`）
