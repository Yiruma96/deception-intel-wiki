# [sample] 2026-11 朝鲜 Kimsuky 韩文体检报告诱饵 LNK 样本（건강검진.lnk）

* **攻击类型**：APT 鱼叉钓鱼与恶意快捷方式投递（Windows LNK 记事本图标伪装 + 无头控制台双层十六进制加载）
* **活跃时间与地区**：2026-11-09（首次捕获） · 韩国年度体检季语境 · 单包本地实证样本（体积 `7,541` 字节）
* **涉事软件与样本**：伪装文件 `건강검진.lnk` · 伪装图标 `notepad.exe` · 恶意家族 `Kimsuky (Emerald Sleet)` · 调用与落地组件 `conhost.exe`、`cmd`、`powershell`、`%APPDATA%\Microsoft\ioudhviseg.ps1` · C2 端点 `hxxp://bnmjko07ygbn[.]getenjoyment[.]net/setting[.]php?aaaaaa=<USERDOMAIN>&bbbbbb=<USERNAME>&cccccc=alpha` · SHA-256：`399cc61557f427e3e2712b5a2207dd4aadba90914f56563edc6dec61248cb15b` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_399cc61557f4_399cc61557f427e3e2712b5a2207dd4aadba90914f56563edc6dec61248cb15b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_399cc61557f427e3.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（年度体检季韩文诱饵投递）

* **行为序列与强迫交互**：
  1. 攻击者利用 11 月韩国职场与个人年度健康体检高峰期，投递名为 `건강검진.lnk` 的 `7,541` 字节快捷方式，并使用 `notepad.exe` 图标伪装普通文档通知。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名文案】**
> * `"건강검진.lnk"`（中文直译：“健康体检.lnk”）

#### 阶段 2：诱导打开与无黑框静默启动

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，调用 `C:\WINDOWS\System32\conhost.exe --headless cmd /c powershell -command ...`，彻底抑制传统命令行窗口闪现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双层十六进制解码与主机信息回传

* **行为序列与强迫交互**：
  1. 内联脚本先对 `$vhjudxsx` 执行首轮十六进制解码，还原第二层变量 `$QOIHODNPVodsgeaewf='24504f...'`。
  2. 二次解码后通过 `System.Net.WebClient.DownloadString` 向 `bnmjko07ygbn[.]getenjoyment[.]net/setting.php` 上报 `$env:userdomain` 与 `$env:username`，并将下载的二阶段脚本保存至 `%APPDATA%\Microsoft\ioudhviseg.ps1` 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制容器校验与静态可读性边界**：样本确认符合 Windows LNK 容器头部魔数（`4c000000011402…`，大小 `7,541` 字节）。在基础可打印字符串提取下仅输出 `7` 条字符串且未直接暴露明文 URL，静态层面具有高度不透明性；上述 `conhost --headless` 参数、双层十六进制解码与 `getenjoyment[.]net` 端点信息源自原归档的深度解包记录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地独立捕获实样静态归档，无外部网页报告链接）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：https://bazaar.abuse.ch/sample/399cc61557f427e3e2712b5a2207dd4aadba90914f56563edc6dec61248cb15b/
  * SHA-256：`399cc61557f427e3e2712b5a2207dd4aadba90914f56563edc6dec61248cb15b`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_399cc61557f4_399cc61557f427e3e2712b5a2207dd4aadba90914f56563edc6dec61248cb15b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_399cc61557f427e3.lnk`
