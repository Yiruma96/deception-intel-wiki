# [sample] Android 13 实用工具伪装样本「WiFi QrCode Password scanner」（`c2d2a636`）零无障碍相机授权引导与动态加载能力剖析

* **攻击类型**：高危权限诱导 · Android 13（`targetSdk=33`）伪装 Wi-Fi 二维码密码扫描实用工具、零无障碍权限配置规避受限设置、自定义全功能相机权限前置诱导及动态 DEX 加载原语潜伏
* **活跃时间与地区**：2025–2026 年在野捕获（归档于 `MalwareBazaar_Live` 样本池） · 面向英语用户界面分发 · APK 体积 `15,164,681` 字节（未加壳，含 1 个明文 `classes.dex` 约 `8.8 MB`），具体感染规模与涉案金额未在单包样本档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`WiFi QrCode Password scanner` / `com.apputils.wifiqrcode`（`targetSdk=33`）
  * **签名证书**：含 `META-INF/BNDLTOOL.RSA`（早先档案元数据记录主体为 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View`，离线磁盘校验未独立核验签发者主体字段）
  * **关联恶意家族**：`SessionDropper-Anatsa`（`Anatsa / TeaBot` 投放器关联样本池）
  * **声明权限与静态能力面**：Manifest 离线实测包含 15 项权限（早先摘要记为 16 项），命中 `CAMERA`、`INTERNET`、`ACCESS_WIFI_STATE`、`DUMP` 等，**未声明 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`**（零无障碍），亦未在实测清单权限表检出 `REQUEST_INSTALL_PACKAGES`；但 DEX 字节码层面检出 `dynamic_dex_loader`、`package_installer_session`、`webview_js_interface`、`keyguard_pin_check` 与 `a11y_find_by_text` 高敏接口原语
  * **SHA-256**：`c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_c2d2a636a84e_c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_c2d2a636a84eba96.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装实用扫码工具冷启动并弹出「全功能必授」相机前置说明框

* **行为序列与强迫交互**：
  1. 样本以常见高频实用工具「WiFi 二维码密码扫描器（`WiFi QrCode Password scanner`）」为伪装外壳，面向 Android 13（`targetSdk=33`）设备分发，在安装阶段刻意不申请无障碍服务或设备管理器权限，避免触发早期静态高危告警。
  2. 受害者启动应用后直接进入黑色扫码取景器界面（顶部配有蓝色胶囊提示条以及底部 `Premium` 标识与功能图标栏），界面中央随即自动弹出仅提供单个 `"OK"` 按钮的应用内自定义深色对话框，宣称「要使用应用的全部功能，必须授予相机访问权限」。
* **真实诱骗原话 / 界面文案**：

> **【真机模拟器实采应用内扫码界面与前置说明框文案（`c2d2a636a84e` 实拍）】**
> * 顶部引导提示条：`"Point to the QR code to get the password"`（“对准二维码以获取密码”）
> * 前置诱导弹窗正文：`"To use the app with all its functions it is necessary to give access to the camera."`（“要使用本应用的全部功能，必须授予相机访问权限。”——仅设单个 `"OK"` 确认按钮）

![阶段 1 实景（本机实拍）：WiFi QrCode Password scanner（`c2d2a636a84e`）启动后展示黑色扫码取景界面与顶部「Point to the QR code to get the password」提示，中央弹出单按钮「OK」自定义框宣称必须授予相机权限才能使用全部功能](../../../../assets/samples/android/c2d2a636a84e_emu_step1.png)

#### 阶段 2：衔接系统相机运行时权限授权框

* **行为序列与强迫交互**：
  1. 用户点击前置说明框中的 `"OK"` 按钮后，应用随即调用系统标准运行时权限接口，在扫码界面上方叠加弹出 Android 原生相机权限请求框，要求授予拍照与录像权限（`CAMERA`）。
  2. 该交互过程外观与常规扫码工具完全一致，利用实用工具刚需合理化首次运行授权动作。
* **真实诱骗原话 / 界面文案**：

> **【真机模拟器实采系统相机运行时授权框（`c2d2a636a84e` 实拍）】**
> * 系统弹窗标题：`"Allow WiFi QrCode Password s... to take pictures and record video?"`（“允许 WiFi QrCode Password s... 拍摄照片和录制视频吗？”）
> * 选项按钮：`"While using the app"` / `"Only this time"` / `"Deny"`（“仅在使用中允许” / “仅这一次” / “拒绝”）

![阶段 2 实景（本机实拍）：点击 OK 后界面弹出 Android 标准相机运行时授权框「Allow WiFi QrCode Password s... to take pictures and record video?」，提供 While using the app、Only this time 与 Deny 选项](../../../../assets/samples/android/c2d2a636a84e_emu_step2.png)

#### 阶段 3：DEX 潜伏动态加载与 Session 投放接口（静态边界说明）

* **行为序列与强迫交互**：
  1. 尽管本样本在 `AndroidManifest.xml` 中保持极简的 15 项（早先摘要记 16 项）权限面、零无障碍声明、未见悬浮窗引导与密码框 UI，且实测清单权限表未包含 `REQUEST_INSTALL_PACKAGES`，但其未加壳的 `classes.dex`（约 `8.8 MB`）内部已经预置了与 Wi-Fi 二维码扫描毫无关联的高危代码原语。
  2. 静态字节扫描在 DEX 内检出 `dynamic_dex_loader`（动态 DEX 加载）、`package_installer_session`（Session 会话安装接口）、`webview_js_interface`（WebView JS 桥接）、`keyguard_pin_check`（锁屏 PIN 检测）与 `a11y_find_by_text`（按文本检索无障碍节点），构成典型的二阶段远程/动态载荷投递底座；受静态边界限制，实际远端下发的二阶段载荷与运行期触发后的无障碍/窃密交互未在本地单包离线测试中观测到。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地动态未观测到二阶段下载与投放界面）。

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍工具马甲与清单边界**：
  * APK 共含 1 个未加壳 `classes.dex`（`total_dex_bytes ≈ 8.8 MB`，总包体 `15,164,681` 字节），无商用加固壳特征。
  * `AndroidManifest.xml` 实测声明 15 项常规与信息采集权限（命中 `CAMERA`、`INTERNET`、`ACCESS_WIFI_STATE`、`DUMP` 等；早先元数据记录为 16 项），`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE` 与 `REQUEST_INSTALL_PACKAGES` 均未在实测 Manifest 权限及组件命中项中出现，静态层面无密码覆盖层或设置页引导文本。
* **DEX 高敏接口潜伏与证书核验差异**：
  * `classes.dex` 中静态检出 `dynamic_dex_loader`、`package_installer_session`、`webview_js_interface`、`keyguard_pin_check` 与 `a11y_find_by_text` 五类高危银行木马/投放器能力原语，使该样本可在一阶段仅表现为常规实用扫码器、在远端激活后转入动态代码加载与后台投放。
  * 签名文件为 `META-INF/BNDLTOOL.RSA`（早先档案标注伪造 `O=Google Inc.` 证书主体，本地磁盘复核阶段仅确认 `BNDLTOOL.RSA` 存在而未独立复核签发者主体字段）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 `MalwareBazaar_Live` 样本池在野实样静态逆向与真机模拟器实测编写；关联主事件档案见同目录 `[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md`）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_Live` 样本池，2025–2026 年归档）
  * 样本 SHA-256：`c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_c2d2a636a84e_c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_c2d2a636a84eba96.apk`
  * Corpus 归档路径：[c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c2d2a636a84eba96/c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk) · [c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip)
