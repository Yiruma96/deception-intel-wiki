# [sample] 2026-06 朝鲜 Kimsuky 轻量级过渡加载脚本（%TEMP%\aes.js 释放与凯撒混淆执行）

* **攻击类型**：APT 多阶段加载器（PowerShell 过渡加载脚本 + 凯撒移位参数混淆）
* **活跃时间与地区**：2026-06-16（首次捕获） · 朝鲜相关定向投递活动 · 单包本地实证样本（体积 `5,047` 字节）
* **涉事软件与样本**：样本文件 `c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.ps1` · 恶意家族 `Kimsuky (Emerald Sleet)` · 落地脚本 `%TEMP%\aes.js` · 网络指标 `hxxp://ryo[.]gamer[.]free/aes[.]js`（含 ROT13 串 `uggc://elb[.]tnzre[.]serr`） · SHA-256：`c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_c7a188ab2668_c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_c7a188ab266894b9.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游载体触发与脚本落地

* **行为序列与强迫交互**：
  1. 本样本为 `5,047` 字节的明文 PowerShell 过渡加载器，自身不含前端 UI 诱骗元素，依赖上游鱼叉邮件或快捷方式/CHM 载体触发启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：远程 JS 辅件拉取与动态临时文件生成

* **行为序列与强迫交互**：
  1. 脚本头部通过字符串拼接构造下载地址 `hxxp://ryo[.]gamer[.]free/aes[.]js`（正文中亦存在对应 ROT13 字符串 `uggc://elb[.]tnzre[.]serr`）。
  2. 将远程脚本下载落盘至 `%TEMP%\aes.js` 引入加密辅件逻辑，同时调用 `Get-RandomName` 生成 8 位随机字符作为临时工作名以规避固定文件名识别。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：凯撒移位解混淆与隐藏子进程派生

* **行为序列与强迫交互**：
  1. 脚本尾部对参数字符串执行 `+10`/`+14` 凯撒移位解码（例如将 `Tuppqz` 经 `+14` 移位解得 `Hidden`），并配合字符串拼接组装执行参数。
  2. 还原出 `-ExecutionPolicy Bypass`、`-WindowStyle Hidden` 与 `-EncodedCommand` 参数后，以隐藏窗口方式派生下一阶段 PowerShell 子进程执行加密主载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **凯撒移位模板与字符串切片**：脚本内置大小写字母模 26 移位循环还原命令行参数（关键切片特征包括 `'-Encode'+'dComman'+'d'`），与同月后续侦察脚本共享一致的混淆器结构。
* **跨引擎临时落盘**：通过写入 `%TEMP%\aes.js` 衔接脚本层加解密逻辑，再由隐藏参数的编码命令派生后续执行阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地独立捕获实样静态归档，无外部网页报告链接）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：https://bazaar.abuse.ch/sample/c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43/
  * SHA-256：`c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_c7a188ab2668_c7a188ab266894b9e7835d44ae4f118cf45901794f7052d1234df3390c284f43.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_c7a188ab266894b9.ps1`
