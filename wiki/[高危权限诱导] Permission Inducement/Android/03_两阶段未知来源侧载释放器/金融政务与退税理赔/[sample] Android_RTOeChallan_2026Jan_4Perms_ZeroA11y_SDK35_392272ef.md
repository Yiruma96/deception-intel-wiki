# [sample] Android 2026 印度交通罚单 RTO eChallan 极简 4 权限免无障碍投放器实样（SHA-256: 392272ef）

* **攻击类型**：高危权限诱导 · 冒充印度交通违章罚单查询（RTO eChallan）并伪造应用更新弹窗、基于极简 4 权限且零无障碍声明（`a11y=0`）绕过 Android 15 受限设置的两阶段安装包投放器实样
* **活跃时间与地区**：首次捕获日期 `2026-01-03`（来源：`MalwareBazaar_Live_2026`）；面向印度交通罚单（RTO eChallan）场景投放，单个在野样本档案未披露独立发案数、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用名与交付文件名**：桌面显示名 `RTO eChallan`（原始交付文件名 `RTO CHALLAN ONLINE CHECK 07.apk`，样本大小 `5,060,723` 字节）
  * **包名与恶意家族**：`com.eksctm.android`（`targetSdk=35`，适配 Android 15）；归类家族 `RTO-eChallan-Dropper`
  * **签名证书**：原分析档案记载为伪造 `O=Google` 自签证书（`Common Name: Android, Organizational Unit: Android, Organization: Google, Locality: Mountain View, State/Province: California, Country: US`）；容器内存在 `META-INF/CERT.RSA`
  * **权限与 DEX 能力原语**：原分析档案记载 Manifest 仅申请 `4` 项权限（核心为 `REQUEST_INSTALL_PACKAGES`，`a11y=0`、`admin=0`、`vpn=1`），DEX 命中 `a11y_find_by_text`、`package_installer_session`、`vpn_service_prepare`（因样本采用非标准 ZIP 压缩方式，常规自动化静态解压工具会在首处非常规压缩条目提前中止）
  * **样本 SHA-256**：`392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d`（原始加密归档 ZIP SHA-256：`5612982ee2330293fa809e0659db7a20a01c61c20dea239376927de340b12e8b`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/RTO-eChallan-Dropper_392272ef515d_392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/RTO-eChallan-Dropper_392272ef515d2f60.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：交通违章罚单查询诱饵传播与极简权限侧载

* **行为序列与强迫交互**：
  1. 攻击者以印度地区高频使用的交通违章罚单查询（RTO eChallan）为诱饵，通过 WhatsApp 或短信发送紧迫通知并附带名为 `RTO CHALLAN ONLINE CHECK 07.apk` 的安装包，诱导受害者侧载安装。
  2. 一阶段投放器刻意将 `targetSdk` 设为 `35`（Android 15）并将 Manifest 权限数量压缩至仅 `4` 项，同时完全不声明无障碍服务（`a11y=0`）与设备管理器（`admin=0`），以此规避安装阶段的常规高危权限告警与 Android 受限设置对无障碍权限的前置锁定。
* **真实诱骗原话 / 界面文案**：

> **【原始投放文件名与政务伪装应用名】**
> * `RTO CHALLAN ONLINE CHECK 07.apk` / `RTO eChallan`（“RTO 电子交通罚单在线查询”）

#### 阶段 2：端内弹出「版本更新」强制安装诱导框

* **行为序列与强迫交互**：
  1. 用户打开伪装应用后，应用在深色背景下直接弹出仿冒官方更新的卡片式对话框，声称“新版本 `Version 3.1.5` 已准备就绪”，诱导用户点击底部的紫色 `"Install"` 按钮触发二阶段载荷安装流程。
* **真实诱骗原话 / 界面文案**：

> **【本样本运行期假更新对话框逐字原话】**
> * `"New Update Available"`（“有新版本可用”）
> * `"Version 3.1.5"`（“版本 3.1.5”）
> * `"A new version of the app is ready. Download the update to enjoy improved performance and bug fixes."`（“应用新版本已准备就绪。下载此更新以获得性能提升与漏洞修复。”——操作按钮为 `"Install"`）

![阶段 2 实景（本机实拍）：RTO eChallan 运行期弹出“New Update Available / Version 3.1.5”假更新诱导框，底部设有紫色“Install”按钮](../../../../assets/samples/android/392272ef515d_emu_step1.png)

#### 阶段 3：触发 `REQUEST_INSTALL_PACKAGES` 并诱导放行「允许安装未知应用」

* **行为序列与强迫交互**：
  1. 用户点击 `"Install"` 后，投放器调用 `REQUEST_INSTALL_PACKAGES` 权限与 `PackageInstaller$Session` 会话安装接口，首次释放时由系统拦截并弹出「不允许安装未知应用」提示。
  2. 界面引导用户点击 `"Settings"` 进入系统「安装未知应用（Install unknown apps）」页面，手动开启 `"Allow from this source"`（允许来自此来源）开关，从而由用户亲手拆除未知来源限制并完成二阶段 APK 的安装确认。
* **真实诱骗原话 / 界面文案**：

> **【同序列系统「允许安装未知应用」拆盾确认页参照文案】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（“为了您的安全，您的手机不允许安装来自此来源的未知应用。”——系统拦截弹窗，含 `"Cancel"` / `"Settings"`）
> * `"Allow from this source"`（“允许来自此来源”——系统开关页面）
> * `"Do you want to install this application?"`（“是否安装此应用？”——二阶段包安装确认框，含 `"Cancel"` / `"Install"`）

![阶段 3 实景（同序列「允许安装未知应用」拆盾与安装流转参照）：展示投放器诱导跳转系统设置开启“Allow from this source”开关并弹出二阶段安装确认框的完整序列](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：静默投放二阶段银行木马与 VPN 流量控制

* **行为序列与强迫交互**：
  1. 二阶段载荷通过 `PackageInstaller$Session` 会话完成投放与安装，绕过 Android 15 针对一阶段侧载包的受限设置约束。
  2. 样本内同步检测到 `vpn_service_prepare`（`VpnService`）与 `a11y_find_by_text` 等高危原语，配合二阶段核心银行木马实施流量代理劫持与金融凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段释放后银行木马的具体钓鱼或覆盖文案。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 容器非标准压缩对抗**：
  * 落盘 APK 实体大小 `5,060,723` 字节，包含 `896` 个 ZIP 条目、`1` 个 `classes.dex` 及 `META-INF/CERT.RSA`。
  * 样本采用**非标准 ZIP 压缩方法**进行容器级对抗，导致常规通用 ZIP/APK 静态解析器在首个不支持的压缩条目处提前中止，无法直接完整导出 Manifest 与证书正文（属典型恶意包装逃逸手法）。
* **极简权限与假证书特征（源自原样本档案静态元数据）**：
  * `targetSdk=35`，包名 `com.eksctm.android`，仅声明 `4` 项权限（核心为 `REQUEST_INSTALL_PACKAGES`），实现无障碍零声明（`a11y=0`）下的高危载荷投递。
  * 签名主体伪造 Google 组织字段（`Organization: Google, Locality: Mountain View, State/Province: California, Country: US`），DEX 检出 `a11y_find_by_text`、`package_installer_session` 与 `vpn_service_prepare`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于在野实样的独立逆向剖析档案，未附带新增外部网页报告；关联主事件档案见 `[[[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马]]`。
* **真实下载样本**：
  * **样本来源**：`MalwareBazaar_Live_2026`（原始交付文件名 `RTO CHALLAN ONLINE CHECK 07.apk`，首次捕获 `2026-01-03`）
  * **APK SHA-256**：`392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d`
  * **归档 ZIP SHA-256**：`5612982ee2330293fa809e0659db7a20a01c61c20dea239376927de340b12e8b`
  * **本地样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/RTO-eChallan-Dropper_392272ef515d_392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip`
  * **本地样本总库载荷路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/RTO-eChallan-Dropper_392272ef515d2f60.apk`
