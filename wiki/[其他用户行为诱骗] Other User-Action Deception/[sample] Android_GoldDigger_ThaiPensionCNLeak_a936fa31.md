# [sample] GoldFactory 仿冒泰国数字养老金应用 Digital Pension 的 Android 木马样本分析

* **攻击类型**：Android 假政务仿冒与高危权限窃密木马（无障碍服务滥用 + 悬浮窗与短信权限窃密）
* **活跃时间与地区**：2025–2026 年捕获（`MalwareBazaar_Live`）；面向泰国政务场景（仿冒泰国数字养老金应用 `Digital Pension`）
* **涉事软件与样本**：
  * **伪装应用名**：`Digital Pension`
  * **包名与编译目标**：`com.noltd.ldl.jbhds.ntfow`（`SDK 32`）
  * **恶意家族**：`GoldDigger-GoldFactory`
  * **签名证书**：`META-INF/051FE91D.RSA`（原档案记录证书主体为 `Common Name: Th, Organizational Unit: 051fe91d1e66430b8dc114f8438cc898, Organization: 051fe91d1e66430b8dc114f8`）
  * **高危权限（共 49 项）**：含 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW` 及短信收发权限
  * **样本哈希（SHA-256）**：`a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248`（体积 `16,588,292` 字节）
  * **本地归档路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_a936fa310870_a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_a936fa31087089df.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒泰国政务品牌诱导下载与侧载

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为泰国官方数字养老金应用 `Digital Pension`，使用随机化包名 `com.noltd.ldl.jbhds.ntfow` 进行侧载分发。
  2. 样本主清单共声明 49 项权限，涵盖无障碍服务、悬浮窗及短信收发能力，为后续设备接管与信息窃取提供权限基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无障碍服务授权与表单字段诱导

* **行为序列与强迫交互**：
  1. 样本在清单中注册 `BIND_ACCESSIBILITY_SERVICE` 与 `SYSTEM_ALERT_WINDOW`，引导受害者开启名为 `Digital Pension` 的无障碍服务。
  2. 原档案记录显示，其无障碍说明文字采用泰语描述，但在应用资源表 `account_no_number` 字段中却残留了简体中文密码/账号规则校验提示，同时资源字符串中命中 `login` 与 `cvv` 关键词。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务说明片段（泰语，原档案记录）】**
> * `"DigitalPensionคือแอพพลิเคชั่น..."`（DigitalPension 是一款应用程序……）
>
> **【资源表残留校验提示（简体中文，字段 `account_no_number`，原档案记录）】**
> * 「请输入6–12位，最少1个字母+数字组合」

#### 阶段 3：加壳隐藏与后台敏感信息窃取

* **行为序列与强迫交互**：
  1. 应用主 DEX 经 `libdpt` 加固并搭配随机命名原生库运行，屏蔽静态层对具体 UI 页面及交互逻辑的直接审计。
  2. 结合已核验的无障碍服务、悬浮窗及短信收发权限，样本具备在后台监听窗口状态、截获短信验证码及收集敏感输入数据的能力；因样本未包含独立 HTML 资产且 DEX 加固，前端凭据采集页面的具体样式未在纯静态边界内直接观测到。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与加壳对抗**：
  * APK 总体积 `16,588,292` 字节，包含 `1,079` 个归档条目及 `1` 个 `classes.dex`。
  * 检测到 `libdpt` 加固壳保护，原生库目录下包含 `libfhBNegva`、`libQqsvKJLs`、`libcYFemGyz` 等随机化命名的 `.so` 文件，用于对抗静态反编译与签名提取。
* **清单权限与资源特征**：
  * `AndroidManifest.xml` 共声明 49 项权限，静态命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW` 以及短信收发相关权限。
  * 资源字符串中存在 `login`、`cvv` 敏感标识；`html_assets` 为空（无内嵌本地 HTML 页面）。
  * 签名文件为 `META-INF/051FE91D.RSA`，原档案标注其具备 `CN=Th` 团伙签名特征（在纯静态元数据核验边界下，具体主体字段细节需进一步解包核对）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于原档案与本地实样的静态分析归档）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live`
  * SHA-256：`a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248`
  * 本地样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_a936fa310870_a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_a936fa31087089df.apk`（原解包路径：[a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a936fa31087089df/a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk)）
