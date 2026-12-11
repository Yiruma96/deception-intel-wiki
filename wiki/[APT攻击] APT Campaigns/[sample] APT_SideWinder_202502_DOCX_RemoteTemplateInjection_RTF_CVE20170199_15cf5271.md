# [sample] APT_SideWinder_202502_DOCX_RemoteTemplateInjection_RTF_CVE20170199_15cf5271（2025-02-05 南亚 SideWinder APT 零宏 DOCX 外链远程模板/OLE 注入实样）

* **攻击类型**：APT 定向鱼叉式网络钓鱼与文档漏洞利用（零宏 OOXML `.docx` 容器 + `word/_rels/document.xml.rels` 外部关系请求远端 `.rtf` 模板 + 关联 `CVE-2017-0199` / HTA 二阶段执行链）
* **活跃时间与地区**：2025-02-05（MalwareBazaar 首次捕获；OOXML 元数据 `docProps/core.xml` 创建/修改时间为 `2025-02-03T09:57:27Z`） · 南亚及外交、海事相关目标 · 单样本实测大小 `1,965,243` 字节（约 1.92 MB）
* **涉事软件与样本**：
  * **恶意家族与投递载体**：`SideWinder (Rattlesnake)` / 无宏 OOXML 文档（`.docx`，含 20 个 ZIP 条目；`docProps/core.xml` 标题哈希串 `0c8a6561dcda494c1c32343971d2e0c2e056ac3e`；`docProps/app.xml` 标记 `Application: Microsoft Office Word`、`AppVersion: 12.0000`）
  * **外部关系与仿冒域名**：`word/_rels/document.xml.rels` 中 `Id="fid786"`、`Type=".../oleObject"`、`TargetMode="External"` 指向仿冒网易邮箱的域名 `hxxps://gso2[.]mail163[.]info/23308998/NewAppointment/Profile[.]rtf`（含 8 位目标编号 `23308998` 与人事任命诱饵路径 `NewAppointment`）；另含一条 `Id="rId150"` 外部图片关系 `Target="media/image954.jpg"`
  * **正文构成特征**：无 VBA 宏二进制（无 `vbaProject.bin`），`word/document.xml` 不含纯文本 `<w:t>` 节点，文档页面由 `word/media/image1.jpeg` 至 `image6.jpeg` 等多张嵌入图片构成视觉公文版面
  * **实样 SHA-256 与本地样本总库路径**：`15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder_(Rattlesnake)_15cf5271c7b9_15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder_(Rattlesnake)_15cf5271c7b9b8ad.docx`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零宏无害外观 DOCX 人事任命公文投递

* **行为序列与强迫交互**：
  1. 攻击者面向巴基斯坦、中国及南亚外交与海事目标投递看似正常的 1.92 MB `.docx` 附件（`15cf5271...docx`）。
  2. 文档容器内完全不含 VBA 宏脚本，正文则全部采用嵌入图片（`image1.jpeg`–`image6.jpeg`）排版呈现视觉公文，以此规避企业邮件网关对宏文件及正文关键词的静态扫描；同时远端路径中嵌入仿冒国内主流邮箱服务 `mail.163.com` 的伪装域名 `mail163[.]info` 与人事任命关键词 `NewAppointment`，增强对目标收件人及安全人员审阅网络日志时的迷惑性。
* **真实诱骗原话 / 界面文案**：

> **【外部关系路径中体现的诱饵主题（英文原文与中文直译）】**
> * URL 路径片段：`".../23308998/NewAppointment/Profile.rtf"`（新任任命 / 个人档案——定向人事任命通知主题；文档正文以图片形式嵌入，静态文本节点为空）

#### 阶段 2：打开文档自动解析外部关系并请求远端 `.rtf`

* **行为序列与强迫交互**：
  1. 当受害者在受影响的 Microsoft Office Word 或文档阅读环境中打开该 `.docx` 文件时，Word 自动解析压缩包内 `word/_rels/document.xml.rels` 的外部关系条目。
  2. 无需用户点击“启用宏”或任何二次确认横幅，Word 即在后台静默向 `hxxps://gso2[.]mail163[.]info/23308998/NewAppointment/Profile[.]rtf` 发起 HTTPS GET 请求，并借路径中硬编码的 8 位编号 `23308998` 向服务端标识当前命中的具体收件目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹出文案（远程资源请求在文档加载过程中由 Office 解析器静默触发）。

#### 阶段 3：远端 `Profile.rtf` 触发漏洞与二阶段载荷执行边界

* **行为序列与强迫交互**：
  1. 依据 `SideWinder` 同源远程模板/OLE 注入攻击链，若目标主机满足服务端地理围栏或指纹条件，攻击者服务器将返回恶意 `Profile.rtf` 载荷，触发 `CVE-2017-0199` / `CVE-2017-11882` 漏洞并进一步派生 `mshta.exe` 加载双阶段混淆 JavaScript、`app.dll`（安全软件进程探测）及侧加载后门 `StealerBot`。
  2. 就本单包离线样本而言，远端 `Profile.rtf` 及后续阶段载荷未随 `.docx` 一并落盘，静态层面可直接确证的恶意铁证为 `word/_rels/document.xml.rels` 内的外部恶意 `oleObject` 关系配置与零宏图片化伪装结构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **`word/_rels/document.xml.rels` 外部恶意关系实证（提取自本地实样 `15cf5271...docx`，已对域名做脱敏处理）**：
   ```xml
   <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
   <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
     <Relationship Id="rid149" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footnotes389.xml"/>
     <Relationship Id="rid178" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="endnotes464.xml"/>
     <Relationship Id="fid786" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/oleObject" Target="hxxps://gso2[.]mail163[.]info/23308998/NewAppointment/Profile[.]rtf" TargetMode="External"/>
     <Relationship Id="rId150" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/image954.jpg" TargetMode="External"/>
     ...
   </Relationships>
   ```
2. **OOXML 容器静态结构特征（实测 20 个 ZIP 条目）**：
   * 不存在 `word/vbaProject.bin` 宏工程；`word/settings.xml` 仅含常规缩放与兼容性配置（`<w:zoom w:percent="120"/>` 等），未设 `attachedTemplate`，而是将外链置于 `document.xml.rels` 的 `oleObject` 关系（`Id="fid786"`）中。
   * `docProps/core.xml` 记录标题哈希 `0c8a6561dcda494c1c32343971d2e0c2e056ac3e`，创建与修改时间均为 `2025-02-03T09:57:27Z`。
   * `word/document.xml` 仅嵌入渲染图片（`word/media/image1.jpeg`–`image6.jpeg`），使基于正文文本关键词的内容过滤失效。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无专门针对本单样本的公开网页报告（同家族远程模板/RTF 漏洞链机制参见：[SideWinder 南亚海事国防与核能 DOCX 远程模板注入 RTF 漏洞链](./%5BAPT%5D%20SideWinder%20%E5%8D%97%E4%BA%9A%E6%B5%B7%E4%BA%8B%E5%9B%BD%E9%98%B2%E4%B8%8E%E6%A0%B8%E8%83%BDDOCX%E8%BF%9C%E7%A8%8B%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5RTF%E6%BC%8F%E6%B4%9E%E9%93%BE.md)）
* **真实下载样本**（来源池：MalwareBazaar）：
  * `SideWinder_(Rattlesnake)` | SHA-256: `15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SideWinder_(Rattlesnake)_15cf5271c7b9_15cf5271c7b9b8ad22c4c96bc8674d9835e8d419fc1a6077f3b59fbd7e59d112.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SideWinder_(Rattlesnake)_15cf5271c7b9b8ad.docx`
