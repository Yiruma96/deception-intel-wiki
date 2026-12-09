# [sample] GoldDigger/GoldFactory 仿冒印尼税务总局 M-Pajak 借 49 项权限与无障碍窃密案（704b519e）

* **攻击类型**：Android 移动银行木马（`GoldDigger` / `GoldFactory` 家族）· 仿冒印度尼西亚税务总局官方应用 `M-Pajak`，以税务核验与报税办理为诱饵诱导用户开启无障碍服务、设备管理器与悬浮窗等 49 项高危权限，借助 `libdpt` 加壳及随机命名原生库规避静态分析，窃取网银账号、卡密与短信/人脸验证信息。
* **活跃时间与地区**：2025–2026 年（捕获自 `MalwareBazaar` 在野样本库；针对印度尼西亚税务及金融用户投放，与同波 `CORETAX`、`Digital Pension` 及 `LATAM Airlines` 共用同一自动化构建模板；原档案未披露该单包具体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用名称**：`M-Pajak`（冒充印度尼西亚税务总局官方报税应用）
  * **包名与运行环境**：`com.rzfjbz.vbo.xide.plua`（`SDK 32`，体积 `18,396,133` 字节，共 `1,095` 个条目，单 DEX 结构）
  * **签名证书指纹**：原归档记录为团伙生成器模板 `Common Name: Th, Organizational Unit: 22e4891f1b554fbc9ae1a180ffb72933, Organization: 22e4891f1b554fbc9ae1a180`（`C=50`，APK 内签名文件为 `META-INF/22E4891F.RSA`）
  * **加壳与原生库**：`libdpt` 加固保护（`badpack=False`），携带随机命名原生库 `libQTHjfQmn`、`libspMVUpzW`、`libWuFZwYrj` 等
  * **高危权限**：Manifest 声明 `49` 项权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 及短信收发权限
  * **SHA-256**：`704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_704b519e1ec9_704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_704b519e1ec950e5.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\704b519e1ec950e5\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼税务总局 `M-Pajak` 投放侧载包

* **行为序列与强迫交互**：
  1. 攻击团伙采用随机四段式包名 `com.rzfjbz.vbo.xide.plua` 与桌面显示名 `M-Pajak`，冒充印度尼西亚税务总局官方服务应用诱导纳税人下载侧载。
  2. 安装包使用与同批 `Digital Pension`（`174ef805`）完全一致的 `CN=Th` + 32 位哈希 + `C=50` 证书模板签名，并集成 `libdpt` 壳与随机命名原生库规避静态解析。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名】**
> * `"M-Pajak"`

#### 阶段 2：以报税核验名义诱导前端交互与凭据采集准备

* **行为序列与强迫交互**：
  1. 用户点击启动后，木马以“税务信息报送与纳税身份核验”作为诱饵推进操作流程；静态资源字符串中已命中 `login` 与 `cvv` 凭据采集关键词。
  2. 具体前端页面逻辑封存于 `libdpt` 加密载荷中，于运行期脱壳加载后展示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端报税或登录界面的具体逐字话术（资源串命中 `login`、`cvv`）。

#### 阶段 3：申请 49 项高危权限并诱导开启无障碍与设备管理器

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中共计申报 `49` 项权限，重点索取无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）、设备管理器（`BIND_DEVICE_ADMIN`）及短信收发权限。
  2. 应用以完成报税核验为由引导受害者开启无障碍控制权限及防卸载设备管理权限，为后续监听屏幕与拦截通信奠定基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段权限诱导弹窗的具体逐字话术。

#### 阶段 4：窃取网银账号、卡密与人脸/短信验证码

* **行为序列与强迫交互**：
  1. 获权后，木马结合无障碍服务、悬浮窗及短信收发权限，窃取受害者的网银账号凭据、`CVV` 卡密信息及人脸/短信验证码（原归档记录该行为模式与同波印尼税务样本一致）。
  2. 注：因单 `classes.dex` 受 `libdpt` 壳覆盖保护，运行期动态覆盖层及数据回传地址需通过脱壳或动态沙箱观测进一步核实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段动态呈现或远控下发的界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨地域同源证书与批量换皮**：原归档记录其证书采用 `CN=Th` + 32 位十六进制随机 `OU`/`O`/`L`/`ST` + `C=50` 模板（签名文件 `META-INF/22E4891F.RSA`），与泰国/东南亚主题 `Digital Pension`（`174ef805`）、印尼 `CORETAX` 及拉美 `LATAM Airlines`（`ecc66932`）完全同构，印证该黑产产线具备跨区域批量复制能力。
* **`libdpt` 加壳与随机化原生库**：APK 体积 `18,396,133` 字节、`1,095` 个条目、单 `classes.dex` 结构，`badpack=False`，命中 `libdpt` 加壳及随机命名 SO 库（`libQTHjfQmn`、`libspMVUpzW`、`libWuFZwYrj` 等）；Manifest 显式命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 与短信收发权限，资源串命中 `login`、`cvv`。
* **静态分析边界**：未脱壳状态下，`libdpt` 覆盖阻断了业务 DEX 控制流、应用标签字符串转储及证书主体全量字段在纯静态字节摘要中的展开，未见本地 HTML 覆盖资产或明文 URL，相关假表单与无障碍窃密交互需运行期脱壳后确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据 `MalwareBazaar` 样本池实样静态分析及关联母事件 `GoldDigger` / `GoldFactory` 系列档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger-GoldFactory` · `M-Pajak`）**
    * 完整 SHA-256：`704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_704b519e1ec9_704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_704b519e1ec950e5.apk`
    * 本地落盘实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\704b519e1ec950e5\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\704b519e1ec950e5f2145c49ac1e1f4d63b7fbd58600a352069193f871a16dbb.zip`
