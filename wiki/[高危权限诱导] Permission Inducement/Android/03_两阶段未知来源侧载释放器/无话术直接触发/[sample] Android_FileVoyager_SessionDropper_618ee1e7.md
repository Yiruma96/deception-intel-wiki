# [sample] Android_FileVoyager_SessionDropper_618ee1e7（FileVoyager 零无障碍投放器伪装文件管理器借 PackageInstaller 会话绕过受限设置案）

* **攻击类型**：高危权限诱导 · Android 零无障碍一阶段会话投放器（文件管理器马甲伪装 + `REQUEST_INSTALL_PACKAGES` / `MANAGE_EXTERNAL_STORAGE` 索权 + `PackageInstaller$Session` 绕过受限设置 + `DexClassLoader` 动态加载）
* **活跃时间与地区**：2025–2026 年捕获 · 国际在野分发 · 单包实样取证（文件体积 `7,529,208` 字节，含 2 个未加壳 DEX 共 `9,885,656` 字节）
* **涉事软件与样本**：伪装应用名 `FileVoyager`；包名 `com.potsepko9.FileManagerApp`（`targetSdk 32`）；恶意家族 `SessionDropper-FileVoyager`；签名证书文件 `META-INF/BNDLTOOL.RSA`（早期摘要另曾标注 `CN=Android, O=Google Inc., L=Mountain View`）；Manifest 实测声明 `16` 项权限（含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`MANAGE_EXTERNAL_STORAGE`、`DUMP`，零 `BIND_ACCESSIBILITY_SERVICE`；早期摘要口径 `17` 项）；内嵌唯一 URL `https://play.google.com/store`；APK SHA-256 `618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-FileVoyager_618ee1e79a92_618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-FileVoyager_618ee1e79a927c57.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以文件管理器 FileVoyager 干净工具马甲投递上线

* **行为序列与强迫交互**：
  1. 样本以实用文件管理器 `FileVoyager`（`com.potsepko9.FileManagerApp`）身份出现，在 `AndroidManifest.xml` 中完全不声明无障碍服务（`BIND_ACCESSIBILITY_SERVICE` 缺失），避免在分发和安装初期触发与无障碍相关的强拦截规则。
  2. 权限清单收敛在文件管理、应用列表及安装会话所需的 `16` 项权限内，专门承担“干净工具外衣 → 释放二阶段真正木马”的一阶段跳板职责。
* **真实诱骗原话 / 界面文案**：原文未披露分发页面或商店上架介绍的具体原话。

#### 阶段 2：端内功能引导获取存储、应用用量与系统状态权限

* **行为序列与强迫交互**：
  1. 受害者运行应用后，投放器借由文件清理、全盘管理或设备安全检测等工具交互，向用户索取 `MANAGE_EXTERNAL_STORAGE`（全盘存储访问）、`QUERY_ALL_PACKAGES`（读取已安装应用列表）、`PACKAGE_USAGE_STATS`（应用使用情况统计）及 `DUMP` 等高敏权限。
  2. 与此同时，代码调用 `keyguard_pin_check` 探测设备锁屏状态，为后续载荷释放与接管做环境准备。
* **真实诱骗原话 / 界面文案**：

> **【同类工具告警引导流转参照（同序列实机 UTG）】**
> * `"RISKY / NEVER SCANNED BEFORE"`（“存在风险 / 从未扫描过”）
> * `"IN DANGER / 4 problem(s)"`（“处于危险中 / 发现 4 个问题”）
> * `"Security Grant Failed / Grant for full & advanced protection"`（“安全授权失败 / 授予权限以获取全面高级保护”）
> * `"GRANT"` / `"ENABLE NOW"` / `"RESOLVE ALL"`（“授权” / “立即启用” / “全部解决”）

![阶段 2 实景（同序列系统告警与工具诱导实机参照）：伪装安全/系统工具展示风险告警并引导点击 GRANT/ENABLE NOW 开启权限流转](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：诱导放行「允许安装未知应用」开关完成前置拆盾

* **行为序列与强迫交互**：
  1. 在需要投放二阶段载荷时，应用依托 `REQUEST_INSTALL_PACKAGES` 权限触发系统安全拦截提示，引导受害者进入系统“安装未知应用（Install unknown apps）”设置页面。
  2. 受害者按指引手动开启“允许来自此来源（Allow from this source）”开关后返回，系统随即弹出常规应用安装确认对话框。
* **真实诱骗原话 / 界面文案**：

> **【系统未知来源拆盾确认流转（同序列实机参照）】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（“出于安全考虑，您的手机不允许安装来自此来源的未知应用。”）
> * `"Install unknown apps · Allow from this source"`（“安装未知应用 · 允许来自此来源”）
> * `"Do you want to install this application?"`（“您要安装此应用吗？”）

![阶段 3 实景（同序列系统拆盾实机参照）：Android 系统提示放行「允许来自此来源」未知应用安装开关并确认安装二阶段 APK 流转](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：通过 PackageInstaller 会话安装释放二阶段银行木马并绕过受限设置

* **行为序列与强迫交互**：
  1. 取得安装授权后，投放器调用 `PackageInstaller$Session`（`package_installer_session`）API 以会话式安装机制提交安装二阶段核心载荷，借助会话安装上下文绕过 Android 13+ 对直接侧载应用施加的受限设置（Restricted Settings）封锁。
  2. 样本 DEX 同时预置 `dynamic_dex_loader`、`webview_js_interface` 与 `a11y_find_by_text` 等原语，为二阶段载荷的动态加载与后续高危交互提供支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面对话原话。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础结构**：样本总体积 `7,529,208` 字节，内部包含 2 个未加壳 DEX（合计 `9,885,656` 字节），`packer_hits` 为空，可直接静态反编译分析。
* **Manifest 权限与无障碍零声明**：
  * `AndroidManifest.xml` 实测含 `16` 项权限，核心权限组合为 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`MANAGE_EXTERNAL_STORAGE` 与 `DUMP`。
  * 清单中完全不包含 `BIND_ACCESSIBILITY_SERVICE`，仅依赖 `INSTALL`/`QUERY`/`USAGE` 权限完成一阶段投放。
* **DEX 高危原语与资产特征**：
  * 实盘证书文件为 `META-INF/BNDLTOOL.RSA`。
  * DEX 代码命中 `package_installer_session`、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface` 与 `a11y_find_by_text`。
  * 未发现内嵌假密码弹窗或钓鱼 HTML 覆盖层资产，包内提取的唯一 URL 为 `https://play.google.com/store`，符合纯一阶段 Session Dropper 行为边界。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本篇为基于本地落盘在野实样的静态与同序列流转取证档案）。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（SHA-256：`618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828`）：[MalwareBazaar 样本记录](https://bazaar.abuse.ch/sample/618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828/)
  * 本地样本总库归档 ZIP：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-FileVoyager_618ee1e79a92_618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828.zip`
  * 本地样本总库解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-FileVoyager_618ee1e79a927c57.apk`
