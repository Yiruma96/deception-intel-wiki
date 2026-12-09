# [sample] Windows 2025-10 南亚 SideWinder 冒充巴基斯坦总理办公室 Digital Pakistan vision.docx（伪造 pmo-gov-pk[.]snagdrive[.]com 远程加载 Font_Updates.rtf 实样）

* **攻击类型**：Windows 定向鱼叉攻击 · 零宏 OOXML 远程模板注入（Remote Template Injection）与远程 RTF 漏洞利用链
* **活跃时间与地区**：2025-10-27 捕获 · 南亚 / 巴基斯坦（定向针对巴基斯坦高端政务与通信部门；与 2025-12 巴通信部样本 `30be03d9` 及 2026-11 尼泊尔外交部样本 `07213fea` 构成跨年度同系伪政府子域远程模板注入序列）· 单包实样体积 `41,143` 字节（41.1 KB）
* **涉事软件与样本**：恶意组织 `SideWinder`（家族标签 `SideWinder-PMO-RemoteTemplate-DOCX`）；伪装载体为 Microsoft Word 文档（原始诱饵文件名 `Digital Pakistan vision.docx`，样本归档扩展名为 `.doc`，文件头实为 OOXML ZIP 容器）；仿冒机构：巴基斯坦总理办公室（Prime Minister's Office，`pmo.gov.pk`）；仿冒域名与远程模板 URL：`hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`；SHA-256：`99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-PMO-RemoteTemplate-DO_99ed9f44a02a_99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-PMO-RemoteTemplate-DO_99ed9f44a02a3549.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：国家级战略文档伪装与鱼叉投递

* **行为序列与强迫交互**：
  1. `SideWinder` 组织面向巴基斯坦高端政务与通信部门定向投递名为 `Digital Pakistan vision.docx` 的诱饵文档。
  2. 文档伪装为巴基斯坦总理办公室（Prime Minister's Office，`pmo.gov.pk`）下发的国家级战略政策文件，利用高层政务题材诱导目标人员打开阅读。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文档标题】**
> * `"Digital Pakistan vision.docx"`（《数字巴基斯坦愿景》政务战略文件诱饵）

#### 阶段 2：零宏打开与仿冒总理府域名静默拉取

* **行为序列与强迫交互**：
  1. 文档内部完全不包含 VBA 宏，并封装 EMF 图像用于展示正文视觉内容，以此绕过邮件网关与终端对带宏文档的拦截。
  2. 受害者双击打开文档瞬间，Microsoft Word 自动解析 `word/_rels/document.xml.rels` 中的外部模板关系，静默向仿冒巴总理府子域 `pmo-gov-pk[.]snagdrive[.]com` 发起请求，拉取伪装成字体更新的远程 RTF 文件 `Font_Updates.rtf`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程 RTF 漏洞触发与 SideWinder 后门植入

* **行为序列与强迫交互**：
  1. Word 在后台完成 `Font_Updates.rtf` 的下载并立即加载解析，无需受害者点击“启用宏”即可触发 RTF 漏洞利用链。
  2. 漏洞触发后在目标主机静默植入 `SideWinder` 远控后门，开展持久化驻留与情报窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与文件扩展名特征**：
  * 实样体积 `41,143` 字节，文件头魔数为 `50 4b 03 04`（PK/OOXML ZIP 容器），共包含 `19` 个 ZIP 条目；在样本归档中虽标注 `.doc` 扩展名，底层实为标准 DOCX/OOXML 容器结构。
* **外部模板注入与域名仿冒特征**：
  * 文档采用零宏结构封装 EMF 图像，在 `word/_rels/document.xml.rels` 中隐藏外部模板链接：
    `hxxps://pmo-gov-pk[.]snagdrive[.]com/17441/1/38669/2/32/0/0/m/files-8e4de920/Font_Updates[.]rtf`
  * 攻击者采用 `<政府缩写>-gov-<国别>` 短横线拼接子域（`pmo-gov-pk[.]snagdrive[.]com`）视觉仿冒官方域 `pmo.gov.pk`，并将下一阶段恶意 RTF 载荷命名为 `Font_Updates.rtf` 以降低网络流量层异常感。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （原文未附外部网页报告链接，本档案依据关联事件主线及本地样本静态分析整理）
* **真实下载样本**：
  * MalwareBazaar（`SHA-256`）：[`99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0`](https://bazaar.abuse.ch/sample/99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0/)
  * 本地样本总库（原始归档）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-PMO-RemoteTemplate-DO_99ed9f44a02a_99ed9f44a02a3549d60c58233f793622319ed4d08d2c1c8d6fd17fcb06afa8c0.zip`
  * 本地样本总库（解压载荷）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-PMO-RemoteTemplate-DO_99ed9f44a02a3549.doc`
