# [sample] WebSmuggle_OLE2Base64JS_5c2a5a4f（4.58 MB 离线 JS 内嵌 Base64 编码 OLE2 复合文档走私投放器）

* **攻击类型**：离线载荷走私与混淆脚本执行（Client-Side Document Smuggling / Defense Evasion）· 将完整 Microsoft OLE2 复合文档以 Base64 长字符串内联至高度混淆的 `.js` 脚本中，通过 Windows Script Host 在终端离线重建并执行
* **活跃时间与地区**：2025–2026 年捕获 · 投递地区与具体受害规模未在原档案中披露；样本纯文本体积 `4,581,010` 字节
* **涉事软件与样本**：
  * **载荷文件与结构**：`5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js`（纯文本 JavaScript，体积 `4,581,010` 字节；前置约 `2.40 MB` Base64 字符串解码后为 `1,798,144` 字节 OLE2 复合文档）
  * **恶意家族**：`OLE2-Base64SmuggleJS`
  * **网络与域名特征**：全离线投递样本，脚本内无外部 URL、域名、数字证书或网页密码输入控件
  * **SHA-256（内层 JS 实样）**：`5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a`（外层原始归档 ZIP SHA-256：`035ba87466b849a5f3d5fff27af2a3edaa77166dc7c803bde6ac185b2e9b5f13`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/OLE2-Base64SmuggleJS_5c2a5a4f5d3f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/OLE2-Base64SmuggleJS_5c2a5a4f5d3f1cbd.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：巨型内联脚本载体投递与静态网关绕过

* **行为序列与强迫交互**：
  1. 攻击者将高危 OLE2 复合办公文档整体编码为 Base64 字符串封装进纯文本 `.js` 脚本中投递至终端，规避针对 `.doc`/`.xls`/`.msi`/`.exe` 的常规邮件与网关附件阻断策略。
  2. 全样本不含任何远程下载 URL 与网络外联 IOC，在落地阶段完全不依赖外部恶意服务器，从而降低基于域名信誉或网络流量检测的命中概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地实样字节内无 UI 渲染文案或登录交互文本）。

#### 阶段 2：WSH 混淆脚本解密与本地还原 OLE2 复合文档

* **行为序列与强迫交互**：
  1. 受害者双击执行或经前置容器触发该 `.js` 脚本后，Windows Script Host（`wscript.exe` / `cscript.exe`）加载脚本尾部长达约 `2.18 MB` 的十六进制算术混淆代码与字符串旋转表。
  2. 混淆逻辑动态解析 COM 组件标识（包含 `ActiveXObject`、`ADODB.Stream`、`WScript` 及 `MSXML2` 相关接口字符），将首部常量 `var b` 中的 Base64 数据离线还原为 `1,798,144` 字节的完整 OLE2 复合文档并经 `SaveToFile`/`Run`/`Exec` 接口实施本地落盘或拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内层 OLE2 复合文档解析边界

* **行为序列与强迫交互**：
  1. 静态解码字节确认内层二进制符合标准 Microsoft OLE2 魔数（`D0 CF 11 E0 A1 B1 1A E1`），并包含 `Root Entry`、`SummaryInformation`、`DocumentSummaryInformation` 等复合文档目录流及系统运行时字符线索。
  2. 该样本当前静态核验覆盖外层 JS 走私器与内层 OLE2 容器封装特征；内层 OLE2 触发的具体后继宏或漏洞执行逻辑需在隔离沙箱动态执行后方可确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 Base64 容器头特征**：
  * 脚本开篇直接以常量声明承载完整复合文档（`0M8R4KGxGuE...` 即 OLE2 魔数 `D0 CF 11 E0 A1 B1 1A E1` 的标准 Base64 编码前缀）：
```text
文件头签名片段: var b='0M8R4KGxGuEAAAAAAAAAAAAAAAAAAAAAPgAEAP7/DAAG...';
解码后二进制规格: 1,798,144 bytes | Magic = d0cf11e0a1b11ae1 (Microsoft OLE2 Compound Document)
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（防御规避 / 执行）**：采用“超长静态编码数据常量 + 字符串数组偏移旋转 + 复杂十六进制算术控制流扁平化”组合设计，隐藏对 `WScript` 与 `ADODB.Stream` 等高危系统 COM 对象的调用链，全离线完成文件重建。
  * **防御缓解措施**：在终端侧限制非签名 `.js` 文件默认关联 `wscript.exe` 执行；针对体积异常庞大（数 MB 级）、首部含 `0M8R4KGxGuE` 等 Base64 二进制文档头且伴随高密度十六进制算术混淆的脚本文件实施静态拦截与沙箱行为审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`OLE2-Base64SmuggleJS`）
  * **SHA-256**：`5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/OLE2-Base64SmuggleJS_5c2a5a4f5d3f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/OLE2-Base64SmuggleJS_5c2a5a4f5d3f1cbd.js`
  * **关联本地历史归档路径**：[5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c2a5a4f5d3f1cbd/inner_extracted/5c2a5a4f_5c2a5a4f5d3f1cbdd8350274a7fa2e629e61fe8cd2c9965aa24d558848c52d7a.js)
