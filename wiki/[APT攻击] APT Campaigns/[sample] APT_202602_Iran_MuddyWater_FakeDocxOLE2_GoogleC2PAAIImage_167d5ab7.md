# [sample] 伊朗 MuddyWater 伪 .docx 扩展名 OLE2 复合文档实样（内嵌 Google C2PA AI 生成溯源证书图片）

* **攻击类型**：APT 定向鱼叉攻击（扩展名与容器格式错配伪装 + 生成式 AI 视觉诱饵文档）
* **活跃时间与地区**：2026-02-25 情报标注首次捕获 · 伊朗背景组织 `MuddyWater` 关联活动，面向中东/欧美目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体标称 `.docx` 文档（原归档名 `167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.bin` / `.docx`，`1,977,344` 字节 / 约 1.97 MB，底层魔数 `0xd0cf11e0a1b11ae1`）；威胁组织 `MuddyWater`，家族标签 `MuddyWater-AIGeneratedDecoy-Doc`（情报标签：`Chartre, docx, muddywater, vba`）；内嵌图像 C2PA 溯源证书端点（非 C2）`hxxp://pki[.]goog/c2pa/media-1p-ica-g3[.]crt`、`hxxp://c2pa-ocsp[.]pki[.]goog/04`、`hxxp://pki[.]goog/c2pa/core-tsa-ica-g3[.]crt`；SHA-256 `167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater-AIGeneratedDecoy-Doc_167d5ab70f55_167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater-AIGeneratedDecoy-Doc_167d5ab70f55c100.docx`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：生成式 AI 制作诱饵配图与文档投递

* **行为序列与强迫交互**：
  1. 攻击者使用 Google 生成式 AI 图像模型制作逼真视觉配图，并将其嵌入 1.97 MB 恶意复合文档中。
  2. 文档外部使用 `.docx` 扩展名伪装为常规现代 Word 文档，向中东/欧美目标投递以降低收件人戒心。
* **真实诱骗原话 / 界面文案**：

> **【内嵌图像 C2PA 元数据标记】**
> * `"Created by Google Generative AI"`（“由 Google 生成式 AI 创建”）

*(注：容器静态层面未提取出具体邮件正文或文档诱导文字。)*

#### 阶段 2：诱导打开文档与启用内容

* **行为序列与强迫交互**：
  1. 情报归类指出，攻击链企图通过高可信度的视觉诱饵诱导目标用户打开文档并启用潜在宏或内嵌执行内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：下游远控或 RMM 工具驻留

* **行为序列与强迫交互**：
  1. 结合 MuddyWater 同期活动特征，成功触发后通常用于向目标主机部署远程监控管理（RMM）工具或定制后门以维持长期访问（注：本样本静态字节仅确证格式伪装与 C2PA 溯源元数据，未在二进制层直接观测到明文宏脚本或 C2 地址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **扩展名与容器魔数错配**：样本扩展名为 `.docx`（预期为 OOXML ZIP 容器），但实测文件头魔数为 `0xd0cf11e0a1b11ae1`（传统 OLE2 二进制复合文档），整体体积 `1,977,344` 字节且可打印字符占比仅 `0.068`，导致面向纯 XML 结构的检测规则失效或出现解析偏差。
* **Google C2PA 密码学溯源物证**：从内嵌图像流元数据中直接检出完整的 C2PA 内容真实性证书链，包括第一方媒体签发 CA（`hxxp://pki[.]goog/c2pa/media-1p-ica-g3[.]crt`）、OCSP 状态查询地址（`hxxp://c2pa-ocsp[.]pki[.]goog/04`）、时间戳签发 CA（`hxxp://pki[.]goog/c2pa/core-tsa-ica-g3[.]crt`）及 `Created by Google Generative AI` 标记。需注意上述 `pki[.]goog` 域名均为数字水印溯源验证端点，而非恶意 C2 服务器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409/`
  * 完整 SHA-256：`167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater-AIGeneratedDecoy-Doc_167d5ab70f55_167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater-AIGeneratedDecoy-Doc_167d5ab70f55c100.docx`
  * 语料库离线归档路径：[167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/167d5ab70f55c100/167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx)
