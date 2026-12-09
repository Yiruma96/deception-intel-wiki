# [sample] Windows_202602_Rhadamanthys_ForgedSig_BlogspotMultiSlash_JS_31030324（Rhadamanthys 假发票主题 JScript 下载器：伪造签名注释块与 Blogspot 多斜杠伪 PDF 载荷链）

* **攻击类型**：其他用户行为诱骗（双扩展名财务发票诱饵、伪造脚本签名注释块与可信博客平台载荷托管 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-02-25 首次捕获（MalwareBazaar 收录，标签 `js, Rhadamanthys`） · 面向企业财务与往来结算人员；具体受害地域、感染量及涉案金额原档案未披露 · JScript 样本体积 `97,514` 字节（`321` 行）
* **涉事软件与样本**：
  * **交付载体与伪装外观**：原档案记录原始交付文件名 `invoice-1637482117.pdf (53).js`（WSH JScript 脚本，体积 `97,514` 字节，文件头以 `////` 起头）；首尾包夹伪造的 Authenticode 脚本签名注释块 `// SIG // Begin signature block ... // SIG // End signature block`（内嵌 `SSL.com EV Root Certification Authority RSA R2` Base64 文本，非有效加密签名）
  * **托管平台与混淆外链（已去活）**：滥用 Google Blogspot 白域名 `hxxps://potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf`（插入 `11` 个连续斜杠并伪装 `.pdf` 尾缀）
  * **恶意家族**：`Rhadamanthys`（`Rhadamanthys-JS-Downloader`）
  * **SHA-256**：`31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07`（加密归档 ZIP SHA-256：`813a68fe33368414665696fc68ba988a4e1e72ba2ec59bf1a00ddd630d5cc5c8`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Rhadamanthys-JS-Downloader_31030324a813_31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Rhadamanthys-JS-Downloader_31030324a813c318.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双扩展名财务发票诱饵投递与伪签名头外观

* **行为序列与强迫交互**：
  1. 攻击者以带有发票编号的脚本 `invoice-1637482117.pdf (53).js` 投递恶意下载器，借双扩展名与对账催款心理诱导财务人员双击执行。
  2. 脚本首尾填充伪造的 `// SIG //` 签名注释块并附带常见根证书 Base64 文本，欺骗仅检验签名块标识是否存在而未做密码学验签的浅层检查。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与伪造脚本签名头（提取自本地 JS 实样）】**
> * 交付文件名：`"invoice-1637482117.pdf (53).js"`（英语：“发票-1637482117.pdf (53).js”）
> * 伪造签名块标识：`"// SIG // Begin signature block"`（内含伪造的 `"SSL.com EV Root Certification Authority RSA R2"` 证书 Base64 文本）

#### 阶段 2：`wscript.exe` 忽略伪签名注释并执行高混淆脚本

* **行为序列与强迫交互**：
  1. 双击触发 Windows 脚本宿主 `wscript.exe` 运行时，解释器将首尾 `// SIG //` 区域视作普通注释跳过，直接进入第 40 行逾 `73 KB` 的单行高混淆 JScript 函数。
  2. 脚本通过字符串数组解混淆组装 `ActiveXObject` 执行接口，并在触发后期调用脚本自身路径执行自删除以清除磁盘落地痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用 Blogspot 白域名与多斜杠路径拉取伪 PDF 载荷

* **行为序列与强迫交互**：
  1. 脚本文本通过无窗口系统解释器强制启用 TLS 1.2，向托管在可信公共博客平台 Google Blogspot 的远端地址发起内存级请求。
  2. 请求路径刻意注入 `11` 个连续斜杠（`///////////`）并以 `.pdf` 尾缀伪装为静态文档，同时依托白域信誉规避传统恶意域名黑名单与正则路径拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：无文件执行 `Rhadamanthys` 窃密载荷（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 依据原档案与来源池标签（`Rhadamanthys`），从 Blogspot 拉取的二阶段脚本直接在内存中转入执行，部署 `Rhadamanthys` 窃密程序采集浏览器凭据及助记词图片等资产。
  2. 静态边界说明：本地实样为 `97,514` 字节明文 JS 下载器，静态实证伪造签名注释、Blogspot 多斜杠 URL 与自删除行为；远端窃密载荷主体位于外部托管平台，未随单包本地存储。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪签名注释与白域下载结构锚点（提取自本地 `.js` 实样）**：
```text
Container       : WSH JScript (.js), 97,514 bytes, 321 lines, Header "////"
Forged Sign     : Lines 2-37 & 41-319 -> "// SIG // Begin/End signature block" (未通过真实加密验签)
Obfuscated Body : Line 40 (73,125 chars) -> 字符串表解混淆 + ActiveXObject + 自身脚本自删除
Abused WhiteURL : hxxps://potalgonabunbunsed[.]blogspot[.]com///////////i[.]pdf (11 连斜杠 + 假 .pdf 后缀)
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：组合“伪造 `// SIG //` 注释签名欺骗启发式放行 + 公共博客平台白域托管 + 连续冗余斜杠路径混淆”，在不注册专用 C2 域名的情况下完成无落地载荷拉取。
  * **防御缓解措施**：禁止邮件或压缩包投递的 `.js` 文件关联默认 `wscript.exe` 直接双击执行；校验脚本签名时必须强制验证 Authenticode 密码学签名链有效性；对脚本宿主派生 PowerShell 向公共博客平台请求并内存执行的链路实施行为阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07/](https://bazaar.abuse.ch/sample/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07/)
  * **SHA-256**：`31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07`（加密归档 ZIP SHA-256：`813a68fe33368414665696fc68ba988a4e1e72ba2ec59bf1a00ddd630d5cc5c8`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Rhadamanthys-JS-Downloader_31030324a813_31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Rhadamanthys-JS-Downloader_31030324a813c318.js`
  * **关联本地历史归档路径**：[31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/31030324a813c318/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.js)；[31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/31030324a813c318daf7b73cbbb2797942249198baf0f08cd5f96ccd8f551e07.zip)
