# [sample] Android 2026 Veltrix 假冒 Google Meet 极简权限安全补丁投放器（AOSP 密钥 + VPN 与无障碍实样）

* **攻击类型**：高危权限诱导 · 假冒视频会议软件安全补丁诱导与极简权限投放器（Fake Critical Patch Dropper / VPN & Accessibility）
* **活跃时间与地区**：2026-12-03 首次捕获 · 地区未披露（面向英语使用环境用户）
* **涉事软件与样本**：
  * 伪装应用名称：`Google meet`（原始捕获文件名：`google_play_dropper_dppwda.apk`）
  * 应用包名与目标版本：`dppwda.fgchtzv`（Target SDK `34`）
  * 签名证书：泄露的 AOSP 公开测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
  * 恶意家族：`Veltrix`
  * 样本文件规格：体积 `10,473,317` 字节，`badpack=False`，DEX 总体积 `24,616` 字节，APK 内无 HTML 资产、静态 URL 列表为空
  * 高危权限与组件：旧版标题曾误记为「零无障碍 / 9 权限」，本地字节实测 Manifest 共声明 10 项权限，明文命中 `AccessibilityService`、`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES` 及 `USE_EXACT_ALARM`
  * 样本 SHA-256：`185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_185696bf7ab9_185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_185696bf7ab9be68.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装 Google Meet 投放包安装

* **行为序列与强迫交互**：
  1. 攻击者以视频会议工具 `Google meet` 为名分发恶意安装器 `google_play_dropper_dppwda.apk`，使用无意义随机包名 `dppwda.fgchtzv` 规避常规官方包名校验，并以泄露的 AOSP 测试密钥完成签名。
  2. 安装包采用极简 10 权限清单配置，不打包额外 HTML 资产，将诱导界面与投放逻辑直接内嵌于 `24,616` 字节的紧凑 DEX 中。
* **真实诱骗原话 / 界面文案**：原文未披露包外引流话术。

#### 阶段 2：端内展示高仿 Google Play「Update Available」漏洞补丁恐吓页

* **行为序列与强迫交互**：
  1. 启动应用后，页面直接渲染出白底高仿更新界面，显示 `Update Available`、`Google meet` 图标以及 `Everyone • 9.9 MB` 体积信息。
  2. 更新说明区标注 `Last updated Jun 23, 2026`，使用「Bug fixes and performance improvements.」与「Critical security vulnerability patch.」制造紧急漏洞修复恐吓，并在下方放置 `MORE INFO` 与蓝色 `UPDATE` 按钮及 `4.7` 分（`3.12M reviews`）高分评价诱导点击升级。
* **真实诱骗原话 / 界面文案**：

> **【模拟器实采伪装更新页英文原话】**
> * `"Update Available"`（有可用更新）
> * `"To use this app, download the latest version."`（要使用此应用，请下载最新版本。）
> * `"Google meet"` / `"Everyone • 9.9 MB"`
> * `"What's new"` / `"Last updated Jun 23, 2026"`
> * `"We're always making changes and improvements to this app. To make sure you don't miss a thing, just keep your Updates turned on."`（我们一直在改进和完善此应用。为确保不错过任何内容，请保持自动更新开启。）
> * `"• Bug fixes and performance improvements."`（• 错误修复与性能改进。）
> * `"• Critical security vulnerability patch."`（• 严重安全漏洞补丁。）
> * `"MORE INFO"` / `"UPDATE"`（更多信息 / 更新）

![阶段 2 实景（本机实拍 · 模拟器动态运行首屏）：Veltrix 假冒 Google meet 显示「Update Available」页面，以 Critical security vulnerability patch 安全漏洞补丁文案和 4.7 评分诱导点击 UPDATE](../../../../assets/samples/android/185696bf7ab9_emu_step1.png)

#### 阶段 3：诱导放行未知来源安装权限与本地 VPN / 无障碍通道

* **行为序列与强迫交互**：
  1. 用户点击 `UPDATE` 后，投放器利用 `REQUEST_INSTALL_PACKAGES` 触发系统「Install unknown apps（安装未知应用）」拦截页，引导用户在系统设置中开启「Allow from this source（允许来自此来源的应用）」，随后确认安装二阶段恶意应用。
  2. 同时应用声明了 `BIND_VPN_SERVICE` 与 `AccessibilityService`，可在释放二阶段载荷的同时请求建立本地 `VpnService` 通道，并配合 `QUERY_ALL_PACKAGES` 与 `USE_EXACT_ALARM` 探测已装应用及维持定时唤醒。
* **真实诱骗原话 / 界面文案**：

> **【系统未知来源安装授权界面参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，不允许您的手机安装来自此来源的未知应用。）
> * `"Allow from this source"`（允许来自此来源）
> * `"Do you want to install this application?"`（要安装此应用吗？）

![阶段 3 实景（同序列系统机制参照）：Android 系统「安装未知应用」权限拦截、开启「Allow from this source」开关及二阶段 APK 安装确认流程参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：二阶段载荷释放与后续控制

* **行为序列与强迫交互**：
  1. 用户授权未知来源安装并完成二阶段安装后，恶意家族 `Veltrix` 即可进一步依托本地 `VpnService` 流量通道或无障碍服务权限展开流量阻断、凭据窃取及持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段载荷落地后的交互文案。

---

### 真实样本静态逆向与代码对抗特征

* **紧凑 DEX 与极简 10 权限清单**：
  * 全包静态 DEX 仅 `24,616` 字节，APK 内不包含 `html_assets`，静态 URL 列表为空，诱导界面逻辑直接通过原生/紧凑 DEX 渲染。
  * Manifest 仅声明 10 项权限，但精准集中了 `AccessibilityService`、`BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES` 与 `USE_EXACT_ALARM` 等高危能力。
* **身份背离与泄露测试签名**：
  * 宣称身份为 `Google meet`，包名却为随机字符串 `dppwda.fgchtzv`，签名证书为公开泄露的 AOSP 测试密钥（`CN=Android, OU=Android, O=Android, Email=android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地落盘实样字节取证与模拟器动态采集生成）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar_Live`（`Veltrix`）
  * 完整 SHA-256：`185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Veltrix_185696bf7ab9_185696bf7ab9be689da3377cf43f749fa924228e81f08fcd7b3c534a87ffc5fa.zip`（归档密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Veltrix_185696bf7ab9be68.apk`
