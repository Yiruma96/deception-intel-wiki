# [sample] ClickFix 2026-12 伪装 Exchange ActiveSync Invoker 未签名 MSI 载荷容器实样（12fe6129）

* **攻击类型**：ClickFix 命令诱导 · 伪冒微软组件 MSI 二阶段安装容器投递
* **活跃时间与地区**：首次捕获日期 `2026-12-06`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：未签名 MSI 安装数据库（产品名声明为 `Exchange ActiveSync Invoker`，制造商伪填 `Microsoft Corporation`，数字签名状态为 `NotSigned`，摘要应用标识 `Python MSI Library`）；关联恶意家族 `ClickFix-SkinFrame-MSI`（原档记录同日多态重打包变种 `4ca3145c`）；MSI 内置属性 `ProductCode` `{3F989FAF-FD7C-4AA5-BC13-E27D903C273C}`、`UpgradeCode` `{C07BDFFB-9906-40FD-8ED6-4B09083744C7}`、`Revision` `{DA2BD81F-1B66-4324-B11C-F3D3C43C3DEF}`；内嵌安装文件 `msu.exe`（组件 `PayComp`，解压体积 `16,682,376` 字节，安装路径 `[LocalAppDataFolder]\EasInv`）；SHA-256 `12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6`（文件大小 `3,505,664` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SkinFrame-MSI_12fe61296e87_12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SkinFrame-MSI_12fe61296e87a804.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页端假人机验证触发 MSI 安装指令复制

* **行为序列与强迫交互**：
  1. 按归档上下文记录，攻击者通过伪造人机校验（FakeCaptcha）页面诱导受害者交互并将安装命令写入剪贴板，引导其在 `Win + R` 运行框调用 `msiexec` 静默参数拉取并启动远程 MSI 安装包（本单包样本为独立落盘的 `.msi` 文件，前端诱饵网页未包含于该文件内）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪冒微软企业组件名义绕过用户对安装器的警惕

* **行为序列与强迫交互**：
  1. 该 `3.50 MB` MSI 容器在 `SummaryInformation` 与 `Property` 表中将自身产品名与作者均声明为微软企业级邮件组件 `Exchange ActiveSync Invoker`（`Manufacturer = Microsoft Corporation`），试图利用微软组件名称降低运维或办公人员的警惕性。
  2. 安装包实际未携带任何数字签名（Authenticode 检测为 `NotSigned`），且通过配置每用户安装标记（`MSIINSTALLPERUSER = 1`）以及将安装目录设为 `LocalAppData` 下的 `EasInv` 目录，试图在普通用户权限下完成文件释放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（安装包本身为二进制 MSI 数据库，未内嵌独立欺骗弹窗对话文案）。

#### 阶段 3：释放隐藏可执行体并借自定义动作延迟自启动

* **行为序列与强迫交互**：
  1. `msiexec` 解析 MSI 内置 `#payload.cab` 流，将高达 `16.68 MB` 的内部载荷 `msu.exe` 解压释放至当前用户的本地应用数据目录。
  2. 通过设置 `ARPSYSTEMCOMPONENT = 1` 及禁用修改、修复与卸载标记（`ARPNOMODIFY`、`ARPNOREPAIR`、`ARPNOREMOVE`），安装包在“添加或删除程序”列表中隐藏自身安装记录。
  3. 在执行序列末端（序号 `6501`、`InstallFinalize` 之前），条件触发自定义动作 `LaunchPay`（类型 `1234`，异步延迟执行已安装文件并忽略返回码），直接拉起 `msu.exe` 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：载荷执行与远控/窃密驻留

* **行为序列与强迫交互**：
  1. `msu.exe` 启动后，作为二阶段载荷在宿主终端执行后续窃密或远控植入动作；由于 `#payload.cab` 内部载荷属于不透明二进制封装，静态层面仅确认其容器调度与隐藏自启链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自动化生成容器与伪造微软标识**：
  * 对落盘 OLE2/CFB 数据库的直接读取表明，该包体摘要 `AppName` 字段标记为 `Python MSI Library`，架构模板为 `x64;1033`，并非微软官方打包工具产物；然而其 `Subject`、`Author` 与 `Manufacturer` 均硬编码伪冒 `Microsoft Corporation` 与 `Exchange ActiveSync Invoker`，且整包处于未签名状态（`NotSigned`）。
* **隐身安装属性与异步自定义动作调度**：
  * 安装表同时开启 `ARPSYSTEMCOMPONENT` 与三项防维护标识以抹除常规软件列表可见性，并配置 `LIMITUI = 1` 限制用户界面交互；`InstallExecuteSequence` 通过条件表达式调度 `LaunchPay` 异步运行释放至 `LocalAppDataFolder\EasInv` 下的 `msu.exe`，无需用户再次手动双击。
* **静态证据边界修正说明**：
  * 实测核验确认，二进制底层可见的 `"The verb for the command"` 等英文串属于标准 MSI `_Validation` 模式校验表描述，并非独立命令注入脚本；包内也未硬编码外部下载 URL，前端 FakeCaptcha 触发链属于在野归档上下文关联信息。
* **防御判定要点**：针对“未签名 MSI 冒用知名软件商名称 + 开启系统组件隐藏标记 + 自定义动作直接异步执行释放于 `LocalAppData` 的可执行体”特征，终端侧可在 `msiexec` 派生子进程与 MSI 安装表校验阶段实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6`）：[bazaar.abuse.ch/sample/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6/](https://bazaar.abuse.ch/sample/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6/)
  * 样本总库归档（原始加密归档）：[ClickFix-SkinFrame-MSI_12fe61296e87_12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SkinFrame-MSI_12fe61296e87_12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip)
  * 样本总库归档（解包载荷）：[ClickFix-SkinFrame-MSI_12fe61296e87a804.msi](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SkinFrame-MSI_12fe61296e87a804.msi)
  * 调研语料本地路径：[12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12fe61296e87a804/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi)
