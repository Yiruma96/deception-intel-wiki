# [sample] Windows_202607_FormBook_NewXOrder_MalformedRTHeader_ObjEmb_RTF_6a8578a8（2026-07-20 外贸订单畸形文档 NewXOrder#2026-00398_PDF.rtf：截断 {\rt 头与混淆 OLE 嵌入对象实样）

* **攻击类型**：其他用户行为诱骗 · 畸形 RTF 解析器绕过与高混淆嵌入式 OLE 对象载荷投递（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-07-20 首次捕获（MalwareBazaar 归档，标签 `Formbook`） · 面向 B2B 外贸企业邮件收件终端；具体受害人数、地域规模与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `NewXOrder#2026-00398_PDF.rtf`（畸形 RTF 文档，体积 `135,959` 字节） · 恶意家族标注 `FormBook`（`FormBook-Malformed-RTF`） · 关键结构特征：截断头部 `{\rt`（魔数 `7b5c72740d0d7b5c`）、随机长控制字忽略组与 `\object`/`\objemb`/`\objdata`/`\objupdate` 复合对象流 · 样本 SHA-256：`6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0`（加密归档 ZIP SHA-256：`334ef3646414199920dde177449af4f358eacf20efb3d6cb0b322b66c7bdfb6d`，体积 `27,043` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-Malformed-RTF_6a8578a8755c_6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-Malformed-RTF_6a8578a8755cf42d.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外贸订单主题投递与截断 `{\rt` 头部魔数绕过

* **行为序列与强迫交互**：
  1. 攻击者以外贸新订单及 `_PDF` 风格命名向业务邮箱投递 `NewXOrder#2026-00398_PDF.rtf`（`135,959` 字节）。
  2. 文件未采用标准 `{\rtf1` 头部，而是刻意截断改写为 `{\rt` 后接双回车符（`0x0d 0x0d`），利用依赖严格 `{\rtf` 前缀识别的邮件网关或解析器盲区放行，同时保持对 Microsoft Word 宽容解析器的兼容打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地 `.rtf` 实体无可读诱骗正文、明文 URL 或假密码框控件）。

#### 阶段 2：忽略组随机控制字混淆与空白稀释 OLE 对象封装

* **行为序列与强迫交互**：
  1. 畸形头部紧跟 `{\*\m2dD4a1EkiP3bN...}` 超长随机字母控制字“忽略目标”（ignore-destination）分组，并夹杂大量随机数字与符号杂波，打乱线性特征规则。
  2. 在全文件偏移 `7202` 字节处插入带随机数字后缀的复合对象控制字序列（`\object56747863\objemb57395753\objw4099\objh5588{\*\objdata125422...{\*\objupdate...}`），随后使用 `\bin0000` / `\bin00000` 零跳过指令衔接，并在尾部 `128,706` 字节中嵌入高比例空白符（`124,501` 字节空格、制表符与换行）稀释十六进制对象数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Word 宽容解析自动触发对象更新与静态边界

* **行为序列与强迫交互**：
  1. 用户打开文档后，Word 容错忽略未知随机分组并解析 `\objemb` 与 `\objupdate` 结构，无需诱导点击“启用宏”即可自动解析内嵌 OLE 对象流，触发下游漏洞或包对象释放。
  2. 依据原档案与 MalwareBazaar 情报归属，该投递链用于免宏部署 `FormBook` 凭据窃密木马；静态边界说明：全文不含明文 URL（`urls=[]`），经高比例空白稀释封装的内部二进制载荷尚未解包还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **畸形 RTF 头与混淆 OLE 控制字结构锚点（提取自本地实样 `6a8578a8...rtf`）**：
  * 全文件 `135,959` 字节，头部截断与中段嵌入对象控制词分布已通过本地结构解析核验（以下仅展示非可运行结构骨架，省略高空白稀释十六进制负载流）：
```text
File Spec   : 135,959 bytes | Magic: 7b5c72740d0d7b5c ("{\rt\r\r{\")
Obf Header  : {\*\m2dD4a1EkiP3bN...} + 随机数字/符号抖动组
OLE Anchor  : @7202 \object56747863\objemb57395753\objw4099\objh5588{\*\objdata125422{\*\meqArr\{\*\objupdate...
Binary Skip : @7327 \bin0000 | @7818 \bin00000
Payload Body: 尾部 128,706 B 中含 124,501 B 空白字符稀释 + 3,825 个零散十六进制字符
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：结合解析器差异（`{\rt` 截断头）、合法 RTF 规范中的 `{\*\...}` 忽略组噪音、控制字随机数字后缀以及极高比例空白填充，规避常规签名扫描并借助 `\objupdate` 免宏交互触发 OLE 解析。
  * **防御缓解措施**：静态检测引擎采用与 Word 对齐的宽容 RTF 规范化器（兼容 `{\rt` 头部、剥离未知忽略分组与空白符后再解析 `\object`/`\objdata`/`\objupdate`），并在终端限制旧版公式编辑器与高危 OLE 自动加载路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0/](https://bazaar.abuse.ch/sample/6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0/)
  * **完整 SHA-256**：`6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0`（`135,959` 字节；加密归档 ZIP SHA-256：`334ef3646414199920dde177449af4f358eacf20efb3d6cb0b322b66c7bdfb6d`，体积 `27,043` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-Malformed-RTF_6a8578a8755c_6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-Malformed-RTF_6a8578a8755cf42d.rtf`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6a8578a8755cf42d\6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.rtf`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6a8578a8755cf42d5379b804d0228e87d9eafc601ff80f7ee813fe75ef3077f0.zip`
