# [sample] UnknownFamily_com.nfc.relay.emitter_cccf8efb（轻量化 NFC HCE 卡模拟发射端样本 `Relay Emitter`：`com.nfc.relay.emitter` 静态权限与组件逆向剖析）

* **攻击类型**：其他用户行为诱骗（近场 NFC 中继架构下的 HCE 模拟发射端工具） · 极简 `29 KB` 单 DEX Android 应用，注册主机卡模拟服务（`HostApduService`）与网络数据同步前台服务，用于接收远端中继的 APDU 流量并向线下 POS/ATM 终端模拟银行卡响应
* **活跃时间与地区**：2026-12-02 06:28:47 首次捕获（MalwareBazaar 平台入库） · 情报标签标注荷兰（`NL`）与 `NGate` 相关联 · 样本文件大小 `29,406` 字节；原始单包档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **应用名称与包名**：`Relay Emitter`（包名 `com.nfc.relay.emitter`，原始上传文件名 `emitter-alt.apk`，`minSdk=26` / `targetSdk=34`）
  * **恶意家族与标签**：`UnknownFamily`（MalwareBazaar 情报标签：`apk, HCE, HostApduService, NFC-relay, NGate, NL, signed`）
  * **签名证书**：`META-INF/ANDROIDD.RSA`
  * **核心组件**：主界面 `com.relay.emitter.MainActivity`；服务组件 `com.relay.emitter.ApduRelayService`（HCE 主机卡模拟中继服务）与 `com.relay.emitter.RelayForegroundService`（数据同步前台保活服务）
  * **高危权限与结构**：Manifest 共声明 `9` 项权限，包含 `NFC`、`BIND_NFC_SERVICE`、`INTERNET`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_DATA_SYNC` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；全包仅 `10` 个条目、单一未加壳 `classes.dex`（`27,044` 字节），无 `.so` 原生库、无本地 HTML 资产、无 `BIND_ACCESSIBILITY_SERVICE` 或悬浮窗权限、无明文外联 URL
  * **SHA-256**：`cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_cccf8efb1cdd_cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_cccf8efb1cddbdf3.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中继发射端安装与电池优化白名单驻留准备

* **行为序列与强迫交互**：
  1. 在典型的 NGate 类近场 NFC 中继盗刷链路中，攻击体系分为“受害者读卡端（诱导贴卡）”与“团伙/钱骡发射端（模拟卡片刷卡）”两类组件。本样本 `Relay Emitter`（`com.nfc.relay.emitter`）即承担发射端（Emulator）角色，体积仅 `29,406` 字节，结构极度精简。
  2. 安装后通过 `MainActivity` 启动运行，并借助 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE_DATA_SYNC` 权限申请忽略电池优化、维持长期后台数据同步存活。与面向受害者的诱导木马不同，该应用本身不包含银行品牌伪装页面、登录密码输入框或无障碍强迫交互界面。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的诱骗话术（静态字节核验显示样本无任何 UI 诱骗文本、本地 HTML 网页资产或密码输入框，主要作为攻击链中继发射端工具运行）。

#### 阶段 2：前台网络同步与 `HostApduService` 模拟响应线下终端

* **行为序列与强迫交互**：
  1. `com.relay.emitter.RelayForegroundService` 在前台保活并依赖 `INTERNET` 权限与远端中继服务保持通信通道，实时接收来自受害者端采集到的实体银行卡 APDU 交互指令。
  2. `com.relay.emitter.ApduRelayService` 绑定系统 `BIND_NFC_SERVICE` 与 `NFC` 权限作为 Android 主机卡模拟（HCE）服务运行；当持有该设备的线下操作员将手机贴近 ATM 或 POS 刷卡终端时，发射端把远端透传回来的 EMV 芯片应答信号模拟成真实卡片输出，配合另行获取的卡片 PIN 码完成异地盗刷或无卡取现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简单 DEX 轻量结构**：
  * APK 压缩包共 `10` 个文件条目，仅含单一 `classes.dex`（`27,044` 字节），无任何原生 `.so` 动态库、Flutter/UniApp 框架或内置 WebView HTML 资产。
* **Manifest 权限与核心组件清单**：
  * 权限（Manifest 共 `9` 项）：`android.permission.NFC`、`android.permission.BIND_NFC_SERVICE`、`android.permission.INTERNET`、`android.permission.FOREGROUND_SERVICE`、`android.permission.FOREGROUND_SERVICE_DATA_SYNC`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等。
  * 无障碍与覆盖层能力：未声明 `BIND_ACCESSIBILITY_SERVICE` 或 `SYSTEM_ALERT_WINDOW`，无任何无障碍 XML 配置文件，亦无凭证覆盖层组件。
  * 组件拓扑：Activity 为 `com.relay.emitter.MainActivity`；Service 为 `com.relay.emitter.ApduRelayService`（HCE 卡模拟中继）与 `com.relay.emitter.RelayForegroundService`（数据同步前台服务）。
* **签名与静态可见性边界**：
  * 签名证书为 `META-INF/ANDROIDD.RSA`；静态层未提取到明文 C2 外联 URL（具体传输协议与服务器地址需对 `classes.dex` 方法体做进一步反编译展开核验）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/](https://bazaar.abuse.ch/sample/cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4/)
* **真实下载样本**：
  * **来源**：MalwareBazaar（标签：`apk, HCE, HostApduService, NFC-relay, NGate, NL, signed`；原始文件名 `emitter-alt.apk`；首次捕获：`2026-12-02 06:28:47`）
  * **SHA-256**：`cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_cccf8efb1cdd_cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_cccf8efb1cddbdf3.apk`
  * **关联本地历史归档路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cccf8efb1cddbdf3\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cccf8efb1cddbdf3\cccf8efb1cddbdf308a5776ec75113621fe7692902657b5f504ebd28f4c667e4.zip`（归档解压密码 `infected`）
