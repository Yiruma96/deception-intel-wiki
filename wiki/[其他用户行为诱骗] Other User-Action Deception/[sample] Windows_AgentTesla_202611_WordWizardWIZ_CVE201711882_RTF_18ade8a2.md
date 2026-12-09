# [sample] Windows 2026-11 AgentTesla 罕见 `.wiz` 向导扩展名伪装 RTF 文档实样（18ade8a2）

* **攻击类型**：其他用户行为诱骗 · 冷门 Word 向导扩展名（`.wiz`）扩展名伪装、RTF 异常控制字混淆与嵌入式对象漏洞投递（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-18 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`） · 面向 Windows Office 采购办公场景；具体发案数、感染量与波及地区未披露
* **涉事软件与样本**：原档案记录投递文件名 `Purchaseorder260114318.wiz`（底层为标准 RTF 文档，实测体积 `11,406` 字节，文件头魔数 `7b5c72746631` 即 `{\rtf1`） · 恶意家族情报标注 `AgentTesla` / `AgentTesla (RTF-WIZ)` · 内部关键结构标识：`\object`、`\objautlink`、`\objdata`、`\objupdate`、`{\*\21...}` 异常控制组、超大参数控制字 `\89347606420`、`\mnary`、`\qmspace` 及 `\bin0000` 十六进制数据区（静态字节中未见明文 URL 或 `Equation Native` 字样） · 样本 SHA-256：`18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3`（MD5：`4c28df96e1271332980c0d7bf0414da6`；加密归档 ZIP SHA-256：`4fbd2b6ff20f19231915b2b1fafc2ba623ee287305dfdbc8bc2381afa2e6d85e`，MD5：`18b89d2d43fa76aa60d15f8a98f9f63c`，体积 `8,367` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_(RTF-WIZ)_18ade8a2c1c7_18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_(RTF-WIZ)_18ade8a2c1c7e152.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采购单主题冷门 `.wiz` 扩展名附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者向目标企业发送名为 `Purchaseorder260114318.wiz` 的采购单主题附件，利用历史遗留的 Microsoft Word 向导扩展名（`.wiz`）绕过邮件网关针对 `.rtf`、`.doc` 与 `.docm` 的后缀黑名单过滤。
  2. 在已安装 Microsoft Office 的 Windows 终端上，双击 `.wiz` 文件默认直接交由 Microsoft Word 打开，并按实际文件头魔数 `{\rtf1` 作为 RTF 文档解析。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录攻击者以采购订单命名投递罕见 `.wiz` 后缀附件：`"Purchaseorder260114318.wiz"`（英语：“采购订单 260114318.wiz”）。

#### 阶段 2：RTF 异常控制字混淆与内嵌自动更新对象触发

* **行为序列与强迫交互**：
  1. 实样内部由大量非标准随机目标组（如 `{\*\21tIjRUAL...}`）、超大数值控制参数（`\89347606420`）与噪声符号交织填充，干扰基于常规 RTF 解析器的签名匹配。
  2. 在偏移 `7,152` 处嵌入对象控制序列 `\object...\objautlink...\objw2347\objh2053{\*\objdata...{\mnary\{\objupdate...}` 并衔接 `\bin0000` 与尾部十六进制数据块；依据原档案归因，该结构旨在触发公式编辑器漏洞（`CVE-2017-11882`），无需用户点击“启用宏”即可在文档打开时自动解析对象数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地 `.rtf` 实样无面向用户的可读诱饵正文）。

#### 阶段 3：情报标注的下游窃密归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归因，漏洞载荷在 `WINWORD.EXE` / `EQNEDT32.EXE` 触发执行后，进一步释放或拉起 `AgentTesla` 窃密木马，收集企业邮箱与浏览器保存的登录凭据。
  2. 静态边界说明：实测 `11,406` 字节 RTF 中已核验 `\object`、`\objautlink`、`\objdata`、`\objupdate` 四个关键对象控制字确实存在，但内嵌十六进制对象流高度混淆，静态文本中未见明文 `Equation Native` 类名、URL 下载地址或 `AgentTesla` 字符串。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **RTF 非可执行静态结构摘要（提取自 `AgentTesla_(RTF-WIZ)_18ade8a2c1c7e152.rtf`，`11,406` 字节）**：

```text
Header Magic  : 7b 5c 72 74 66 31 ({\rtf1)
Noise Groups  : {\*\21tIjRUAL...} + 超大参数控制字 \89347606420 + 非标准控制字 \wDGXLILOfiIctxN
Object Anchor : Offset 7152 -> \object26719818\objautlink76985571\objw2347\objh2053
ObjData Block : Offset 7207 -> {\*\objdata494432{\mnary\{\objupdate-''} + {\*\qmspace... \bin0000...} + Hex Tail
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：组合“冷门合法 Word 扩展名 `.wiz` 扩展名欺骗”与“异常控制字/超大数值参数畸形 RTF 混淆”，在规避网关扩展名拦截的同时隐藏 `\object` / `\objdata` / `\objautlink` / `\objupdate` 对象链。
  * **防御缓解措施**：网关与端侧文件检查应对 `.wiz`、`.wbk` 等冷门 Office 关联后缀按真实文件头（`{\rtf`）进行深度解析，识别畸形未知控制组（`{\*\<异常标识>}`）与自动链接对象（`\objautlink` + `\objupdate` + `\objdata`）的组合特征；终端侧拦截 `WINWORD.EXE` 或 `EQNEDT32.EXE` 异常派生子进程或对外发起下载请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `.rtf` 实样字节结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3/](https://bazaar.abuse.ch/sample/18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3/)（来源池：`live_malwarebazaar` · 原档案记录交付名：`Purchaseorder260114318.wiz`）
  * **完整 SHA-256 与校验**：解包 `.rtf` SHA-256 `18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3`（MD5：`4c28df96e1271332980c0d7bf0414da6`，`11,406` 字节）；原始加密归档 ZIP SHA-256 `4fbd2b6ff20f19231915b2b1fafc2ba623ee287305dfdbc8bc2381afa2e6d85e`（MD5：`18b89d2d43fa76aa60d15f8a98f9f63c`，`8,367` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_(RTF-WIZ)_18ade8a2c1c7_18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_(RTF-WIZ)_18ade8a2c1c7e152.rtf`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18ade8a2c1c7e152\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.rtf`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18ade8a2c1c7e152\18ade8a2c1c7e15231687e292f227e65b2d596a2fbcef555a1f353e74e63c7c3.zip`
