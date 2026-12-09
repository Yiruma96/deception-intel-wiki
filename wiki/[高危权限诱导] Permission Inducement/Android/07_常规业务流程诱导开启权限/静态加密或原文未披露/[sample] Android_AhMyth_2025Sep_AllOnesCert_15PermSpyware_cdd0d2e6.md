# [sample] 2025年9月 AhMyth 免无障碍开源远控实样（hhh.apk · 全1自签证书与15项隐私权限监控，cdd0d2e6）

* **攻击类型**：Android 移动远控木马（RAT） / 免无障碍高危运行时权限窃密
* **活跃时间与地区**：2025-09-13 首次在野捕获（MalwareBazaar）；硬编码直连裸 IP 基础设施 `182[.]92[.]96[.]11`（与同批样本 `0c485d9c` 共享同一 C2 服务器），具体地域分布、感染量与涉案金额原文未披露。
* **涉事软件与样本**：
  * **恶意家族**：`AhMyth`（开源 Android 远控）
  * **原始交付文件名 / 显示名**：`hhh.apk` / `AhMyth`
  * **包名与目标版本**：`ahmyth.mine.king.ahmyth`（原档案记载 `SDK 23`）
  * **签名证书**：`META-INF/SSS.RSA`（原档案记载自签证书 Subject 全部 6 个字段均敷衍填写为 `1`：`CN=1, OU=1, O=1, L=1, ST=1, C=1`）
  * **C2 服务器**：`hxxp://182[.]92[.]96[.]11:42474?model=`（明文 HTTP 裸 IP 高端口直连）
  * **高危权限（15 项，零无障碍/设备管理器/VPN 声明）**：`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_FINE_LOCATION`、`READ_PHONE_STATE` 等
  * **文件体积与哈希**：APK 体积 `269,899` 字节（内含单个 `classes.dex`，约 `507,224` 字节）；APK SHA-256 `cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd`；加密归档包 SHA-256 `93d87a36e33964b03183f9aa380c276eee83108af9e505402611fa7582433a9b`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_cdd0d2e6639b_cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_cdd0d2e6639bfb11.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与侧载投递

* **行为序列与强迫交互**：
  1. 攻击者基于开源远控套件 `AhMyth` 直接构建极简安装包 `hhh.apk`（`269,899` 字节），保留默认开源包名 `ahmyth.mine.king.ahmyth` 与显示名 `AhMyth`。
  2. 安装包使用全 `1` 敷衍自签证书（`CN=1, OU=1, O=1, L=1, ST=1, C=1`）签名后，通过非官方应用商店的侧载渠道向受害设备投递安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内权限请求与免无障碍放行

* **行为序列与强迫交互**：
  1. 样本安装启动后，在 `AndroidManifest.xml` 中不声明 `AccessibilityService`、设备管理员或 VPN 服务，规避基于无障碍服务特征的检测。
  2. 应用基于 `SDK 23` 兼容性模型直接索取 15 项常规与隐私权限，覆盖短信收发（`READ_SMS`、`SEND_SMS`）、通讯录（`READ_CONTACTS`）、通话记录（`READ_CALL_LOG`）、相机（`CAMERA`）、麦克风录音（`RECORD_AUDIO`）、精确定位（`ACCESS_FINE_LOCATION`）与电话状态（`READ_PHONE_STATE`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：C2 上线与后台全量间谍监控

* **行为序列与强迫交互**：
  1. 权限就绪后，木马在无明显前台交互的情况下长期驻留后台。
  2. 木马向硬编码的明文裸 IP 端点 `hxxp://182[.]92[.]96[.]11:42474?model=` 上报设备型号并建立控制连接，持续执行环境录音、静默拍照、地理位置跟踪以及短信和通话记录外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单权限与零无障碍配置**：`AndroidManifest.xml` 实测声明 15 项权限，包含 `READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CAMERA`、`RECORD_AUDIO`、`ACCESS_FINE_LOCATION`、`READ_PHONE_STATE` 等高敏隐私权限，`AccessibilityService` 及 `BIND_ACCESSIBILITY_SERVICE` 声明数为零。
* **单 DEX 与明文 C2 硬编码**：样本未采用商业加壳器，仅含单个 `classes.dex`（约 `507,224` 字节）；静态字符串直接提取硬编码明文 C2 端点 `hxxp://182[.]92[.]96[.]11:42474?model=` 及常规登录类关键词（如 `login`、`password` 等），未做域名或参数加密。
* **畸形自签证书与基础设施复用**：APK 内含证书文件 `META-INF/SSS.RSA`（原档案记载证书 Subject 六项均填为 `1`）；其明文 C2 地址及 `42474` 端口与同日捕获的另一 `AhMyth` 实样（SHA-256 `0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed`）完全一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2025-09-13`），SHA-256：`cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd`
  * 本地解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_cdd0d2e6639bfb11.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_cdd0d2e6639b_cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd.zip`
