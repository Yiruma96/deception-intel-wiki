# [sample] Windows 2026-11 GuLoader 丹麦语散文混淆 WSF 加载样本（I-MT 发票编号伪装 · 47 KB Supersized 容器 · 42e0c5df）

* **攻击类型**：其他用户行为诱骗（伪装发票编号文档脚本投递与低熵自然语言混淆加载 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-05 首次捕获（MalwareBazaar 归档） · 面向 Windows 办公终端；原始档案未披露具体受害地域、感染规模或涉案金额
* **涉事软件与样本**：原始投递名 `I-MT-3782830074-D00462202_20260615055204.wsf`（MalwareBazaar 情报标签：`GuLoader, wsf`；解包实样 `47,049` 字节，929 行明文 XML/VBScript） · 家族归属 `GuLoader-WSF` · 样本明文层无硬编码 C2 URL（二阶段命令经字符串拼接注入进程环境变量） · 样本 SHA-256：`42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c`（原始归档 ZIP SHA-256：`fa810d49d0e05f28e4afab55b601eb1ac8cab0ff5742004970b5c007adb4c79b`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-WSF_42e0c5dffa7d_42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-WSF_42e0c5dffa7d34b2.wsf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装发票单据编号的 WSF 脚本投递

* **行为序列与强迫交互**：
  1. 攻击者以财务/单据编号命名的 Windows 脚本文件 `I-MT-3782830074-D00462202_20260615055204.wsf` 投递目标终端，借对账单或发票核验场景诱导双击打开。
  2. 系统默认将 `.wsf` 交由 Windows 脚本宿主执行，触发内部 `<job id="Supersized">` 所封装的 VBScript 加载逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或独立弹窗话术（诱饵伪装体现于原档案记录的发票编号投递文件名 `"I-MT-3782830074-D00462202_20260615055204.wsf"`）。

#### 阶段 2：丹麦语散文注释与死代码填充规避静态检测

* **行为序列与强迫交互**：
  1. 全文 929 行中包含 691 行以单引号开头的丹麦语词典散文注释（如 `'Filodendrons overrunning: sammensvoren`），并夹杂大量 `Identisk`、`Erklringsdele`、`Timer`、`FormatPercent(4)` 等无实际副作用的常量与时间函数调用。
  2. 通过大量低熵北欧语自然语言文本与冗长标识符稀释脚本统计特征，规避基于字符熵或英文关键词匹配的网关规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境变量暂存与隐藏窗口派生二阶段载荷

* **行为序列与强迫交互**：
  1. 有效代码将多段混淆字符串累加至变量后执行字符替换恢复关键字，并通过固定步长截取函数重构命令行与目标解释器路径。
  2. 随后创建 `WScript.Shell` 对象，将还原出的下阶段脚本写入当前进程环境变量，再通过动态拼接 `Run(..., 0)` 隐藏窗口启动后续载荷；据原档案与 MalwareBazaar 情报归属，该加载链用于内存加载 `GuLoader` 壳体并投递 `FormBook` / `AgentTesla` 等凭据窃密木马（静默执行，无伪造密码输入框 UI）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本容器结构与混淆锚点（核验自本地实样 `42e0c5df...wsf`，47,049 字节）**：

```text
Container  : <?xml version="1.0" ?> <job id="Supersized"><script language="VBScript">
Line Stats : 929 lines total | 691 comment lines (Danish dictionary prose chaff)
Dead Code  : Timer / FormatPercent(4) / MidB(Time, 170, 42) / TimeSerial / unused Consts
Payload Stg: 88 fragment lines -> char substitution -> Process Environment storage
Exec Sink  : CreateObject("WScript.Shell") + dynamic string eval -> hidden Run(..., 0)
```

* **对抗机制与防御缓解**：
  * **核心机理（防御规避 / 执行）**：利用 XML `.wsf` 容器与海量低熵自然语言注释混淆恶意载荷占比，并将二阶段内容中转至进程环境变量，避免在单条命令行中直接暴露明文下载脚本。
  * **防御缓解措施**：静态检测前应对 `.wsf` / `.vbs` 剥离注释与无引用死代码后再度量可控执行流；终端策略应限制桌面或邮件附件目录直接通过脚本宿主启动子进程并读写进程环境变量执行隐藏命令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态结构核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c`）：[https://bazaar.abuse.ch/sample/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c/](https://bazaar.abuse.ch/sample/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c/)
  * 样本与归档校验：解包实样 SHA-256 `42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c`（`47,049` 字节）；原始加密归档 ZIP SHA-256 `fa810d49d0e05f28e4afab55b601eb1ac8cab0ff5742004970b5c007adb4c79b`（`24,524` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-WSF_42e0c5dffa7d_42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-WSF_42e0c5dffa7d34b2.wsf`
