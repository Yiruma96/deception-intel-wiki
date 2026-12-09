# [sample] Windows_202601_QakBot_NDAAgreements_UTF16Spaced_FakeMicrosoftDomain_FdpMSI_URL_ecbae8b8（QakBot 保密协议主题 UTF-16LE URL 快捷方式：仿冒微软域与 RLO 倒序扩展名远程加载链）

* **攻击类型**：其他用户行为诱骗（法务保密协议诱饵、UTF-16LE 宽字符静态规避与远程共享 MSI 加载 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-01-20 首次捕获（MalwareBazaar 收录，标签 `Quakbot`；原文件名含时间戳 `2026-01-17-06-50-28`） · 面向企业法务与商务办公人员；具体受害地域、感染量及涉案金额原档案未披露 · 样本体积 `478` 字节
* **涉事软件与样本**：
  * **交付载体与伪装外观**：原档案记录原始交付文件名 `NDA_Agreements_2026-01-17-06-50-28.pdf.url`（InternetShortcut `.url`，`478` 字节，UTF-16LE BOM `FF FE` 编码）；`IconFile` 指向 `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`（`IconIndex=11`）呈现 PDF 关联图标
  * **混淆域名与字符伪装（已去活）**：视觉仿冒微软域名 `microsoft[.]com-app[.]cc`；目标路径 `file:\\microsoft[.]com-app[.]cc\download\6f14\NDA_Agreements\u202efdp.msi` 内嵌 Unicode 右向至左覆盖符（RLO `U+202E`）将扩展名区域视觉倒置
  * **恶意家族**：`QakBot`（`QakBot-UTF16Spaced-URL`）
  * **SHA-256**：`ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c`（加密归档 ZIP SHA-256：`1b5f77e7c9c65e05ba94f179cc15a6ffebaf308280923debcc90ed46e58c61da`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-UTF16Spaced-URL_ecbae8b89541_ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-UTF16Spaced-URL_ecbae8b8954107b4.url`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：企业保密协议诱饵投递与 Edge PDF 图标伪装

* **行为序列与强迫交互**：
  1. 攻击者以带有日期流水号的企业法务文件名 `NDA_Agreements_2026-01-17-06-50-28.pdf.url` 投递恶意互联网快捷方式，利用保密协议签署与审阅场景诱导收件人双击打开。
  2. 样本内部设定 Microsoft Edge 的 PDF 图标索引（`IconIndex=11`），并在目标文件名中嵌入 `U+202E` 字符，制造类似 PDF 文档的视觉错觉。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与解码后目标命名（提取自本地 UTF-16LE 实样）】**
> * 交付文件名：`"NDA_Agreements_2026-01-17-06-50-28.pdf.url"`（英语：“保密协议_2026-01-17-06-50-28.pdf.url”）
> * 远程目标名：`"NDA_Agreements[U+202E]fdp.msi"`（借 Unicode 控制符倒置显示顺序以仿冒 `.pdf` 视觉效果）

#### 阶段 2：UTF-16LE 宽字符编码绕过浅层网关文本扫描

* **行为序列与强迫交互**：
  1. 整个 `.url` 文件以 `FF FE`（UTF-16LE BOM）编码存储，使每字节字符间插有 `0x00`，令仅基于单字节 ASCII/UTF-8 正则匹配的网关和文本提取器无法检出内嵌外链。
  2. 双击执行时，Windows Shell 原生兼容并解码 UTF-16LE 格式的 `[InternetShortcut]` 配置节，直接触发目标跳转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跳转仿冒微软域名远程共享路径加载 MSI

* **行为序列与强迫交互**：
  1. 快捷方式通过 `file://` UNC 协议直接指向视觉混淆域 `microsoft[.]com-app[.]cc` 的共享下载目录，诱导用户对 `microsoft.com` 前缀产生品牌误信。
  2. 经 WebDAV/SMB 远程共享直接引用并拉起远端 `.msi` 安装包，交由系统安装器执行，绕开浏览器显式下载告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：植入 `QakBot` 初始访问载荷（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 依据原档案及来源池标签（`Quakbot`），远程加载的 MSI 用于部署初始访问后门与后续载荷投递链。
  2. 静态边界说明：本地 `478` 字节 `.url` 实样经 UTF-16LE 解码后可完整实证编码规避、伪微软域及 `U+202E` 混淆名；远端 `.msi` 载荷位于外部共享路径，未内置于本地归档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-16LE 快捷方式与视觉欺骗结构锚点（提取自本地 `.url` 实样）**：
```text
Container       : Windows InternetShortcut (.url), 478 bytes, UTF-16LE BOM (FF FE)
Icon Masquerade : msedge.exe, IconIndex=11
Target Scheme   : URL=file:\\microsoft[.]com-app[.]cc\download\6f14\NDA_Agreements[U+202E]fdp.msi
Evasion Layer   : 宽字符编码规避单字节字符串扫描 + 域名品牌前缀混淆 + RLO 字符视觉倒序
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：叠加“UTF-16LE 编码掩蔽 + 品牌相似域 UNC 共享引用 + Unicode RLO 扩展名视觉欺骗”，在不包含任何复杂代码的前提下击穿浅层字符网关规则并诱导直接远程安装。
  * **防御缓解措施**：在邮件网关与终端检测器中强制启用 UTF-16/UTF-8 归一化解码；禁止未知外网主机发起 SMB/WebDAV（`file://` UNC）加载可执行安装包，并阻断文件名含 Unicode 双向控制符（如 `U+202E`）的附件投递。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c/](https://bazaar.abuse.ch/sample/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c/)
  * **SHA-256**：`ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c`（加密归档 ZIP SHA-256：`1b5f77e7c9c65e05ba94f179cc15a6ffebaf308280923debcc90ed46e58c61da`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-UTF16Spaced-URL_ecbae8b89541_ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-UTF16Spaced-URL_ecbae8b8954107b4.url`
  * **关联本地历史归档路径**：[ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.url](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ecbae8b8954107b4/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.url)；[ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ecbae8b8954107b4dd2e082628eb10e6454cfe600b7b6e6dec1f051aa5f3198c.zip)
