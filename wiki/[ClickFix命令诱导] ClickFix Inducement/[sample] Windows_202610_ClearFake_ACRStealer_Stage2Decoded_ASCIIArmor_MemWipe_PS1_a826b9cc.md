# [sample] Windows 2026-10 ClearFake 投递 ACRStealer ASCII 编码块跨进程注入与内存清零脚本实样（a826b9cc）

* **攻击类型**：ClickFix 命令诱导 · 自定义编码无文件内存注入与反取证脚本加载器
* **活跃时间与地区**：首次捕获日期 `2026-10-06`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：二阶段无文件 PowerShell 壳脚本（原始交付名 `stage2_decoded.ps1`，文件大小 `370,708` 字节）；关联恶意家族 `ClearFake-ACRStealer-PS1`（情报归属 `ACRStealer`，与同日 `app2.asar` 属同一波次载荷组合）；核心注入候选宿主 `MicrosoftEdgeUpdate.exe` 与 `rundll32.exe`；SHA-256 `a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ACRStealer-PS1_a826b9cc584b_a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ACRStealer-PS1_a826b9cc584bd8c9.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClearFake 链上假 Turnstile 诱导下发二阶段脚本

* **行为序列与强迫交互**：
  1. 受害者在被 ClearFake 智能合约脚本篡改的网页上按照假 Turnstile 提示操作，促使本地 PowerShell 在内存中拉取并解密执行二阶段加载脚本 `stage2_decoded.ps1`。
  2. 注：本单包实样为内存解密后的二阶段脚本实体，不含前端诱骗 UI 或剪贴板读取逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：自定义 ASCII 字符表解码内嵌 Shellcode

* **行为序列与强迫交互**：
  1. 脚本静默错误输出后，读取超过 `350 KB` 的自定义 85 字符表编码多行字符串块，并在内存中进行 5-转-4 字节流解码以还原二进制载荷，规避标准 Base64 签名规则与明文导出检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内存导出表哈希定位系统原语并动态构建委托

* **行为序列与强迫交互**：
  1. 脚本直接读取当前进程已加载的 `kernel32.dll` 与 `kernelbase.dll` 内存映像导出表，按自定义乘加哈希算法匹配目标系统调用地址而不在脚本中保留敏感 API 明文。
  2. 随后利用 `Reflection.Emit` 在内存中动态生成非托管函数指针委托类型，为后续进程创建与内存注入做好准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：挂起合法宿主进程注入载荷并即时清零内存痕迹

* **行为序列与强迫交互**：
  1. 脚本按顺序探测 `MicrosoftEdgeUpdate.exe` 与 `rundll32.exe`，以挂起状态启动可信系统/更新程序，向目标进程分配可执行内存并写入解码后的载荷，通过异步过程调用与线程恢复触发执行。
  2. 执行收尾阶段通过 `finally` 块立即释放非托管结构缓冲并对编码载荷数组执行全量清零（`Array.Clear`），抹除内存取证线索，末端结合同波次情报指向 `ACRStealer` 窃密行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非标准 ASCII 编码块与明文 API 消除**：
  * 脚本主体由巨型多行字符串块 `$dullhead` 承载，采用定制 85 字符集映射解码，且全部系统调用名通过内存 PE 导出表哈希动态解析，静态规则难以提取常规 URL、Base64 载荷或 Win32 函数名称。
* **动态委托跨进程注入与事后清痕机制**：
  * 依托内存反射生成的非托管函数委托完成跨进程挂起创建、可执行区域分配、写入及 APC 调度，并在执行流结束与异常分支中统一清理缓冲与清零 Shellcode 数组，显着压缩驻留内存的可取证窗口。
* **静态证据边界核验**：
  * 脚本编码块内部数据存在随机字符碰撞（如旧扫描曾误触文本片段），但样本自身不包含任何密码输入表单或交互 UI；最终 `ACRStealer` 家族归属源自关联事件与样本库标签。
* **防御判定要点**：针对“超长非 Base64 编码字符串块 + 内存遍历系统 DLL 导出表 + PowerShell 挂起拉起 `MicrosoftEdgeUpdate.exe`/`rundll32.exe` 实施跨进程写内存与异步调用”的行为链，应在主机行为防护层重点阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f`）：[bazaar.abuse.ch/sample/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f/](https://bazaar.abuse.ch/sample/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f/)
  * 样本总库归档（原始加密归档）：[ClearFake-ACRStealer-PS1_a826b9cc584b_a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ACRStealer-PS1_a826b9cc584b_a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip)
  * 样本总库归档（解包载荷）：[ClearFake-ACRStealer-PS1_a826b9cc584bd8c9.ps1](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ACRStealer-PS1_a826b9cc584bd8c9.ps1)
  * 调研语料本地路径：[a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a826b9cc584bd8c9/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1)
