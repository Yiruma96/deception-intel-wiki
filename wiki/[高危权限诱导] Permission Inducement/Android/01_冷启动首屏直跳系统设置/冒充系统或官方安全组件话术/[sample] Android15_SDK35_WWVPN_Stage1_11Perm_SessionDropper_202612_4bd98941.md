# [sample] Android 15（SDK 35）WWVPN 一阶段零无障碍投放器实样（`com.dataflow.pro` / `4bd98941`）

* **攻击类型**：高危权限诱导 · Android 两阶段零无障碍会话投放器（Stage-1 Dropper）与伪装免费 VPN 诱骗安装
* **活跃时间与地区**：2026-12-06（MalwareBazaar 实时捕获 `wwvpn_stage2_np_ext_4bd98941a6fd.apk`）· 涉及捷克语/西班牙语/俄语/英语等多语言目标用户 · 样本大小 `135,504` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`WWVPN`（免费加速器马甲，包名 `com.dataflow.pro`，`targetSdk=35`，`minSdk=26`）
  * **恶意家族**：`WWVPN-SessionDropper-Stage1`（MalwareBazaar 标签 `apk, BadPack, banker, ShadowSVM1`；与同日 `BestVPN` 一阶段 `a2ca87cf` 及 `GolosRu` `799636d7` 同产线，精准配对同日二阶段 `WWVPN` 主体 `99800101`）
  * **高危组件与权限**：`AndroidManifest.xml` 实测声明 12 项权限（原始摘要曾记作 11 项）；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`HCE_NFC=0`、`Launchers=1`、`VpnService=1`；DEX 命中 `package_installer_session`、`vpn_service_prepare`、`webview_js_interface`
  * **原生库与混淆特征**：双 ABI 原生库 `libnativelib.so`；`r_<12位字母>` 混淆 ARSC 键名模板
  * **SHA-256**：`4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SessionDropper-Stage1_4bd98941a6fd_4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WWVPN-SessionDropper-Stage1_4bd98941a6fd7e4a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费加速器诱饵投递与零无障碍落地

* **行为序列与强迫交互**：
  1. 攻击者以免费加速/翻墙工具 `WWVPN` 为诱饵诱导用户侧载极简一阶段安装包 `wwvpn_stage2_np_ext_4bd98941a6fd.apk`。
  2. 一阶段包针对 Android 15（`targetSdk=35`）构建，保留单桌面入口图标（`Launchers=1`）并完全省略无障碍服务绑定声明（`Accessibility=0`），以规避系统对侧载高危权限的早期限制与拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：多语言安装进度伪装与「允许安装未知应用」引导

* **行为序列与强迫交互**：
  1. 启动后应用在前台展示多语言安装百分比进度界面，掩护后台准备二阶段载荷，并触发系统“未知应用安装”授权引导，促使受害者在系统 `Install unknown apps` 页面手动放行 `Allow from this source`。
  2. 随后通过 `PackageInstaller$Session` API 发起二阶段 APK 安装请求并弹出系统确认安装对话框。
* **真实诱骗原话 / 界面文案**：

> **【逆向记录多语言界面进度文案】**
> * 英文进度提示：`"Installing (%1$d%%…)"`（正在安装 (%1$d%%…)）
> * 俄文进度提示：`"Установка (%1$d%%…)"`（正在安装 (%1$d%%…)）
> * 上游逆向摘要记录该模板覆盖捷克语、西班牙语、俄语及英语等多语言版本（注：静态原始字节扫描未提取到硬编码 URL 或独立明文字符串表，上述文案源自上游 ARSC 模板逆向记录）。

![阶段 2 实景（同机制系统界面参照）：前 4 帧展示 Android 系统拦截未知来源安装后诱导跳转「Install unknown apps」开启「Allow from this source」开关并弹出「Do you want to install this application?」确认安装页的完整流程](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：调用 VpnService 授权与 WebView 交互衔接

* **行为序列与强迫交互**：
  1. 释放器同步包含 `vpn_service_prepare` 与 `webview_js_interface` 调用链，配合 VPN 品牌主题向用户请求 `VpnService` 授权与前台服务保活，增强界面伪装可信度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：释放 30 权限隐身二阶段主体

* **行为序列与强迫交互**：
  1. 借助 `PackageInstaller$Session` 释放并安装同族 30 权限二阶段隐身主体（`99800101`），由二阶段主体在后台承担银行木马窃密与持久化控制职责。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **轻量化 DEX 与双 ABI 原生库**：
  * 样本单 `classes.dex` 实测 `75,320` 字节，附带双 ABI 原生库 `libnativelib.so`，未命中商用加壳特征，静态扫描未发现硬编码 URL。
* **清单权限与无障碍声明事实**：
  * `AndroidManifest.xml` 实测声明 12 项权限，包含 `VpnService` 声明且无任何 `BIND_ACCESSIBILITY_SERVICE` 权限或无障碍 `<service>` 注册（DEX 命中词中仅存在 `AccessibilityService` 类名引用，属于静态字符串引用而非已注册无障碍服务）。
* **工业化多马甲复用模板**：
  * 与同日 `BestVPN` 一阶段（`a2ca87cf`）及 `GolosRu`（`com.dataflow.tracker`）共享一致的 `targetSdk=35` + `r_<12位字母>` ARSC 混淆命名 + `package_installer_session` + `vpn_service_prepare` + `webview_js_interface` 组合，仅替换应用显示名与包名（`com.dataflow.pro`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 MalwareBazaar 实时捕获单包实样逆向分析；关联统计事件档案见同目录 `[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md`）
* **真实下载样本**：
  * SHA-256：`4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WWVPN-SessionDropper-Stage1_4bd98941a6fd_4bd98941a6fd7e4aab034ada77949c95665b668d013ec23ab48a9adacd81c3de.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WWVPN-SessionDropper-Stage1_4bd98941a6fd7e4a.apk`
