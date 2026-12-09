# [sample] NFCGate-SuperCard 仿冒瑞士 TWINT ID 的极简权限 NFC 中继盗刷样本分析

* **攻击类型**：Android 假冒移动支付与 NFC 贴卡中继窃密木马（零无障碍服务极简权限架构）
* **活跃时间与地区**：2026-12-04 首次捕获（`MalwareBazaar_Live`）；面向瑞士及德语区移动支付用户（仿冒瑞士支付服务 `TWINT ID`）
* **涉事软件与样本**：
  * **伪装应用名**：`TWINT ID`（原始文件名 `twint-id.apk`）
  * **包名与编译目标**：`com.feldmann.tasche.b8a5fc`（`targetSdk=34`）
  * **恶意家族**：`NFCGate-SuperCard`
  * **签名证书**：自签证书，Subject 为 `Common Name: Kartenpruefung, Organization: Kartenservice, Country: DE`
  * **外联/引用 URL**：`hxxps://www[.]servodata[.]de/datenschutz/`
  * **权限声明**：零 `BIND_ACCESSIBILITY_SERVICE` 声明；原档案主文记录为 6 项常规/NFC 核心权限，底层清单实测共 8 项权限（含 `NFC`、`INTERNET`、`DUMP`、定位及网络状态等权限）
  * **样本哈希（SHA-256）**：`f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3`（体积 `3,032,831` 字节）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NFCGate-SuperCard_f787559d5640_f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NFCGate-SuperCard_f787559d564033d9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒瑞士支付品牌诱导侧载安装

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为瑞士主流移动支付关联应用 `TWINT ID`（`twint-id.apk`），采用无关随机包名 `com.feldmann.tasche.b8a5fc` 与德国自签证书（`Kartenpruefung / Kartenservice`）分发侧载。
  2. 样本明确针对 `targetSdk=34`，但在 `AndroidManifest.xml` 中完全不申请 `BIND_ACCESSIBILITY_SERVICE`，从而绕开无障碍权限审查与 Android 13+ 受限设置拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内官方背书伪装与权限规避

* **行为序列与强迫交互**：
  1. 应用运行后仅依赖包含 `NFC`、`INTERNET`、`DUMP` 与定位在内的极简权限集合，不触发常规高危权限弹窗链。
  2. 原档案记录显示，应用界面展示德语官方背书声明，宣称其由瑞士官方机构 `TWINT AG` 提供，借此建立用户信任。
* **真实诱骗原话 / 界面文案**：

> **【官方背书仿冒文案（德语，原档案记录）】**
> * `"TWINT ID wird von TWINT AG bereitgestellt"`（TWINT ID 由 TWINT AG 提供）

#### 阶段 3：诱导输入银行卡 PIN 并将实体卡贴近手机背部

* **行为序列与强迫交互**：
  1. 原档案记录该样本进一步诱骗受害者输入银行卡 PIN 码，并引导其将实体银行卡贴近手机背部 NFC 感应区域进行“身份/卡片核验”。
  2. 静态字节层面确认清单包含 `NFC` 与 `DUMP` 权限，且字符串命中 `login`、`signin`、`password` 及 `AccessibilityNodeInfo`/`MediaProjection` 符号，同时 `html_assets` 为空；具体的贴卡 UI 交互流程属原档案记录之运行行为画像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字话术。

#### 阶段 4：NFC APDU 流量中继与盗刷变现

* **行为序列与强迫交互**：
  1. 原档案记录样本底层调用 `nfc_isodep_apdu` 与 `keyguard_pin_check` 逻辑，实时读取实体银行卡 EMV 芯片返回的 APDU 指令流。
  2. 截获的 NFC 卡片通信数据与 PIN 凭据通过网络中继至攻击者端，用于异地无卡取现或 POS 刷卡盗刷（具体动态网络中继交互不在纯静态边界内证实）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与跨架构原生库**：
  * APK 总体积 `3,032,831` 字节，包含 `891` 个条目与单个未加壳 `classes.dex`（`2,258,500` 字节，`badpack=False`）。
  * 包内携带原生库 `librd.so`，完整覆盖 `arm64-v8a`、`armeabi-v7a`、`x86`、`x86_64` 四种指令集架构。
* **极简权限架构与静态边界**：
  * 底层清单共声明 8 项权限（涵盖 `NFC`、`INTERNET`、`DUMP`、定位及网络状态等；原档案主文口径记为 6 项），完全不含 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 组件声明。
  * 代码字符串命中 `AccessibilityNodeInfo`、`MediaProjection`、`login`、`signin`、`password` 及链接 `hxxps://www[.]servodata[.]de/datenschutz/`；包内 `html_assets` 为空。
  * 证书主题为 `Common Name: Kartenpruefung, Organization: Kartenservice, Country: DE`，与瑞士官方 `TWINT AG` 实体身份严重背离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于原档案与本地实样的静态分析归档）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live`
  * SHA-256：`f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NFCGate-SuperCard_f787559d5640_f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NFCGate-SuperCard_f787559d564033d9.apk`（原解包路径：[f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f787559d564033d9/f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk)）
