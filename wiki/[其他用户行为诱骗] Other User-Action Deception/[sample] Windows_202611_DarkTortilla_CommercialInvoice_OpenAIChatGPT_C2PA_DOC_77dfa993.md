# [sample] Windows_202611_DarkTortilla_CommercialInvoice_OpenAIChatGPT_C2PA_DOC_77dfa993（2026-11-16 DarkTortilla 商业发票诱饵文档：内嵌 OpenAI ChatGPT C2PA 溯源图像与宏载荷实样）

* **攻击类型**：其他用户行为诱骗 · 生成式 AI 图像伪装、OLE2 复合文档投递与宏载荷执行（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-16 首次捕获（MalwareBazaar 归档；内嵌 PNG 图像的 C2PA 签发时间为 `2026-11-05T15:08:14Z`） · 面向外贸财务采购场景（同图模板亦见于 `2026-11-11` 关联样本 `8f16fff0`）；具体受害人数与涉案金额未披露
* **涉事软件与样本**：
  * **样本文件名与形态**：原档案/MalwareBazaar 原始交付文件名 `Commercial_Invoice.doc`（OLE2 复合文档，实测 `3,520,000` 字节，魔数 `d0cf11e0a1b11ae1`）
  * **恶意家族与归属**：情报归属 `DarkTortilla`（`DarkTortilla-ChatGPTDecoy-DOC`）
  * **AI 溯源凭证与宏流特征**：内嵌 `1086×1448` PNG 携带完整 C2PA JUMBF 清单（`urn:c2pa:7b182747-16fa-48a4-905a-7ecf1da5e6c2`、`ChatGPT` / `gpt-image`、`OpenAI Media Service API`、`716×716` SVG `c2pa.icon`、IPTC `trainedAlgorithmicMedia` 标识及 `Trufo C2PA Claim Signing CA (2025)` 证书链 `ca[.]trufo[.]ai`、`ocsp[.]trufo[.]ai`）；OLE2 目录包含 `Macros` / `VBA` / `_VBA_PROJECT` / `ThisDocument` 流
  * **SHA-256**：`77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab`（原始归档 ZIP SHA-256：`ce3c30f412a385a19c6835ea0be378520ceb37a2ec413b78da6e729f7b4df937`，体积 `1,835,659` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkTortilla-ChatGPTDecoy-DOC_77dfa9938c2a_77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkTortilla-ChatGPTDecoy-DOC_77dfa9938c2a5c02.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业发票附件投递与 AI 生成图像视觉诱导

* **行为序列与强迫交互**：
  1. 攻击者通过生成式 AI 服务（`ChatGPT / gpt-image`）制作高拟真商业发票及启用宏引导图像，将其封装为 `3.52 MB` OLE2 `.doc` 文档并命名为 `Commercial_Invoice.doc` 向外贸财务人员投递。
  2. 大体积 PNG 图像同时降低文档整体的可见文本占比，使基于纯文本正则的浅层过滤难以直接命中高危信号。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"Commercial_Invoice.doc"`（英文：“商业发票.doc”）

#### 阶段 2：文档打开与 OLE2 宏交互触发

* **行为序列与强迫交互**：
  1. 受害者打开文档后，内置高拟真图像诱导其对文档信任并允许宏内容运行；OLE2 目录表（`0x358200` 起）实测包含 `Macros`、`VBA`、`_VBA_PROJECT` 及 `1Normal.ThisDocument` 模块，并引用 `VBE7.DLL` 与 `MSWORD.OLB`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段文档内嵌图像中的具体提示文案。

#### 阶段 3：宏对象流解码释放与 `DarkTortilla` 载荷边界

* **行为序列与强迫交互**：
  1. `ThisDocument` 尾部宏流包含分块密钥与脚本释放标识（如 `ADODB.Stream`、`WScript.Shell`、`MSXML`、`DOMDocument`、`MSScriptControl.ScriptControl`、`%appdata%`），用于在宏启用后解密释放下阶段执行体。
  2. 静态分析边界说明：本地 OLE2 字节已确证内嵌 OpenAI `ChatGPT` C2PA 溯源凭证与 VBA 宏存储结构（`trufo[.]ai` 与 `cv[.]iptc[.]org` 属正常内容溯源体系，非 C2 地址）；完整宏源码解压及后续 `DarkTortilla` .NET 载荷行为需结合 OLE2 VBA 解码或动态分析验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 结构、C2PA 溯源清单与 VBA 宏流静态摘要（提取自本地实样 `77dfa993...doc`，不含可执行代码）**：
```text
File Spec   : 3,520,000 B | OLE2 Magic: d0cf11e0a1b11ae1
Embedded PNG: @4167 (0x1047) | 1086 x 1448 | JUMBF Manifest: urn:c2pa:7b182747-16fa-48a4-905a-7ecf1da5e6c2
C2PA Claims : c2pa.actions.v2 (c2pa.created 2026-11-05T15:08:14Z, softwareAgent: ChatGPT / gpt-image)
              digitalSourceType: http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia
              c2pa.claim.v2 (OpenAI Media Service API, 716x716 SVG c2pa.icon)
              c2pa.signature (OpenAI OpCo, LLC -> Trufo C2PA Claim Signing CA 2025)
OLE2 Macros : @0x358480 Macros / VBA / _VBA_PROJECT / 1Normal.ThisDocument (VBE7.DLL, MSWORD.OLB)
Tail Tokens : ADODB.Stream, MSXML, DOMDocument, MSScriptControl.ScriptControl, WScript.Shell, %appdata%
```
* **对抗架构与防御缓解**：
  * **架构原理**：借助公开大模型生图制作逼真社工诱饵并保留原厂 C2PA 溯源头，同时以数兆字节图像数据稀释附带 VBA 宏流的文本特征比例。
  * **防御缓解措施**：对外部来信中携带 `Macros`/`VBA` 流的旧式 OLE2 `.doc` 文档实施宏阻断；将文档内嵌图像中的 C2PA `trainedAlgorithmicMedia` 溯源标记与 VBA/ScriptControl 危险对象调用做联合风险加权，并监控 `WINWORD.EXE` 异常写盘或派生脚本宿主进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab/](https://bazaar.abuse.ch/sample/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab/)（来源池：`live_malwarebazaar` · 原始交付名 `Commercial_Invoice.doc` · 归档 ZIP SHA-256：`ce3c30f412a385a19c6835ea0be378520ceb37a2ec413b78da6e729f7b4df937`）
  * **SHA-256**：`77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkTortilla-ChatGPTDecoy-DOC_77dfa9938c2a_77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkTortilla-ChatGPTDecoy-DOC_77dfa9938c2a5c02.doc`
  * **本地历史归档路径**：[77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/77dfa9938c2a5c02/77dfa9938c2a5c02a849c33b08deb4b72df318023e1138ab808e9eaab8855fab.doc)
