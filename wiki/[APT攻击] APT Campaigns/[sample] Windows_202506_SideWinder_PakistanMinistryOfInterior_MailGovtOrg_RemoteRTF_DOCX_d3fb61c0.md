# [sample] 南亚 SideWinder 2025-06 冒充巴基斯坦内政部公文 DOCX 远程模板注入实样（110,Ministry of Interior, New framework.docx）

* **攻击类型**：APT 定向鱼叉攻击 · 零宏 DOCX 外部远程模板注入（冒充政府部委红头公文经 `document.xml.rels` 远程拉取恶意 RTF 漏洞载荷）
* **活跃时间与地区**：2025-06-22（首次捕获/归档） · 南亚地区（巴基斯坦，归属南亚活跃 APT 组织 SideWinder；该组织在 2025-06 至 2026-11 期间跨四阶段连续仿冒巴基斯坦内政部、巴总理府、巴通信部及尼泊尔外交部） · 原文未披露具体发案数、感染量或受害机构名单
* **涉事软件与样本**：伪装内政部公文 `110,Ministry of Interior, New framework.docx`（OOXML 容器，`15,990` 字节 / `15.9 KB`，样本库解包落盘扩展名记为 `.doc`） · 威胁组织/家族标签 `SideWinder`（`SideWinder-MOI-RemoteTemplate-DOCX`） · 远程模板关系路径 `word/_rels/document.xml.rels` · 仿冒域名与远程模板 URL `hxxps://interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`（同类跨年变种仿冒域名包括 `pmo-gov-pk[.]snagdrive[.]com`、`www-communications-gov-pk[.]fetchdrive[.]org`、`mofa-gov-np[.]donwloaad-file[.]org`） · 关联事件 `[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]` · SHA-256：`d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-MOI-RemoteTemplate-DO_d3fb61c0211b_d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-MOI-RemoteTemplate-DO_d3fb61c0211bd379.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充巴基斯坦内政部红头编号通告定向投递

* **行为序列与强迫交互**：
  1. 南亚活跃 APT 组织 `SideWinder` 冒充巴基斯坦内政部（Ministry of Interior）红头编号政策公文，构造命名为 `110,Ministry of Interior, New framework.docx`（15,990 字节）的零宏 DOCX 诱饵文档并定向投递。
  2. 该文档内部不包含任何 VBA 宏代码，借常规无宏政府公文形态规避针对宏文档的邮件网关拦截与用户警觉。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"110,Ministry of Interior, New framework.docx"`（“110，内政部，新框架.docx”；原文未披露文档正文或邮件话术）

#### 阶段 2：打开零宏 OOXML 文档触发外部远程模板请求

* **行为序列与强迫交互**：
  1. 受害者使用 Microsoft Word 打开该 `PK` 压缩格式的 OOXML 容器文档（共包含 16 个 ZIP 条目）。
  2. Word 解析压缩包内关系文件 `word/_rels/document.xml.rels`，自动向伪造政府子域发起外部模板拉取请求：`hxxps://interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默加载远程 `Profile.rtf` 触发漏洞并植入间谍载荷

* **行为序列与强迫交互**：
  1. Word 静默下载并渲染远端返回的 `Profile.rtf`，触发二阶段文档漏洞加载 `SideWinder` 间谍载荷。
  2. 纵向关联显示，`SideWinder` 在 2025-06（巴内政部 `interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`）、2025-10（巴总理府 `pmo-gov-pk[.]snagdrive[.]com`）、2025-12（巴通信部 `www-communications-gov-pk[.]fetchdrive[.]org`）与 2026-11（尼泊尔外交部 `mofa-gov-np[.]donwloaad-file[.]org`）四个阶段持续高度工业化复用同一“零宏 DOCX 外部 RTF 模板注入”攻击链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与远程模板注入特征（实样 `d3fb61c0...doc`，`15,990` 字节）**：
  * **容器结构**：文件魔数为 `PK` 开头的标准 OOXML（ZIP）文档容器，共含 `16` 个 ZIP 条目（原始诱饵文件名为 `.docx`，样本库解包存储扩展名为 `.doc`），无任何 VBA 宏流。
  * **压缩封装隐藏外部 URL**：恶意远程模板指向定义在 ZIP 压缩条目 `word/_rels/document.xml.rels` 内（`hxxps://interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`），因 OOXML 经过 deflate 压缩，直接对容器原始二进制字节做平面字符串扫描无法直接命中明文 URL，必须解压解析 `.rels` 关系文件方可提取。
  * **跨年机构仿冒域名模式**：各代变种统一采用 `<部委>-gov-<国别>` 前缀子域配合近似官方托管域名（如 `mail-govt[.]org`、`snagdrive[.]com`、`fetchdrive[.]org`、`donwloaad-file[.]org`）增强伪装可信度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于原样本归档记录及本地实样静态取证整理，关联事件档案 `wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · 完整 SHA-256：`d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-MOI-RemoteTemplate-DO_d3fb61c0211b_d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-MOI-RemoteTemplate-DO_d3fb61c0211bd379.doc`
  * 语料库离线归档路径：[d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d3fb61c0211bd379/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc)、[d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d3fb61c0211bd379/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip)
