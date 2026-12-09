# [sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜 BlueNoroff 假比特币研报应用 HiddenRisk 样本剖析）

* **攻击类型**：APT 定向钓鱼与端侧恶意载荷投递（macOS）· 伪装加密行业研究报告 `.app` 阅读器、以真 PDF 分心掩护并具备原生弹窗及外联下载能力
* **活跃时间与地区**：2024 年末 SentinelOne 披露（2024–2025 HiddenRisk 行动）；定向针对加密货币与金融行业目标（单包实样档案，原文未披露具体发案数与涉案金额）
* **涉事软件与样本**：
  * **伪装应用**：`Hidden Risk Behind New Surge of Bitcoin Price.app`（外层归档 `HiddenRisk.zip`，SHA-256 `747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6`）
  * **落盘内层二进制**：`growth`（体积 `5,337,372` 字节，Mach-O 64-bit `x86_64`，导入符号 149 个，字符串与签名表已在内层二进制中剥离）
  * **外部情报披露证书与 C2**（未在剥离后的内层 `growth` 二进制证书表中体现）：`Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)`、`codesign_id=Education.LessonOne`、回连 URL `matuaner[.]com/kgtjixwidu`
  * **恶意家族**：`HiddenRisk-BlueNoroff`
  * **SHA-256**：`bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenRisk-BlueNoroff_bd2aa5805b76_HiddenRisk.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenRisk-BlueNoroff_bd2aa5805b76f272.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密研报诱饵定向投递

* **行为序列与强迫交互**：
  1. 攻击者以加密货币市场分析为主题，构造伪装成研报文档的 macOS 应用程序 `Hidden Risk Behind New Surge of Bitcoin Price.app`，面向加密行业从业者定向投递。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用文件名】**
> * `"Hidden Risk Behind New Surge of Bitcoin Price.app"`（“比特币价格新一轮飙升背后的隐藏风险.app”）

#### 阶段 2：签名信任掩护与真实 PDF 分心展示

* **行为序列与强迫交互**：
  1. 据公开安全情报披露，外层 `.app` 滥用关联企业证书 `Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)`（签名标识 `Education.LessonOne`）通过系统信任校验（注：本地解包的内层 `growth` 二进制 `signed=false`，证书元数据未保留在该内层文件中）。
  2. 用户双击打开后，载荷从 Google Drive 拉取并打开一份真实的加密研究 PDF 文档，借正常阅读体验消除用户疑虑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对话或页面文本。

#### 阶段 3：原生系统风格弹窗能力触发

* **行为序列与强迫交互**：
  1. 内层二进制 `growth` 静态导入 `_CFUserNotificationDisplayAlert` 接口，具备在 macOS 桌面直接弹出原生系统风格提示或交互对话框的能力。
  2. 由于该二进制已完全剥离明文字符串表，具体弹窗提示文案与按钮文本无法从本地二进制静态还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（内层二进制静态字符串已剥离）。

#### 阶段 4：环境探测、外部载荷拉取与持久化

* **行为序列与强迫交互**：
  1. `growth` 通过 `_sysctlbyname` 获取系统与硬件环境指纹，并调用 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform` 发起 HTTP 网络交互（公开情报指明其回连 `matuaner[.]com/kgtjixwidu`）。
  2. 结合 `_posix_spawn`、`_popen` 与 `_dlopen` 执行子进程命令与动态加载后续模块；在 BlueNoroff 关联行动中配合 `zshenv` 或 `LaunchAgent` 实现持久化驻留（内层 `growth` 静态层面未直接见持久化脚本字符串）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件魔数与剥离特征**：落盘主载荷 `growth` 体积 `5,337,372` 字节，文件头魔数为 `cffaedfe07000001`（Mach-O 64-bit 小端，`cputype=0x01000007` 即 `x86_64`）；包含 149 个符号，明文 URL、证书及高价值字符串均已剥离且 `signed=false`。
* **关键导入符号实证**：
  * 原生界面交互：`_CFUserNotificationDisplayAlert`（CoreFoundation 原生对话框接口）。
  * 网络通信传输：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`。
  * 执行与指纹采集：`_posix_spawn`、`_popen`、`_dlopen`、`_sysctlbyname`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为本地单包实样剖析，关联母事件档案：`[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md`）
* **真实下载样本**：
  * **来源池**：`ObjectiveSee_Local`
  * **落盘二进制 SHA-256**：`bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`（所属归档 `HiddenRisk.zip` SHA-256：`747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenRisk-BlueNoroff_bd2aa5805b76_HiddenRisk.zip`
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenRisk-BlueNoroff_bd2aa5805b76f272.bin`
  * **本地归档实测路径**：[growth](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd2aa5805b76f272/growth)
