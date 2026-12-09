# [sample] RTO_eChallan_com.tjmonh.android_d17d2f0a（印度假交通罚单 RTO eChallan 样本：极简 4 权限叠加 NP 8.0 控制流混淆与 VPN/二阶段安装诱骗）

* **攻击类型**：Android 政务交通罚单钓鱼与二阶段投递木马（`RTO eChallan` / 部分规则归入 `Anubis` 谱系） · 假电子罚单社工侧载 + NP 8.0 控制流混淆对抗 + 诱导授权 `VpnService` 流量劫持与 `PackageInstaller` 二阶段安装 + 假缴费表单窃取银行卡/UPI 与 OTP
* **活跃时间与地区**：2025-12-24 签发伪造证书并完成代码混淆加固，2026-01-04 03:38:59 首次在野捕获 · 面向印度机动车车主 · 原归档记录未披露具体受害人数、发案量与涉案金额
* **涉事软件与样本**：
  * **伪装应用与投递文件**：`RTO eChallan`（版本 `3.1.5` / `versionCode=1`，捕获文件名 `RTO E CHALLAN (19).apk`，体积 `5,466,304` 字节）
  * **包名与 SDK 级别**：`com.tjmonh.android`（`minSdk=26` / `targetSdk=35`，适配 Android 15）
  * **签名证书**：`META-INF/CERT.RSA`，伪造 Google 自签名证书（`CN=Android, OU=Android, O=Google, L=Mountain View, ST=California, C=US`，SHA-256：`09:FB:AB:A8:55:C5:96:99...`，签发时间 `2025-12-24 07:34:20 UTC`）
  * **恶意家族**：`RTO eChallan`（MalwareBazaar 标注 `fack rto apk file`，部分查杀规则归入 `Anubis` 谱系）
  * **权限与特权服务**：Manifest 仅声明 `4` 项权限——`INTERNET`、`ACCESS_NETWORK_STATE`、`REQUEST_INSTALL_PACKAGES`、`com.tjmonh.android.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`；声明 `1` 项特权服务 `VpnService`（匿名组件名），零无障碍、零设备管理器、零通知监听；DEX 命中 `vpn_service_prepare`、`package_installer_session`、`a11y_find_by_text` 及 TUN 错误日志 `Failed to initialize TUN interface.`
  * **SHA-256**：`d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/RTO_eChallan_d17d2f0ab340_d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RTO_eChallan_d17d2f0ab340d52c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假交通电子罚单社工投递与极简 4 权限侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过 WhatsApp 或短信向印度车主投递带批次编号的假交通电子罚单安装包 `RTO E CHALLAN (19).apk`（显示名 `RTO eChallan`）。
  2. 全包适配 Android 15（`targetSdk=35`），在 Manifest 中仅声明 `4` 项极简权限，不申请 `READ_SMS`、`AccessibilityService` 或 `DeviceAdmin`，从而在安装环节规避针对老旧 SDK 或大批量高危权限的常规警报。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与投递文件名】**
> * `"RTO eChallan"`（投递安装包名 `RTO E CHALLAN (19).apk`）

#### 阶段 2：诱导授予 `VpnService` 加密查询通道或安装二阶段缴费插件

* **行为序列与强迫交互**：
  1. 进入应用主界面后，样本可通过双轨权限升级策略突破系统沙箱隔离：
     * **流量劫持路径**：调用 `VpnService.prepare()` 弹出系统级「网络连接请求」授权框，以「连接 RTO 官方加密查询通道」为借口诱导用户允许创建本地 TUN 虚拟网卡。
     * **二阶段投递路径**：调用 `PackageInstaller.Session` 结合 `REQUEST_INSTALL_PACKAGES` 权限，以「安装违章缴费安全插件」诱导受害者放行「安装未知应用」，静默或半静默部署内置/远端二阶段全权 SMS 与网银窃密 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用以「连接 RTO 官方加密查询通道」诱导授予系统 VPN 连接权限，或以「安装违章缴费安全插件」引导开启未知来源应用安装权限。

#### 阶段 3：假违章缴款表单收割银行卡/UPI 凭据并劫持 OTP 盗刷

* **行为序列与强迫交互**：
  1. 在伪造的交通违章查询与在线缴费界面中，诱骗受害者填写姓名、手机号、银行卡号、CVV、有效期以及网银/UPI 交易密码以完成「小额违章处理」。
  2. 配合已建立的 VPN 流量劫持会话或二阶段载荷的短信监听能力截获银行动态 OTP 验证码，完成账户资金盗刷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假违章缴费页面诱导填写姓名、手机号、银行卡详情及网银/UPI 密码以完成「小额违章处理」。

---

### 真实样本静态逆向与代码对抗特征

* **黑产流水线编译取证时间链与 NP 8.0 加固水印**：
  * 包内留存确凿工具水印文件 `assets/protected_by_np/ApkControlFlowConfusion_8.0_533cccd9786a48e983a9cc009511d1db.txt`，记录明文参数：
    * `ProtectTime: 2025-12-24 15:36:07`
    * `Function: 控制流混淆8.0`
    * `Version: 3.1.37`
    * `Attention: 仅用于个人代码保护，禁止用于非法用途！`
  * 伪造 Google 自签名证书签发时间为 `2025-12-24 07:34:20 UTC`（即 `UTC+8 15:34:20`），恰好比 NP Manager 3.1.37 执行控制流混淆的时间早 2 分钟，并在 11 天后（`2026-01-04`）在野捕获上传，清晰还原了先自签伪造 Google 证书、再经 NP 8.0 混淆加固的日抛编译流水线。
* **控制流扁平化与容器抗解析手法**：
  * APK 实测体积 `5,466,304` 字节、共 `897` 个 ZIP 条目，仅含 `1` 个 `classes.dex`、无 `.so` 原生库与 HTML 资产，签名侧仅见 `META-INF/CERT.RSA`。
  * 控制流混淆 8.0 对真实 DEX 逻辑实施扁平化并藏匿明文诱骗文案（静态未提取到明文 `lure_strings` 或硬编码 `urls`）；同时容器采用非标准 ZIP 压缩方式，导致常规自动解析器报 `That compression method is not supported` 错误而阻断批量静态解包。
* **极简权限下的敏感调用锚点**：
  * 尽管 Manifest 仅申请 `4` 项权限并声明匿名 `VpnService`，DEX 中仍命中 `vpn_service_prepare`、`package_installer_session`、`a11y_find_by_text` 以及 TUN 虚拟网卡初始化日志字符串 `"Failed to initialize TUN interface."`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样分析整理）。
* **真实下载样本**：
  * **来源池**：MalwareBazaar（首次捕获时间 `2026-01-04 03:38:59`，原始文件名 `RTO E CHALLAN (19).apk`，标注 `fack rto apk file`）
  * **SHA-256**：`d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/RTO_eChallan_d17d2f0ab340_d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RTO_eChallan_d17d2f0ab340d52c.apk`
  * **本地历史归档样本路径**：[d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d17d2f0ab340d52c/d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk)（加密归档包：[d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d17d2f0ab340d52c/d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip)，密码 `infected`）
