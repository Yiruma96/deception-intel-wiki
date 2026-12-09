# [APT] Transparent Tribe（APT36）借失陷政务邮箱投递招标主题 ISO 镜像与 LNK 植入类 ObliqueRAT 事件

* **攻击类型**：APT 定向鱼叉邮件钓鱼（失陷合法政务邮箱投递 ISO 镜像 + 恶意 LNK + 内嵌批处理脚本；衍生同源波次涵盖多语种词典散文注释稀释 VBS 与自包含 OOXML 离线投放器）
* **活跃时间与地区**：2025 年初（1 月起）针对**印度政府机构与航空航天（Aerospace）行业**；2025 年下半年扩展至**阿富汗**目标；关联在野实样延续至 2025 年 10 月至 2026 年 3 月覆盖南亚国防与政企目标。归因组织：Check Point Research 以中等置信度归因于巴基斯坦背景 APT 组织 **Transparent Tribe（APT36）**。
* **涉事软件与样本**：
  * **核心载荷与家族**：类 `ObliqueRAT` 窃密木马（代码相似度高度重合 `ObliqueRAT`）、`CrimsonRAT`、`APT36-TransparentTribe`、`APT36-SelfContainedOLE-Excel`。
  * **鱼叉载体**：伪装合法政务采购征询的 `.iso` 光盘镜像附件（内含恶意 `.lnk` 快捷方式及批处理脚本）及航空航天主题 PDF 诱饵文档。
  * **关联本地已落盘实样**：
    1. `94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5`（`2026-02-13` 捕获，Windows `.lnk`，`2,535` B，`APT36 / CrimsonRAT`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36_(Transparent_Tribe_Crimson_94719581be16_94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip` 及 `payloads/APT36_(Transparent_Tribe_Crimson_94719581be164d57.lnk`）
    2. `d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87`（`2025-10-18` 捕获，`Pak_Afghan_War_Impact_on_Northern_Border_India.vbs`，`65,968` B，关联外部情报域 `zohmailcloud[.]com`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-TransparentTribe_d35f88dce5dc_d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip` 及 `payloads/APT36-TransparentTribe_d35f88dce5dcd7a1.vbs`）
    3. `26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f`（`2026-03-07` 捕获，自包含武器化 Excel OOXML `.xls`，`5,353,494` B；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-SelfContainedOLE-Excel_26b8ea7bb37f_26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip` 及 `payloads/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a.xls`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：失陷政务邮箱背书与“州警监控系统 RFI 招标”邮件投递

* **行为序列与强迫交互**：
  1. **劫持合法本地政府邮箱**：APT36 并非使用临时注册域名，而是直接利用**已被攻陷的印度地方政府合法邮箱账号**作为发信源，为后续钓鱼邮件赋予极高的身份可信度。
  2. **精准投递军警/航空航天采购主题附件**：向印度政府部门及航空航天工业实体发送鱼叉邮件，邮件主题精准拟定为某州警察局监控系统信息征询（RFI），附件携带恶意 `.iso` 光盘镜像（同期还辅以航空航天主题 PDF 诱饵文件）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题行】**
> * `"RFI for Surveillance Systems for [REDACTED] State Police"`（某州警察局监控系统信息征询招标书）
>
> **【关联波次地缘军政诱饵文件名】**
> * `"Pak_Afghan_War_Impact_on_Northern_Border_India.vbs"`（巴阿冲突对印度北部边境的影响）

#### 阶段 2：ISO 光盘镜像挂载与恶意 LNK / 衍生脚本诱导执行

* **行为序列与强迫交互**：
  1. **下载并自动挂载 ISO 镜像**：受害者基于发件方政府邮箱背书与“州警监控招标”业务相关性下载附件并打开 `.iso` 镜像，在 Windows 资源管理器中自动挂载为虚拟光驱以绕过部分邮件网关与 Mark-of-the-Web 限制。
  2. **双击镜像内恶意 LNK 触发批处理**：受害者双击镜像内的恶意 `.lnk` 快捷方式文件，快捷方式随即执行内嵌的批处理脚本（embedded batch scripts）。
  3. **同源演化载体补充（关联实样波次）**：在 2025 年 10 月至 2026 年 3 月的延续行动中，APT36 亦采用地缘冲突简报命名的 `.vbs` 脚本以及内嵌打包压缩对象的 5.35 MB 武器化 `.xls` 表格，在用户点击打开或启用宏后触发后续载荷释放。
* **真实诱骗原话 / 界面文案**：原文未披露 ISO 镜像内部文件命名及批处理运行前的具体弹窗提示文案。

#### 阶段 3：类 ObliqueRAT 窃密载荷落地与敏感文档外泄

* **行为序列与强迫交互**：
  1. **静默部署类 ObliqueRAT 窃密器**：内嵌批处理脚本（或在衍生波次中通过 `cmd.exe` / `WScript` / `Shell.Application` 释放组件）在受害主机上落地并运行定制窃密木马（经代码比对与公开恶意软件家族 `ObliqueRAT` 高度相似）。
  2. **系统性搜索并外传涉密文件**：木马持续扫描并窃取受害终端上的涉密文档及其他敏感文件，回传至攻击者控制端；同年晚些时候，相同技战术被复制扩展至阿富汗目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（窃密与文件外传均在后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

1. **2026-02 `CrimsonRAT` 极简 LNK 实样（`94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5`）**：
   * 实样落盘大小 `2,535` 字节，标准 Windows LNK 二进制结构，可打印字符比例仅 `0.219`，明文字符串仅可检出 `cmd.exe` 与 `C:\Windows\System32\cmd.exe`（无明文外联 URL），通过极简体积与隐藏外联参数降低静态特征检出率；归档情报标注其用于拉起同级隐藏波浪号目录批处理并植入 `CrimsonRAT`。
2. **2025-10 地缘军政 VBS 实样（`d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87`）**：
   * 实样落盘大小 `65,968` 字节，明文 VBScript（文件头魔数 `0d0a274f76657265`，即 CRLF + `'Ove`）。
   * **多语种词典散文注释填充**：文件头部通篇塞入丹麦语与英语随机词典散文注释（如 `'Overexpressive svinekamme, generaliserende! sirbusk...`）稀释恶意脚本熵值与关键词密度。
   * **尾部数字签名块**：文件末尾附带内嵌 VBScript 数字签名块（`'' SIG '' <base64> … '' SIG '' End signature block`）；静态纯文本提取未见明文 URL，外部情报关联其投递链涉及拼写仿冒域 `zohmailcloud[.]com`。
3. **2026-03 自包含离线 Excel 投放器（`26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f`）**：
   * 实样落盘大小 `5,353,494` 字节（约 5.35 MB），`PK` 头标准 OOXML 容器，内含 `15` 个 ZIP 条目，无外部 URL、无加壳记录、零 DEX，呈典型“离线自包含”投放器体积与结构侧写。
   * 关联情报分析指出其在 `xl/embeddings/` 目录下将 ZIP 与 RAR5 压缩包伪装为 OLE 嵌入对象（`oleObject1.bin` `504B0304` 10 KB、`oleObject2.bin` `504B0304` 96 KB、`oleObject3.bin` `526172211A070100` 5.23 MB），配合 `xl/vbaProject.bin` 的 `Workbook_Open` 借助路径切片拼接与 `Shell.Application.CopyHere` 离线解压执行远控载荷，全程零网络下载以规避出口流量审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: 2025 Untold Stories (APT36 ISO/LNK)](https://research.checkpoint.com/2026/2025-the-untold-stories-of-check-point-research)
* **真实下载样本**：
  * `APT36 (Transparent Tribe / CrimsonRAT)` LNK 实样：MalwareBazaar 归档 SHA-256 [`94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5`](https://bazaar.abuse.ch/sample/94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5/)（本地归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36_(Transparent_Tribe_Crimson_94719581be16_94719581be164d57ce482f3759dbc40d772a6b469687b88036e3075cca784ea5.zip`；本地解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36_(Transparent_Tribe_Crimson_94719581be164d57.lnk`）
  * `APT36-TransparentTribe` 军政 VBS 实样（`Pak_Afghan_War_Impact_on_Northern_Border_India.vbs`）：MalwareBazaar 归档 SHA-256 [`d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87`](https://bazaar.abuse.ch/sample/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87/)（本地归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-TransparentTribe_d35f88dce5dc_d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip`；本地解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-TransparentTribe_d35f88dce5dcd7a1.vbs`）
  * `APT36-SelfContainedOLE-Excel` 自包含 `.xls` 实样：MalwareBazaar 归档 SHA-256 [`26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f`](https://bazaar.abuse.ch/sample/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f/)（本地归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-SelfContainedOLE-Excel_26b8ea7bb37f_26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip`；本地解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-SelfContainedOLE-Excel_26b8ea7bb37f273a.xls`）
