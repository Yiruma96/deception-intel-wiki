# [sample] Bahamut APT 重打包 OpenVPN 二号变体与无障碍安装会话样本（SecureVPN / 767744f4）

* **攻击类型**：APT 定向安卓间谍软件攻击（开源 `ics-openvpn` 完整重打包掩护 + 无障碍覆盖窃密 + `PackageInstaller` 会话机制滥用）
* **活跃时间与地区**：2025–2026 年捕获（`MalwareBazaar_Live`） · 南亚雇佣兵式 APT 组织 **Bahamut** 定向间谍行动 · 原档案未披露具体发案起数、感染总量或涉案金额。
* **涉事软件与样本**：
  * **恶意家族**：`Bahamut-APT`
  * **伪装应用名与包名**：`SecureVPN` / `com.openvpn.secure`（`SDK 31`，实测 `33,243,477` 字节，与 `b65a8edc` 等样本同属 `com.openvpn.secure` 包簇的不同哈希变体）
  * **合法功能掩护底座**：开源 `ics-openvpn` 客户端代码、多国语言资源及双架构原生库（`libopenvpn.so`、`libovpn3.so` 等共 `14` 个 `.so` 库）
  * **签名证书**：APK 内含 `META-INF/GOOGLE.RSA`；归档元数据记录为 AOSP 常见测试签名标识（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
  * **高危权限与敏感 API**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`QUERY_ALL_PACKAGES`；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`
  * **样本哈希**：SHA-256 `767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_767744f41c8f_767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_767744f41c8feb14.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/767744f41c8feb14/767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源 OpenVPN 客户端完整重打包与投放

* **行为序列与强迫交互**：
  1. 攻击者以开源 `ics-openvpn` 客户端为底座重打包生成 33.2 MB 的 `SecureVPN`（`com.openvpn.secure`），完整保留多语言资源与双架构 OpenVPN 原生动态库，使应用在安装后可作为真实可用的 VPN 工具运行，消除用户疑虑。
  2. 该变体与同组织早先样本复用同一包名 `com.openvpn.secure` 及近似结构持续迭代。
* **真实诱骗原话 / 界面文案**：原文与本地静态节选未收录具体的应用内授权引导文案或推广话术（静态字节中检出的 `password`/`login` 字符串经核实属于标准 VPN 登录界面字段，并非伪造密码框）。

#### 阶段 2：诱导授予无障碍服务与悬浮窗权限

* **行为序列与强迫交互**：
  1. 用户启动功能完整的 OpenVPN 客户端外壳后，木马借 VPN 正常运行背景请求系统“无障碍服务”（`BIND_ACCESSIBILITY_SERVICE`）及悬浮窗（`SYSTEM_ALERT_WINDOW`）等高敏权限。
  2. 同步声明读取短信（`READ_SMS`）与查询已安装应用列表（`QUERY_ALL_PACKAGES`）权限，为后续精准筛选目标通讯与系统环境信息建立权限基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（应用内无障碍引导文案细节未在静态字节节选中完整呈现）。

#### 阶段 3：无障碍窗口覆盖、应用列表探测与安装会话滥用

* **行为序列与强迫交互**：
  1. 获权驻留后，木马结合 `type_accessibility_overlay` 与 `keyguard_pin_check` 具备无障碍覆盖层展示与锁屏 PIN 状态探测能力。
  2. 同时具备 `package_installer_session` 调用能力，可在权限支撑下静默或半自动操控系统安装会话（`PackageInstaller.Session`）以部署额外组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨应用窗口内容读取与短信窃密

* **行为序列与强迫交互**：
  1. 依托 `AccessibilityService` 接口及 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content` 能力，在后台持续抓取受害者前台应用界面文本与节点内容。
  2. 结合 `READ_SMS` 与 `QUERY_ALL_PACKAGES` 收集设备本地短信与软件清单，维持对目标设备的长期潜伏监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 容器规模与 OpenVPN 原生库实证**：
  * 本地实测 APK 体积为 `33,243,477` 字节（约 33.2 MB），ZIP 容器内含 `1,188` 个条目、`16` 个未加壳 DEX 文件（`packer_hits` 为空）以及 `14` 个 OpenVPN 相关原生 `.so` 库，完整保留了双架构的 `libopenvpn.so` 与 `libovpn3.so`。
  * 签名目录包含 `META-INF/GOOGLE.RSA`（静态元数据节选记录 `Common Name: Android` 等 AOSP 密钥字段）。
* **Manifest 权限与 DEX 敏感 API 命中**：
  * 权限与组件特征明文命中：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`QUERY_ALL_PACKAGES`（原元数据记载全量声明约 `19` 项权限，节选静态核验因列表截断未逐项全量计数）。
  * DEX 敏感能力特征：`a11y_find_by_id`、`a11y_find_by_text`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session`、`type_accessibility_overlay`。
* **静态分析边界说明**：本地 ZIP/DEX 元数据静态扫描证实了完整的 33.2 MB OpenVPN 双架构原生库封装、无障碍与安装会话 API 命中，以及与 `com.openvpn.secure` 同包簇其他哈希变体（如 `b65a8edc`）的同源迭代关系；更深层的 DEX 反编译指令流及精确 C2 地址属于当前静态节选未覆盖边界。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 `MalwareBazaar_Live` 实样与本地静态元数据取证整理；关联母事件档案见 `[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：SHA-256 `767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Bahamut-APT_767744f41c8f_767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Bahamut-APT_767744f41c8feb14.apk`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/767744f41c8feb14/767744f41c8feb141369122e5d3d75b636ccc63ecef3865b82e8420ee44ec19b.apk`）
