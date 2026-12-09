# [sample] 巴基斯坦 APT36（Transparent Tribe）地缘军政主题散文注释混淆 VBS 脚本（Pak_Afghan_War_Impact_on_Northern_Border_India.vbs / d35f88dc）

* **攻击类型**：APT 定向鱼叉脚本投递（地缘军政热议主题文件名伪装 + 多语种荒诞词典散文注释稀释混淆 + 内嵌 VBScript 数字签名块）
* **活跃时间与地区**：首次捕获于 `2025-10-18`（来源 `MalwareBazaar_Live_2026`） · 靶向南亚（印度军政与防务研究机构等）Windows 终端目标 · 原档案未披露具体投递量、感染终端数或涉案金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：`APT36`（Transparent Tribe）
  * **原始交付文件名**：`Pak_Afghan_War_Impact_on_Northern_Border_India.vbs`（`65,968` 字节明文 VBScript）
  * **外部归档情报关联 IOC（本地实样静态未检出）**：仿冒 Zoho 邮箱域 `zohmailcloud.com`、`WScript.Shell`、`CreateObject`、`IEX` 与 Telegram 控制外传链
  * **样本哈希**：主载荷 SHA-256 `d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87`；归档包 SHA-256 `8d9ed83ce9c752146abea2038ce1ea11fbe00b2491f16bb097828cf6cca89a87`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-TransparentTribe_d35f88dce5dc_d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-TransparentTribe_d35f88dce5dcd7a1.vbs`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/d35f88dce5dcd7a1/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地缘军政热点主题鱼叉投递与命名伪装

* **行为序列与强迫交互**：
  1. 攻击者以南亚地区高度敏感的边境安全局势为诱饵，将投递载体命名为 `Pak_Afghan_War_Impact_on_Northern_Border_India.vbs`（《巴阿冲突对印度北部边境的影响》），精准瞄准印度军政及防务研究机构人员阅读与研判惯性。
  2. 据样本归档情报线索，投递环节关联拼写仿冒 Zoho 邮箱服务的域名 `zohmailcloud.com`（本地实样静态字节抽样未直接收录投递邮件正文与该域名）。
* **真实诱骗原话 / 界面文案**：

> **【原始交付诱饵文件名】**
> * `"Pak_Afghan_War_Impact_on_Northern_Border_India.vbs"`（巴阿冲突对印度北部边境的影响）

#### 阶段 2：诱导双击执行与多语种散文注释混淆规避

* **行为序列与强迫交互**：
  1. 受害者误将该文件视为边境冲突分析简报并双击打开后，Windows 默认调用宿主脚本引擎 `wscript.exe` 解析运行 `.vbs` 文件。
  2. 为规避静态词法特征与签名规则查杀，脚本头部填充了大量无意义的丹麦语/英语荒诞词典散文注释（体积扩展至 `65,968` 字节），并在文件末尾附加 VBScript 数字签名块，使文件表面呈现出长篇注释文本与签名结构。
* **真实诱骗原话 / 界面文案**：原文与本地实样归档未收录运行时的 UI 弹窗话术；静态取证确认脚本不包含密码输入界面（`has_pwd_input=false`）。

#### 阶段 3：脚本载荷释放与外部控制通道联动（外部情报摘要）

* **行为序列与强迫交互**：
  1. 据 MalwareBazaar 原归档摘要，该脚本剥离填充注释后内藏 `WScript.Shell`、`CreateObject`、`IEX` 调用链，用于派生命令行或 PowerShell 执行后续远控逻辑并联动 Telegram Bot API 通道实施数据外传。
  2. 需说明的是，本地离线静态抽样（覆盖文件头、文件尾签名块及 URL 提取）中 URL 列表为空，上述外联域与中段命令执行语句尚未在本地中段字节中逐行展开核验，仅作归档情报摘要留存。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯文本明文形态与头部注释填充**：
  * 实测文件大小为 `65,968` 字节，未加密、未加壳，文件头魔数为 `0d0a274f76657265`（即 `CRLF` 换行符后紧接单引号注释 `'Ove`）。
  * 文件起始段通篇填充丹麦语与英语随机词典拼接散文注释，用以稀释关键词密度与熵值特征：
    ```vbscript
    'Overexpressive svinekamme, generaliserende! sirbusk...
    ```
* **尾部内嵌 VBScript 数字签名块**：
  * 脚本文件末尾包含完整的 VBScript Authenticode 签名结构注释块（本地取证未对签名者身份及证书有效性作独立校验证明）：
    ```vbscript
    '' SIG '' <base64> … '' SIG '' End signature block
    ```
* **静态分析边界说明**：本地字节实测直接确认了文件的 `65,968` 字节明文 VBScript 形态、头部丹麦语/英语散文注释填充以及尾部 `'' SIG ''` 数字签名块；静态自动提取显示 `urls` 为空、`has_pwd_input=false`，故原档案提及的 `zohmailcloud.com` 仿冒域、`WScript.Shell` / `CreateObject` / `IEX` 调用与 Telegram 外传链属于外部归档情报摘要，待对脚本中段剥离注释后进一步展开核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 `MalwareBazaar_Live_2026` 实样归档与本地静态字节核验整理；关联母事件档案见 `[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：SHA-256 [`d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87`](https://bazaar.abuse.ch/sample/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87/)
  * 归档包 SHA-256：`8d9ed83ce9c752146abea2038ce1ea11fbe00b2491f16bb097828cf6cca89a87`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT36-TransparentTribe_d35f88dce5dc_d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT36-TransparentTribe_d35f88dce5dcd7a1.vbs`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/d35f88dce5dcd7a1/d35f88dce5dcd7a1a10c05c2feba1cf478bdb8a65144f788112542949c36dd87.vbs`）
