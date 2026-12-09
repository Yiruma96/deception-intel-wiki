# [sample] Windows 2026-11 GuLoader 冒充新加坡星展银行转账确认单 BAT 样本（.NET String.Format 重排混淆 · ba1bd66c）

* **攻击类型**：其他用户行为诱骗（伪装跨境银行转账回执批处理投递与混淆脚本加载 · 初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2026-11-27 首次捕获（MalwareBazaar 归档） · 面向亚太跨境财务场景与 Windows 终端；原始档案未披露具体受害人数或涉案金额
* **涉事软件与样本**：原始投递名 `DBS_confirmation_of_funds_transfer_11_27_2026_pdf.bat`（冒充新加坡星展银行资金转账确认单；`7,692` 字节，11 行批处理与内嵌 PowerShell） · 家族归属 `GuLoader-DBSTransfer-BAT`（MalwareBazaar 标签：`GuLoader`） · 去活远程载荷地址（经字符映射解码）：`hxxps://thegeneralipsscanner[.]co/Bredspektrets[.]prx`、`hxxp://192[.]236[.]157[.]68/Bredspektrets[.]prx` · 样本 SHA-256：`ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91`（原始归档 ZIP SHA-256：`872b60792db5893b0aaf091c2b29f482b6a6d854eff8542cf6afa0736408ddfb`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-DBSTransfer-BAT_ba1bd66c8360_ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-DBSTransfer-BAT_ba1bd66c836037e8.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒星展银行资金汇款回执文件名投递

* **行为序列与强迫交互**：
  1. 攻击者面向企业财务核验场景投递伪装为新加坡星展银行（DBS）资金转账确认 PDF 的批处理文件 `DBS_confirmation_of_funds_transfer_11_27_2026_pdf.bat`（体积约 7.6 KB）。
  2. 在核对大额汇款回执的业务催促下，受害者双击触发 `cmd.exe` 执行该批处理脚本（文件本身不含图形弹窗或密码输入表单）。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或界面弹窗话术（诱饵主题直接体现于原档案记录的投递文件名 `"DBS_confirmation_of_funds_transfer_11_27_2026_pdf.bat"`）。

#### 阶段 2：丹麦语变量、无意义 .NET 调用与字符映射混淆

* **行为序列与强迫交互**：
  1. 批处理内定义变量保存整段混淆后的 PowerShell 逻辑，首部穿插 `[System.String]::Format(...)` 冗余格式化、无副作用 `.NET` 静态调用（如 `IndexOf`、`AppendAllText`、`ToUInt64`）与空命令占位。
  2. 有效逻辑采用丹麦语变量与函数名（如 `Takkede`、`omlggendes`、`plaget`、`Tjenstliges`、`tomatketchups`），通过单字符字典映射配合正则替换动态还原 `Msxml2.ServerXMLHTTP.6.0` 组件名、外部 `.prx` 下载地址及后续执行语句，规避静态关键字匹配。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：管道传参静默启动 PowerShell 拉取远端载荷

* **行为序列与强迫交互**：
  1. 批处理尾部优先检查 32 位 `syswow64` 路径下的 `powershell.exe`，不存在时回退至 `System32` 目录，确保在 64 位与 32 位环境下稳定执行。
  2. 通过管道将混淆载荷文本喂入最小化窗口启动的 `powershell.exe -windowstyle minimized -`，向远端节点拉取 `.prx` 载荷；据原档案情报关联，最终落地 `GuLoader` 壳体以投递 `AgentTesla` / `FormBook` / `Remcos` 等窃密或远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **批处理结构与去活解码锚点（核验自本地实样 `ba1bd66c...bat`，7,692 字节）**：

```text
Header      : @echo off -> set "Takkede=[System.String]::Format(...); ..."
Chaff Layer : Junk .NET API calls (Array::IndexOf, Convert::ToUInt64, Disable-PSRemoting)
Decoder     : Danish-named char-map substitution (plaget + Regex::Replace -> IEX alias)
Decoded IOC : Msxml2.ServerXMLHTTP.6.0 | hxxps://thegeneralipsscanner[.]co/Bredspektrets[.]prx
              hxxp://192[.]236[.]157[.]68/Bredspektrets[.]prx (defanged)
Exec Tail   : Dual syswow64/System32 powershell.exe lookup -> stdin pipe (-windowstyle minimized -)
```

* **对抗机制与防御缓解**：
  * **核心机理（防御规避 / 执行）**：借助 `_pdf.bat` 财务单据双扩展名命名诱导用户执行，并在 7.6 KB 轻量批处理中结合冗余 `.NET` 调用、丹麦语标识符与单字符替换混淆隐藏下载通道，经标准输入管道无落盘注入 PowerShell。
  * **防御缓解措施**：邮件与端点网关应拦截含 `_pdf.bat` 等伪文档命名模式的脚本附件；终端防护应对 `cmd.exe` 通过管道向 `powershell.exe` 注入长文本并创建网络组件请求非常规后缀载荷的行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91`）：[https://bazaar.abuse.ch/sample/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91/](https://bazaar.abuse.ch/sample/ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91/)
  * 样本与归档校验：解包实样 SHA-256 `ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91`（`7,692` 字节）；原始加密归档 ZIP SHA-256 `872b60792db5893b0aaf091c2b29f482b6a6d854eff8542cf6afa0736408ddfb`（`4,505` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/GuLoader-DBSTransfer-BAT_ba1bd66c8360_ba1bd66c836037e872cb10ea0c74f37d75a5f1b6c88f0e194941dafb25b7ef91.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/GuLoader-DBSTransfer-BAT_ba1bd66c836037e8.bat`
