# [事件] 假冒免费在线PDF转换与合并网站窃密投毒（FBI Denver 2025预警）

* **攻击类型**：高危权限诱导 · 恶意软件分发与信息窃取（假冒免费在线文件转换与媒体下载工具投毒）
* **活跃时间与地区**：2025 年 3 月（FBI 丹佛外勤局 2025-03-07 发布预警，指出此类诈骗呈上升趋势） · 美国及全球网络用户（原文未披露具体受害人数或损失金额）
* **涉事软件与样本**：伪装为免费在线文档格式互转（`.doc` 与 `.pdf` 互转）、多图合并（多张 `.jpg` 合并为单个 `.pdf`）及 MP3/MP4 下载的欺诈站点、本地转换工具与浏览器扩展；关联载荷涵盖勒索软件（Ransomware）、信息窃密程序（Information Stealer）、木马（Trojan）、浏览器劫持程序（Browser Hijacker）、广告软件（Adware）及潜在不受欢迎程序（PUPs/Riskware）；Malwarebytes 披露涉事恶意域名（IOCs）包括 `Imageconvertors[.]com`（Phishing）、`convertitoremp3[.]it`（Riskware）、`convertisseurs-pdf[.]com`（Riskware）、`convertscloud[.]com`（Phishing）、`convertix-api[.]xyz`（Trojan）、`convertallfiles[.]com`（Adware）、`freejpgtopdfconverter[.]com`（Riskware）、`primeconvertapp[.]com`（Riskware）、`9convert[.]com`（Riskware）、`Convertpro[.]org`（Riskware）（原文未披露具体样本哈希或开发者信息）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费在线转换与下载工具引流

* **行为序列与强迫交互**：
  1. 全球网络犯罪分子搭建提供常见免费文件转换或媒体下载功能的欺诈站点，精准迎合用户将 `.doc` 转为 `.pdf`（及反向转换）、多张 `.jpg` 合并为 `.pdf` 或下载 MP3/MP4 的日常需求。
  2. 站点在表面上通常能够正常完成所宣称的文件转换或下载任务，以此消除用户戒心，甚至诱使受害者向朋友或同事推荐。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（欺诈网站功能宣称）】**
> * 站点宣称免费提供文档格式互转（如 `.doc` 转 `.pdf` 或反向转换）、多图合并（如多张 `.jpg` 合并为单个 `.pdf`）或 MP3/MP4 媒体下载服务。

#### 阶段 2：诱导上传敏感文档与后台静默刮取

* **行为序列与强迫交互**：
  1. 受害者向欺诈工具站提交包含个人或财务隐私的本地文件以执行转换。
  2. 攻击者后台在执行表面转换的同时，自动刮取上传文档中的敏感数据，涵盖个人身份信息（PII，含社会安全号 SSN、出生日期、电话号码等）、银行账户信息、加密货币资产信息（助记词、钱包地址等）、电子邮箱地址及密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导安装客户端/浏览器扩展或下载藏毒回传文件

* **行为序列与强迫交互**：
  1. **变体一（诱导下载本地软件）**：欺诈站点引导用户在设备上下载并安装专用转换工具，该安装程序即为恶意软件本体。
  2. **变体二（诱导安装浏览器扩展）**：站点推荐用户安装供后续使用的浏览器扩展程序，实为浏览器劫持程序与广告软件。
  3. **变体三（回传藏毒转换文件）**：在隐蔽性更高的手法中，网站虽返回已转换的目标文件，但文件内嵌恶意代码，任何打开该文件的设备均会自动下载并安装信息窃密木马或后门载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（工具与扩展安装诱导）】**
> * 欺诈站点鼓励用户下载本地转换工具以完成文件转换，或推荐安装一款便于日后持续使用的浏览器扩展程序。

#### 阶段 4：终端控权、凭据窃取与勒索收割

* **行为序列与强迫交互**：
  1. 隐藏载荷在受害者电脑落地执行，使攻击者获得设备访问权限，并持续窃取本机留存的 PII（含 SSN）、网银凭据、加密钱包信息、各类密码及可用于绕过多因素认证（MFA）的会话令牌（session tokens）。
  2. 多数受害者在设备被勒索软件加密或遭遇全面身份盗用前难以察觉已遭感染。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FBI Denver Warns of Online File Converter Scam - FBI](https://www.fbi.gov/contact-us/field-offices/denver/news/fbi-denver-warns-of-online-file-converter-scam)
  * [Warning over free online file converters that actually install malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/03/warning-over-free-online-file-converters-that-actually-install-malware)
