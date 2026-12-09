# [sample] Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）

* **攻击类型**：Windows 定向鱼叉攻击 · 零宏 OOXML 远程模板注入（Remote Template Injection）与远程 RTF 漏洞利用链
* **活跃时间与地区**：2025-12-11 捕获 · 南亚 / 巴基斯坦（精准针对巴基斯坦中央部委、政界与公务员群体；与第 49 波 2026-11 伊朗旅行通告 `07213fea` 形成跨年度持续武器化对照）· 单包实样体积 `15,933` 字节（15.9 KB）
* **涉事软件与样本**：恶意组织 `SideWinder`（家族标签 `SideWinder-RemoteTemplate-DOCX`）；伪装载体为 Microsoft Word 文档（原始诱饵文件名 `Brief National Initiative for New Provinces.docx`，样本归档扩展名为 `.doc`，文件头实为 OOXML ZIP 容器）；仿冒机构：巴基斯坦联邦通信部长办公室（`Office of the Federal Minister for Communications, Government of Pakistan`，官网 `www.communications.gov.pk`）；仿冒域名与远程模板 URL：`hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`；SHA-256：`30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-RemoteTemplate-DOCX_30be03d9709a_30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-RemoteTemplate-DOCX_30be03d9709a15d6.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中央部委政策简报伪装与鱼叉投递

* **行为序列与强迫交互**：
  1. `SideWinder` 组织面向巴基斯坦政界与中央部委公务员定向投递名为 `Brief National Initiative for New Provinces.docx` 的诱饵文档。
  2. 文档正文制作考究，冒充“巴基斯坦联邦通信部长办公室”起草的新省行政区划改革政策简报，利用高度贴合时政议程的部委公文诱导目标查阅。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文档标题与正文署名文案】**
> * `"Brief National Initiative for New Provinces.docx"`（《国家新省倡议简报》）
> * `"Proposed Formation of New Provinces — Office of the Federal Minister for Communications Government of Pakistan"`（拟议组建新省份——巴基斯坦政府联邦通信部长办公室）

#### 阶段 2：零宏打开与仿冒通信部域名远程模板拉取

* **行为序列与强迫交互**：
  1. 该诱饵文档完全不含任何 VBA 宏，可绕过企业端侧与邮件网关的宏禁用及宏扫描策略。
  2. 受害者使用 Microsoft Word 打开文档瞬间，Word 自动读取 `word/_rels/document.xml.rels` 中的外部模板引用，静默请求仿冒巴基斯坦通信部官网 `www.communications.gov.pk` 的域名：`hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程 RTF 漏洞触发与 SideWinder 窃密载荷执行

* **行为序列与强迫交互**：
  1. Word 在后台完成远程 `Fontlayer.rtf` 的下载并立即加载解析，静默触发漏洞利用链。
  2. 随后在目标主机执行 `SideWinder` 窃密载荷，实现对巴基斯坦政务人员终端的隐蔽控制与情报收集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与文件特征**：
  * 实样体积 `15,933` 字节，文件头魔数为 `50 4b 03 04`（PK/OOXML ZIP 容器），共包含 `18` 个 ZIP 条目；在样本归档中扩展名为 `.doc`，底层实为标准 DOCX/OOXML 容器。
* **文档正文与远程模板注入指标**：
  * `word/document.xml` 内嵌高仿真政务抬头文本：
    `Proposed Formation of New Provinces — Office of the Federal Minister for Communications Government of Pakistan`
  * `word/_rels/document.xml.rels` 嵌入外部模板注入 URI：
    `hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`
  * 仿冒对抗手法：以多段短横线拼接子域 `www-communications-gov-pk[.]fetchdrive[.]org` 精准仿冒官网 `www.communications.gov.pk`，同时将恶意远程 RTF 伪装命名为字体文件 `Fontlayer.rtf`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （原文未附外部网页报告链接，本档案依据关联事件主线及本地样本静态分析整理）
* **真实下载样本**：
  * MalwareBazaar（`SHA-256`）：[`30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b`](https://bazaar.abuse.ch/sample/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b/)
  * 本地样本总库（原始归档）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder-RemoteTemplate-DOCX_30be03d9709a_30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip`
  * 本地样本总库（解压载荷）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder-RemoteTemplate-DOCX_30be03d9709a15d6.doc`
