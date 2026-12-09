# [sample] Windows_202612_RemcosRAT_FedExAWB_138MB_MultiscriptVar_FakeX509CRL_CMD_9c358f6e（2026-12-03 联邦快递运单诱饵 1.38 MB .cmd：多文字变量混淆与伪 X.509 CRL 编码载荷实样）

* **攻击类型**：其他用户行为诱骗 · 物流运单文件名伪装投递与批处理多文字环境变量混淆加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `cmd, RemcosRAT`；原档案记录同日另见孪生样本 `rscan.cmd`） · 面向 Windows 桌面终端；具体波及地区、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`FedEx-AWB-62110211.cmd`（Windows 批处理脚本与内嵌编码载荷，实测体积 `1,379,157` 字节，约 `1.38 MB`；注：原档案文件名中 `138MB` 为百倍量级笔误，实样为 `1.38 MB`）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-FakeCRL-CMD`（注：家族归属源自原档案与 MalwareBazaar 情报标签，内嵌二阶段载荷在静态边界内未执行提取）
  * **内嵌载荷与隐藏特征**：伪造 UTF-16LE BOM 字节头（UTF-8 编码 `ÿþ` 对应魔数 `0xc3bfc3be`）、多文字环境变量字符切片拼接、尾部伪造 PEM 块（`-----BEGIN X509 CRL-----` 至 `-----END X509 CRL-----`）包裹 OLE/MSI 特征 Base64 数据；无硬编码明文 URL 与用户界面弹窗
  * **样本 SHA-256**：`9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858`（加密归档 ZIP SHA-256：`d8f08dd4532a4a7e96c06a2ae17d8ec507caaf06c3aa36fda6012f483e303174`，体积 `1,017,896` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-FakeCRL-CMD_9c358f6e5a75_9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-FakeCRL-CMD_9c358f6e5a75523d.cmd`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：联邦快递运单文件投递与伪 BOM 编码伪装

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将批处理加载器伪装为联邦快递航空运单通知 `FedEx-AWB-62110211.cmd`，诱骗收件人双击运行，由 Windows 命令解释器 `cmd.exe` 执行。
  2. 脚本首行插入 UTF-8 编码的 `ÿþ`（魔数 `0xc3bfc3be`）伪装 UTF-16LE BOM，干扰静态文本分析器的编码识别，同时不含任何网页表单、账号密码框或提权提示界面。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"FedEx-AWB-62110211.cmd"`（英语：“联邦快递航空运单-62110211.cmd”）

#### 阶段 2：多文字环境变量切片与空宏干扰拼接指令

* **行为序列与强迫交互**：
  1. 首行通过非 ASCII 多文字混合变量名（含彝文、藏文、阿拉伯文字符）初始化字符映射表。
  2. 第 2 至 25 行交替插入字符偏移切片与大量由天文符号、韩文、藏文等冷门字符组成的未定义环境变量占位块；`cmd.exe` 解析时将未定义变量展开为空串，从而在运行期拼出隐藏窗口重入与解包控制逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪 X.509 CRL 证书块提取与 MSI 载荷静默部署

* **行为序列与强迫交互**：
  1. 批处理文件自第 51 行至末尾（第 20,362 行）伪造标准 PEM 证书吊销列表头尾标记（`-----BEGIN X509 CRL-----` 与 `-----END X509 CRL-----`），以迷惑基于文本格式或高熵块分类的检测引擎。
  2. 伪 PEM 块内部实际封装了 Base64 编码的 OLE 复合文档（首段解码对应 `0xD0CF11E0` MSI 魔数）；隐藏控制流调用系统解码工具还原出临时 `.MSI` 安装包，交由 `msiexec.exe` 静默执行后删除临时文件；依据 MalwareBazaar 情报标签，最终指向植入 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪 BOM 头、多文字空宏混淆与伪 CRL 尾注结构（提取自本地实样 `9c358f6e...cmd`，非可执行摘要）**：
  * 以下仅保留头部编码伪装与尾部 PEM 结构特征（已截断中间载荷与还原指令）：

```text
Header Magic  : c3 bf c3 be (UTF-8 "ÿþ" 伪装 UTF-16LE BOM)
L1 Variable   : &@cls&@set "ꔇཧة=I716RvOH..." (彝/藏/阿文混合变量名作为字符字典)
L2-L25 Obfusc : %<多文字变量>:~idx,1% 与大量未定义冷门 Unicode 空变量交织拼接控制流
L51 Header    : -----BEGIN X509 CRL-----
L52-L20361    : 0M8R4KGxGuE... (约 1.3 MB Base64 编码体，首段对应 OLE/MSI 文件头)
L20362 Footer : -----END X509 CRL-----
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：利用 `cmd.exe` 对未定义 `%变量%` 静默展开为空串的语法特性割裂命令关键字，再以伪 `X509 CRL` PEM 边界包装内嵌载荷规避常规文本与二进制分类器。
  * **防御缓解措施**：静态检测批处理脚本时应先剥离伪 BOM、正则剔除未定义 `%...%` 占位块并还原环境变量切片，再审查是否包含 `BEGIN/END X509 CRL` 等非证书正文中的 Base64 载荷；在终端侧监控 `cmd.exe` 派生隐藏 PowerShell 或调用系统解码工具释放并静默运行 `.msi` 的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858/](https://bazaar.abuse.ch/sample/9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858/)
  * **完整 SHA-256**：`9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858`（`1,379,157` 字节；加密归档 ZIP SHA-256：`d8f08dd4532a4a7e96c06a2ae17d8ec507caaf06c3aa36fda6012f483e303174`，体积 `1,017,896` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-FakeCRL-CMD_9c358f6e5a75_9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-FakeCRL-CMD_9c358f6e5a75523d.cmd`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9c358f6e5a75523d\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.cmd`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9c358f6e5a75523d\9c358f6e5a75523d5f87392341cc7384f961155ee0fac46edbcb96fdeccba858.zip`
