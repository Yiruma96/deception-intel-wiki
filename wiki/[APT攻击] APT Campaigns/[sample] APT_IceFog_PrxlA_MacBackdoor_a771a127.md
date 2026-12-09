# [sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（东亚供应链定向 APT IceFog/PrxlA 32KB 精简 macOS 后门实样）

* **攻击类型**：国家级/东亚供应链定向 APT“快打（Hit-and-Run）”后门植入（定向鱼叉或水坑投递 + 无界面静默击键记录 + `LaunchAgents` 持久化 + HTTP POST 定时外传）
* **活跃时间与地区**：历史在野样本（Objective-See 样本库长期归档；Kaspersky 追踪东亚军工/海事/政府供应链定向行动） · 东亚地区政企与供应链目标 · 样本指标：极轻量级 64 位 Mach-O 实体，体积仅 32,748 字节（约 32 KB）
* **涉事软件与样本**：
  * **恶意家族**：**IceFog**（`PrxlA`） / `IceFog-APT`
  * **载荷形态与代码签名**：64 位 `x86_64` Mach-O 可执行体（`IceFog`，`32,748` 字节，文件头魔数 `cffaedfe07000001`）；**完全无签名**（`signed=false`，`signing_id` 为空，无 `Entitlements` 与签名证书链）
  * **核心符号、接口与路径特征**：
    * Objective-C 类与方法：`KeyLogger` / `keyLogger`、`UploadFile:fname:fdata:`、`SimplePostHttp:Error:`、`GetHttp:PostData:Error:`
    * 生命周期委托回调：`applicationWillHide:`、`applicationDidHide:`、`applicationWillUnhide:`、`applicationDidUnhide:`
    * 导入符号：`NSWorkspace`（`_OBJC_CLASS_$_NSWorkspace`）、`_popen`
    * 持久化与 URL 边界：高价值路径字符串 `Library/LaunchAgents`；唯一静态明文 URL 为 `hxxp://mandiant[.]com`（疑似诱饵或反分析占位字符串，未证实为真实 C2）
  * **样本哈希与本地样本总库路径**：
    * 主载荷 `IceFog` SHA-256：`a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435`
    * 原始归档包 `IceFog (PrxlA).zip` SHA-256：`24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc`（Objective-See 样本池，归档密码 `infect3d`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/IceFog-APT_a771a1271c38_IceFog (PrxlA).zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/IceFog-APT_a771a1271c388f1e.bin`
    * 本地解包实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a771a1271c388f1e\IceFog`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向鱼叉邮件或水坑投递

* **行为序列与强迫交互**：
  1. 依据 Kaspersky 公开同族报告（`icefog.pdf`），东亚供应链定向 APT 组织 IceFog（PrxlA）采取精准“快打（Hit-and-Run）”策略，针对东亚政府、军工与海事供应链目标，通过定向鱼叉邮件附件（如伪装文档附件）或水坑攻击投递体积极度精简的 32 KB 无签名 macOS 后门 `IceFog`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（本地二进制内亦无对应邮件或文档诱饵文案）。

#### 阶段 2：无签名运行与用户活跃态隐蔽感知（零交互静默模式）

* **行为序列与强迫交互**：
  1. 载荷落地为完全未签名的 64 位 `x86_64` Mach-O 可执行文件（`signed=false`，无证书、无 `Entitlements`）。
  2. 静态符号表确认样本不存在 `NSAlert`、`NSRunAlertPanel` 或 `osascript` 等任何界面弹窗 API，受害端用户交互为零；其通过 `NSApplication` 生命周期委托回调（`applicationWillHide:`、`applicationDidHide:`、`applicationWillUnhide:`、`applicationDidUnhide:`）结合 `NSWorkspace` 感知前后台切换与用户活跃状态，择机在后台执行敏感操作，降低人工察觉概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程无弹窗、无密码框、零用户界面交互）。

#### 阶段 3：击键记录、命令执行与 `LaunchAgents` 开机自启驻留

* **行为序列与强迫交互**：
  1. 植入体通过内嵌 Objective-C 类 `KeyLogger` 及其 `keyLogger` 方法实施静默键盘记录。
  2. 调用 `_OBJC_CLASS_$_NSWorkspace` 枚举或打开系统应用与文件，并通过 `_popen` 执行 Shell 命令实现宿主信息采集与定向检索。
  3. 样本内含 `Library/LaunchAgents` 持久化路径字符串，通过写入用户级启动代理配置实现登录开机自启常驻。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密文件分包与 HTTP POST 外传回连

* **行为序列与强迫交互**：
  1. 植入体调用自定义 HTTP 通信接口 `UploadFile:fname:fdata:`、`SimplePostHttp:Error:` 与 `GetHttp:PostData:Error:`，将采集到的键盘记录与定向文件分包经 HTTP POST 方式回传至远程 C2。
  2. （静态边界说明：本地样本提取到的唯一明文 URL 为 `hxxp://mandiant[.]com`，指向知名安全厂商站点，在样本中疑似充当诱饵或反分析占位符，真实 C2 域名未以明文出现在静态字节中。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **32 KB 精简后门静态元数据实测**：
  ```text
  文件路径: IceFog
  文件大小: 32,748 bytes
  SHA-256:  a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435
  魔数头:   cffaedfe07000001 (64-bit x86_64 Mach-O)
  代码签名: signed = false (signing_id 为空，无 Entitlements，无证书)
  ```
* **符号表、ObjC 类方法与高价值字符串锚点**：
  * **导入符号**：`_OBJC_CLASS_$_NSWorkspace`、`_popen`。
  * **Objective-C 类与方法**：`KeyLogger`、`keyLogger`、`UploadFile:fname:fdata:`、`SimplePostHttp:Error:`、`GetHttp:PostData:Error:`、`applicationWillHide:`、`applicationDidHide:`、`applicationWillUnhide:`、`applicationDidUnhide:`。
  * **高价值字符串**：`Library/LaunchAgents`（持久化路径）；唯一 URL 字符串 `hxxp://mandiant[.]com`（非已确认 C2，性质待动态核验）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；同族背景参考 Kaspersky 对 `IceFog (PrxlA)` 东亚供应链行动的公开披露 `icefog.pdf`）。
* **真实下载样本**：
  * `IceFog-APT`（`IceFog`）| SHA-256：`a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435` | 归档 `IceFog (PrxlA).zip` SHA-256：`24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc` | 来源：`Objective-See 本地样本库` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/IceFog-APT_a771a1271c38_IceFog (PrxlA).zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/IceFog-APT_a771a1271c388f1e.bin`
