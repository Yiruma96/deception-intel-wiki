# [sample] Triada_GBWhatsApp_io.publishertxo.eap_e3dedeed（仿 GBWhatsApp 盗版客户端 + 剪贴板读取与 macOS Chrome 143 UA 伪装）

* **攻击类型**：高危权限诱导 / 零无障碍修改版即时通讯客户端木马（盗版 IM 侧载诱饵 + 剪贴板访问 + 桌面浏览器 UA 伪装与可疑 VPN 授权引用）
* **活跃时间与地区**：2026-02-05 收录样本（源自 MalwareBazaar，本机分析日期 2026-12-06）· 具体投放地区与受害规模未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `GBWhatsApp`（包名 `io.publishertxo.eap`，`minSdk=24` / `targetSdk=33`，体积 `10,230,836` 字节）；恶意家族 `Triada`；签名证书 `CN=AndroidDebug, O=Android, C=US`（调试证书）；敏感权限与资产 `GET_CLIPS`（剪贴板读取）、`BIND_JOB_SERVICE`（后台任务）、非标准资产 `res/C4.js` 与原生库 `libifzhkb.so`；资源表桌面伪装 UA `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 ... Chrome/143.0.0.0 Safari/537.36`；SHA-256 `e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Triada_e3dedeedfa33_e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Triada_e3dedeedfa33296d.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方修改版 `GBWhatsApp` 刚需侧载诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者利用非官方增强版即时通讯应用 `GBWhatsApp` 的用户刚需，绕开官方应用商店渠道诱使受害者侧载安装包。
  2. 样本使用非正规包名 `io.publishertxo.eap` 与测试签名 `CN=AndroidDebug, O=Android, C=US`，在 `AndroidManifest.xml` 中仅声明 11 项常规与极简权限，不申请 `BIND_ACCESSIBILITY_SERVICE`、设备管理器或短信读取权限，以压低安装前权限审计警觉。
* **真实诱骗原话 / 界面文案**：原文未披露分发页面具体推广话术。

#### 阶段 2：零无障碍极简授权与剪贴板/系统连接授权边界

* **行为序列与强迫交互**：
  1. 样本归属零无障碍诱导路径，静态字节实测无 `AccessibilityService` 声明，也不存在假密码框或仿系统无障碍诱导页面。
  2. 样本在 Manifest 中声明了 `GET_CLIPS`（剪贴板读取）与 `BIND_JOB_SERVICE` 后台任务调度权限，并在 DEX 字符串中出现 `vpn_service_prepare` 及 `login`/`signin`/`webview` 相关引用；不过本地 Manifest 字节实测未见 `BIND_VPN_SERVICE` 声明，是否实际弹出系统 `VpnService.prepare()` 网络连接授权框尚受静态分析边界限制。
* **真实诱骗原话 / 界面文案**：静态层面未在样本中提取到明文诱骗登录框或诱导弹窗文案（下附同类应用假更新后拉起系统 VPN 连接授权与未知应用安装授权的标准系统界面机制参照）。

![阶段 2 实景（机制参照）：同类应用触发的 Android 系统 Connection request（VPN 代理连接请求）及 Install unknown apps（Allow from this source）系统确认界面流程参照（图例为同行为序列样本 Dixmax Tv 实采）](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 3：后台 WebView 桌面端 UA 伪装与剪贴板监听能力

* **行为序列与强迫交互**：
  1. 样本在资源表中配置了自定义 macOS 桌面端 Chrome 143 User-Agent（`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 ... Chrome/143.0.0.0 Safari/537.36`），用于后端 WebView 请求伪装以规避接口对移动端环境的风控校验，并携带非标准脚本资产 `res/C4.js` 与原生库 `libifzhkb.so`。
  2. 结合 Manifest 声明的 `GET_CLIPS` 与 `BIND_JOB_SERVICE`，样本在静态权限面上具备后台读取剪贴板内容并由后台任务调度触发后续交互的基础（注：实际流量劫持与剪贴板替换的动态执行路径未获纯静态完全印证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 容器与壳层特征**：未加壳标准 APK，仅含单个 `classes.dex`（`1,704,352` 字节），无商用加壳特征；签名证书为调试证书 `CN=AndroidDebug, O=Android, C=US`。
* **权限与零无障碍边界**：
  * `AndroidManifest.xml` 仅声明 11 项权限，包含 `GET_CLIPS` 与 `BIND_JOB_SERVICE`；不含 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、设备管理器或短信权限，亦未声明 `BIND_VPN_SERVICE`（旧报告基于 DEX 中 `vpn_service_prepare` 字符串推断的 VPN 能力在 Manifest 权限层未获印证）。
* **非标准资产、原生库与 UA 伪装**：
  * 包内携带非标准 JS 资产 `res/C4.js` 与原生动态库 `libifzhkb.so`。
  * DEX 明文命中 `vpn_service_prepare`、`login`、`signin`、`webview` 等标识；资源表硬编码伪装 UA 字符串 `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 ... Chrome/143.0.0.0 Safari/537.36`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地 MalwareBazaar 样本单包逆向归档）
* **真实下载样本**：
  * `Triada` 加密归档包（SHA-256：`e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76`，解压密码 `infected`）：
    * 样本总库归档：[Triada_e3dedeedfa33_e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Triada_e3dedeedfa33_e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip)
    * 本地加密归档：[e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip)
  * `Triada` APK 实体（SHA-256：`e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76`）：
    * 样本总库归档：[Triada_e3dedeedfa33296d.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Triada_e3dedeedfa33296d.apk)
    * 本地解压样本：[e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e3dedeedfa33296d/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk)
