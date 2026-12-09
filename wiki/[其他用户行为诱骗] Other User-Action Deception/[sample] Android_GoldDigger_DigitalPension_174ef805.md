# [sample] GoldDigger/GoldFactory 伪装电子政务养老金应用 Digital Pension 借 49 项权限与无障碍窃密案（174ef805）

* **攻击类型**：Android 移动银行木马（`GoldDigger` / `GoldFactory` 家族）· 冒充政府电子政务养老金客户端 `Digital Pension`，以政务福利注册流程为诱饵诱导用户开启无障碍服务、悬浮窗与设备管理器等 49 项高危权限，配合 `libdpt` 加壳与随机化原生库对抗静态检测，进而窃取网银凭据、银行卡信息及短信验证码。
* **活跃时间与地区**：2025–2026 年（捕获自 `MalwareBazaar` 在野样本库；与东南亚及拉美同波次政务、民航换皮样本共享同一套 `GoldFactory` 自动化构建产线，原档案未披露该单包具体目标国别、感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用名称**：`Digital Pension`（冒充电子政务养老金服务端）
  * **包名与运行环境**：`com.bnb.csumcf.yihi.iig`（`SDK 32`，体积 `16,678,404` 字节，包内共 `1,079` 个条目，单 DEX 结构）
  * **签名证书指纹**：原归档记录为团伙标志性构建器模板 `Common Name: Th, Organizational Unit: 42146bb9b2ea4c61bee7740fba02bac9, Organization: 42146bb9b2ea4c61bee7740f..., C=50`（APK 内签名文件为 `META-INF/42146BB9.RSA`）
  * **加壳与高危权限**：`libdpt` 加固保护（`badpack=False`）及随机命名原生库；Manifest 声明 `49` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 与 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS`
  * **SHA-256**：`174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_174ef805f089_174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_174ef805f0890438.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\174ef805f0890438\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒电子政务养老金应用 `Digital Pension` 投放侧载包

* **行为序列与强迫交互**：
  1. 攻击团伙使用自动化换皮构建器生成四段随机化包名 `com.bnb.csumcf.yihi.iig`，并将桌面展示名称伪装为电子政务养老金应用 `Digital Pension` 投放侧载安装。
  2. 样本使用与同批印尼税务 `M-Pajak`（`704b519e`）完全同构的 `CN=Th` + 32 位十六进制哈希证书模板签名，并在包内集成 `libdpt` 壳与随机命名原生库以阻碍静态分析。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名】**
> * `"Digital Pension"`（直译：数字养老金）

#### 阶段 2：借政务福利注册诱导应用内交互与凭据初采

* **行为序列与强迫交互**：
  1. 用户点击启动后，木马以“政务养老金福利注册与账号核验”作为前端交互场景引导操作，其资源字符串中已命中 `login` 与 `cvv` 凭据采集关键词。
  2. 由于单 DEX 载荷受 `libdpt` 加壳覆盖，具体启动页及注册表单渲染逻辑在运行期脱壳后展开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端注册或登录页面的具体逐字话术（静态资源串命中 `login` 与 `cvv`）。

#### 阶段 3：申报 49 项高危权限并诱导开启无障碍与设备管理器

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中共计声明 `49` 项权限，重点请求无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）、设备管理器（`BIND_DEVICE_ADMIN`）以及短信收发权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）。
  2. 受害者在政务注册流程引导下依次授出无障碍控制、悬浮窗及防卸载设备管理权限，为后续跨应用交互窃密与短信拦截打开通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段权限引导界面的具体逐字话术。

#### 阶段 4：窃取网银凭据、卡密信息与身份/短信验证码

* **行为序列与强迫交互**：
  1. 获权后，木马结合无障碍服务、悬浮窗及短信读取/接收能力，窃取受害者的网银登录凭据、银行卡 `CVV` 安全码及身份信息，并同步截获一次性短信验证码完成金融盗刷。
  2. 注：因样本未见本地 HTML 资产（`html_assets` 为空）且单 DEX 经 `libdpt` 加壳保护，动态界面呈递与远控回传链路需在运行期脱壳捕获核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段运行期动态呈现的界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨国政务同源证书模板**：原归档记录该样本采用 `CN=Th` 搭配 32 位十六进制随机字符串 `OU`/`O`/`L`/`ST` 与 `C=50` 的团伙生成器签名指纹（`META-INF/42146BB9.RSA`），与同波印尼税务 `M-Pajak`（`704b519e`）及拉美 `LATAM Airlines`（`ecc66932`）完全同构，证明黑产产线批量换皮多国政务及民生品牌。
* **`libdpt` 加壳与高危清单轮廓**：APK 体积 `16,678,404` 字节，包含 `1,079` 个条目、单 `classes.dex` 结构，`badpack=False`，命中 `libdpt` 加固及随机命名原生库；Manifest 显式命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 与 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS`，资源字符串命中 `login`、`cvv`。
* **静态分析边界**：在未脱壳的静态取证阶段，单 `classes.dex` 受 `libdpt` 覆盖导致业务 DEX 字节流、证书主体全量字段、本地 HTML 覆盖层及外部 C2 URL 均未在明文静态摘要中展开，具体凭据表单与远端通信行为需待运行期解密核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据 `MalwareBazaar` 样本池实样静态分析及关联母事件 `GoldDigger` / `GoldFactory` 系列档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger-GoldFactory` · `Digital Pension`）**
    * 完整 SHA-256：`174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_174ef805f089_174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_174ef805f0890438.apk`
    * 本地落盘实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\174ef805f0890438\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\174ef805f0890438fdc41667da89739812742c7321b578734cf7520b6a1c8c87.zip`
