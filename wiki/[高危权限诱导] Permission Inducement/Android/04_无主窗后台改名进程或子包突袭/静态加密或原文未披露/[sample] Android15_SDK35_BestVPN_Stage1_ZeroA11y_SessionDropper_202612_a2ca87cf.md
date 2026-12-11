# [sample] Android 15（SDK 35）BestVPN 一阶段零无障碍会话投放器（PackageInstaller Session 与俄英双语催装样本）

* **攻击类型**：Android 高危权限诱导 · 两阶段受限设置绕过一阶段零无障碍会话投放器（BestVPN-SessionDropper-Stage1）
* **活跃时间与地区**：2026-12-06 捕获（来源 MalwareBazaar；属同日双阶段配对实样，应用内含俄语与英语双语催装文案）；具体受害地区统计、感染量与涉案金额原文未单独披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`BestVPN`（原始交付文件名 `bestvpn_stage2_np_ext_a2ca87cf4506.apk`，包名 `com.nexgen.hub`）
  * **恶意家族与配对样本**：`BestVPN-SessionDropper-Stage1`（配对同日捕获二阶段样本 `4fc57cbb`）
  * **SDK 与体量**：`targetSdk=35`（Android 15），APK 总大小 `996,443` 字节，内部 `classes.dex` `2,703,292` 字节，含双 ABI `libnativelib.so`
  * **权限与敏感 API**：清单实测声明 `12` 项权限（旧表记 `11` 项，实测含 `BIND_VPN_SERVICE` 与 `FOREGROUND_SERVICE_SPECIAL_USE`，未声明 `BIND_ACCESSIBILITY_SERVICE` 绑定权限，代码字符串中存在 `AccessibilityService` 类名引用）；DEX 命中 `package_installer_session`、`vpn_service_prepare`、`device_admin_lock`、`webview_js_interface`
  * **内置 URL**：仅见 Kotlin 编译期缺陷跟踪页 `hxxps://youtrack[.]jetbrains[.]com/issue/KT-67202`（非 C2 服务器）
  * **完整 SHA-256**：`a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SessionDropper-Stage1_a2ca87cf4506_a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BestVPN-SessionDropper-Stage1_a2ca87cf4506cb62.apk`

---

### 攻击链路完整还原

#### 阶段 1：极简零无障碍诱饵应用落地（规避安装期拦截）

* **行为序列与强迫交互**：
  1. 攻击者通过社交或广告渠道投递伪装为 `BestVPN`（包名 `com.nexgen.hub`）的一阶段极简投放器。
  2. 样本面向 Android 15（`targetSdk=35`）构建，仅声明 12 项权限（含 `BIND_VPN_SERVICE` 与 `FOREGROUND_SERVICE_SPECIAL_USE`）且未申请 `BIND_ACCESSIBILITY_SERVICE` 权限，仅保留桌面启动器入口（`launchers=1`），以此顺利安装落地并避开受限设置早期拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：俄英双语强制更新催促与会话安装拆盾

* **行为序列与强迫交互**：
  1. 受害者首次启动 `BestVPN` 后，应用立即弹出俄语/英语双语强制更新弹窗，声称必须完成更新才可继续使用该应用。
  2. 应用引导用户同意安装并放行系统「Install unknown apps（安装未知应用）」开关（`Allow from this source`），随后调用 `PackageInstaller$Session`（会话安装器）将同家族 30 权限隐身二阶段主体（`4fc57cbb`）写入系统，以此绕过 Android 13–15 的受限设置（Restricted Settings）保护。
* **真实诱骗原话 / 界面文案**：

> **【俄英双语强制更新弹窗文案】**
> * `"UPDATE"` / `"ОБНОВИТЬ"`（更新）
> * `"To continue using the app, you need..."`（要继续使用该应用，您需要……）
> * `"Installing..."` / `"Установка..."`（正在安装……）

![阶段 2 实景（同机制真实参照）：触发系统安装拦截后诱导用户进入未知来源设置页开启「Allow from this source」并确认安装内嵌二阶段载荷的真机 UTG 参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：二阶段高权载荷落地与无障碍/通知权限获取

* **行为序列与强迫交互**：
  1. 通过一阶段 `PackageInstaller$Session` 安装的同日配对二阶段样本（`4fc57cbb`，`targetSdk=34`，声明 30 项权限，包含无障碍服务、通知权限与 VPN 权限，且隐藏桌面图标 `launchers=0`）可在解除受限设置限制后启动。
  2. 二阶段载荷随后向受害者诱导开启无障碍与通知等高危权限（具体二阶段独立弹窗逐字文案未在本一阶段单包报告中展开）。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段 `4fc57cbb` 独立界面文案。

![阶段 3 实景（同机制真实参照）：二阶段载荷落地后以功能使用借口弹窗诱导跳转系统无障碍设置并触发完全控制授权确认框的真机 UTG 参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **双阶段配对与混淆命名对称性**：一阶段 `a2ca87cf`（`targetSdk=35`，实测 12 项权限，无 `BIND_ACCESSIBILITY_SERVICE` 声明，`launchers=1`）与同日二阶段 `4fc57cbb`（`targetSdk=34`，30 项权限，含无障碍、通知与 VPN 服务，`launchers=0`）共享完全一致的 `r_<12位随机字母>` ARSC 资源混淆键命名规则。
* **二进制与 API 实测特征**：未加壳 APK（总大小 `996,443` 字节，单一 `classes.dex` 大小 `2,703,292` 字节，包含双 ABI 原生库 `libnativelib.so`）；DEX 命中 `package_installer_session`、`vpn_service_prepare`、`device_admin_lock`、`webview_js_interface` 以及 `AccessibilityService` 类名字符串引用（清单未声明绑定权限）。
* **外联 URL 核验**：包内唯一提取出的 URL 为 `hxxps://youtrack[.]jetbrains[.]com/issue/KT-67202`（Kotlin 编译器库引用自带缺陷跟踪地址，非恶意 C2 地址）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为 MalwareBazaar 在野捕获单包实样档案，无新增外部网页报告链接；关联父级事件：`[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar
  * **SHA-256**：`a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b`
  * **本地归档路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BestVPN-SessionDropper-Stage1_a2ca87cf4506_a2ca87cf4506cb624e66e3c89574b41ce7e59c4ee103e46c6006fa148fc4da1b.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BestVPN-SessionDropper-Stage1_a2ca87cf4506cb62.apk`
