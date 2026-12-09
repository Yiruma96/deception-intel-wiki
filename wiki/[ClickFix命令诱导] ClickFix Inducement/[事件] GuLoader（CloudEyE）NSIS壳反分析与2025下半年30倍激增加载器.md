# [事件] GuLoader（CloudEyE）NSIS壳反分析与2025下半年30倍激增加载器

* **攻击类型**：恶意邮件附件社会工程投递与多阶段加壳加载（恶意软件即服务 MaaS 下载器与加密器，以 `.7z` / `.gz` / `.img` 压缩包内嵌批处理脚本、PowerShell、JavaScript 或 NSIS 安装包为载体，结合动态 API 解析、反虚拟机/反沙箱检测与 XOR 加密载荷投递窃密木马及勒索软件）
* **活跃时间与地区**：2019 年起出现早期样本；Unit 42 于 2023 年 1 月 31 日披露 NSIS 壳样本深度逆向分析；2025 年下半年（H2 2025，尤以 2025 年 9–10 月中东欧攻击波次及 9 月 18 日波兰检测峰值为甚）检测量暴增 · 重点波及波兰、中东欧及全球企业（波兰承受最密集打击，约占 H2 2025 全部检测尝试的三分之一） · ESET H2 2025 遥测统计：PowerShell 初始阶段变体检测量环比飙升近 30 倍，半年累计检测量突破 100,000 次；PowerShell 下载器整体增长 59%，占所有下载器检测量的 9%
* **涉事软件与样本**：
  * **恶意家族与 MaaS 生态**：`CloudEyE`（别名 `GuLoader`，对外伪装为合法“文件保护服务”的恶意软件即服务下载器与加密器）；ESET 遥测检测名包括 `PowerShell/Agent trojan` 与 `Powershell/TrojanDownloader.Agent trojan`；后续投递载荷涵盖 `FormBook`、`Remcos`（原文拼作 `Rescoms`）、`Agent Tesla` 及勒索软件。
  * **实证样本哈希（SHA-256，Unit 42 披露）**：
    * NSIS 加密封装 GuLoader 下载器样本：`cc6860e4ee37795693ac0ffe0516a63b9e29afe9af0bd859796f8ebaac5b6a8c`
    * 最终下载的 `FormBook` 窃密载荷：`fa0b6404535c2b3953e2b571608729d15fb78435949037f13f05d1f5c1758173`
  * **释放路径、诱饵载荷 URL 与系统特征**：
    * NSIS 安装释放目录与文件名（丹麦语词汇风格）：`%APPDATA%\Farvelade\Skaermfeltet`、`$INSTDIR\Filterposerne\Malkekvg.Nat`、`Programmeludviklinger210.Kon`、`window-close-symbolic.symbolic.png`
    * 二阶段解密外连 URL：`http://ozd[.]com[.]ar/wp-includes/nHMoYlbGLWls101.qxd`（静态加密时前带随机前缀字符 `isidMedozd.com.ar/wp-includes/nHMoYlbGLWls101.qxd`）
    * 持久化注册表键与特征标识：`Software\Microsoft\Windows\CurrentVersion\RunOnce`、硬编码 User-Agent `Mozilla/5.0 (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko`、反沙箱检测路径 `C:\Program Files\qga\qga.exe` 及 `C:\Program Files\Qemu-ga\qemu-ga.exe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被入侵合法账号发送本地化商贸发票与物流钓鱼邮件

* **行为序列与强迫交互**：
  1. **劫持合法发件身份与本地化伪装**：ESET 2025 年下半年（H2 2025，特别是 9 月至 10 月中东欧波次）观测到，攻击者频繁利用已被入侵的合法邮箱账户投递钓鱼邮件，并严格本地化为目标国家语言，冒充企业日常财务结算与物流往来。
  2. **商贸单据诱饵与防转发话术**：邮件围绕发票付款查询、快递包裹追踪与采购订单报价展开；为降低收件人向同事或 IT 安全人员核实的概率，大量邮件在签名栏中刻意写入“请勿转发本邮件”的提示。
  3. **压缩附件规避静态邮件网关**：邮件附带 `.7z`、`.gz` 或 `.img` 格式的归档/镜像文件，内部封存批处理脚本（`.bat`）、PowerShell 脚本、JavaScript 或 NSIS 可执行安装包。H2 2025 期间随着 ClickFix（`HTML/FakeCaptcha`）与 Lumma Stealer 检测量暴跌 86%，网络犯罪生态快速切换至以 PowerShell 脚本及 NSIS 为首阶载体的 CloudEyE 体系，推高其检测量飙升近 30 倍。
* **真实诱骗原话 / 界面文案**：

> **【中东欧商贸钓鱼邮件主题与正文原话（ESET H2 2025 报告披露实样）】**
> * 发票主题：`Faktura nr: 2025/09/51`（直译：发票号：2025/09/51）
> * 物流主题：`Potwierdzenie zamówienia kuriera`（直译：快递订单确认）
> * 邮件正文（ESET 报告所引机器译文）：`"Good morning, Please send the price offer to the attached order. Greetings"`（直译：早上好，请根据所附订单发送报价。祝好）
>
> **【原文转述话术】**
> * 钓鱼邮件签名栏内常附带精心设计的免转发指令（`"instructions not to forward the messages further"`），试图阻止受害者将可疑邮件转交他人核验。

#### 阶段 2：用户解压运行伪装安装程序（NSIS 壳隐藏窗口与动态 API 拼装）

* **行为序列与强迫交互**：
  1. **诱导打开归档并启动 NSIS 安装器**：受害者从 `.7z`/`.gz`/`.img` 附件中提取并运行伪装成业务文件或安装程序的 NSIS 可执行文件（如 Unit 42 剖析样本 `cc6860e4ee37795693ac0ffe0516a63b9e29afe9af0bd859796f8ebaac5b6a8c`）或初始阶段 PowerShell/JS 脚本。由于 NSIS 安装器本身具备常规安装逻辑与极少的恶意 PE 结构特征，依赖静态 PE 结构的检测模型难以将其与正常软件区分。
  2. **隐身释放多文件资产**：NSIS 安装脚本首先检查目标目录并将核心加密资产释放至 `%APPDATA%\Farvelade\Skaermfeltet` 与 `$INSTDIR\Filterposerne\` 下（包含 `Malkekvg.Nat`、`window-close-symbolic.symbolic.png` 与 `Programmeludviklinger210.Kon`），随即调用 `HideWindow` 隐藏安装界面，令受害者端侧毫无察觉。
  3. **步长解码动态拼接 Windows API 与 `EnumWindows` 触发 Shellcode**：脚本将 `$INSTDIR\Filterposerne\Malkekvg.Nat` 路径存入变量 `$4` 并调用 `func_30`；该函数以偏移 `3551` 为起点、每间隔 `507` 字节从 `Programmeludviklinger210.Kon` 读取 1 字节拼装字符串，直至遇到定界符 `'Z'`，随即通过 NSIS `System::Call` 插件动态执行拼装出的 API 调用链——先后调用 `CreateFileA` 打开 `Malkekvg.Nat`、`SetFilePointer` 跳转至偏移 `6078`、`VirtualAlloc` 申请 `0x101000` 字节可读可写可执行（`0x40`）内存、`ReadFile` 读入一阶段 Shellcode，最终借 `user32::EnumWindows` 将 Shellcode 地址作为回调函数执行，彻底绕过常规的静态导入表分析。

![阶段 2 实景（报告原图）：NSIS 脚本释放 Malkekvg.Nat 与 Programmeludviklinger210.Kon 并执行 HideWindow 后调用 func_30](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--3ac9464e79_ad53cef4.png)

![阶段 2 实景（报告原图）：func_30 函数以偏移 3551、步长 507 字节动态读取拼装并通过 System::Call 调用 Windows API 的脚本实现](../assets/report_screenshots/p4_cf/unit42-paloaltonetworks--3ac9464e79_ae98a74b.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：一阶段虚拟机探测弹窗中止与二阶段内存反分析

* **行为序列与强迫交互**：
  1. **一阶段环境核验与伪装提示**：由 `EnumWindows` 拉起的一阶段 Shellcode 首先执行虚拟机环境检测；若判定处于虚拟化分析环境中，会利用 4 字节 XOR 密钥在运行时解密一段提示文本并弹出标准 Windows 消息框，随后主动终止进程以隐藏后续行为。
  2. **跳转到二阶段并展开多重反分析**：通过一阶段校验后，大段解密函数将控制流移交至二阶段 Shellcode（Unit 42 实证样本内存入口为 `0x404328`）。二阶段集成多项底层对抗措施，包括：扫描内存中的已知沙箱特征字符串、Hypervisor 探测、时间测量（Time measuring）、指令锤击（Instruction hammering）以及检查 QEMU 客户机代理程序路径（`C:\Program Files\qga\qga.exe` 与 `C:\Program Files\Qemu-ga\qemu-ga.exe`），从而迫使传统沙箱日志失真或直接拒绝执行恶意分支。
* **真实诱骗原话 / 界面文案**：

> **【检测到虚拟机环境时弹出并中止执行的 Windows 消息框原话（Unit 42 实证）】**
> * `"This program cannot be run under virtual environment"`（直译：该程序无法在虚拟环境下运行）

#### 阶段 4：XOR 解密配置拉取远端载荷并持久驻留窃密

* **行为序列与强迫交互**：
  1. **单字节/多字节循环 XOR 解密远端投递地址**：二阶段 Shellcode 内置长达数十字节的 XOR 密钥（Unit 42 提取值为 `38d45279998ce6f1d737dc8dcebaf88e4964ee5d2aabccc033cf4526b27ab2309bf33c429a95a7490aff0a4dceabbde720aa98e99290e97c4b5f48e1`），在内存中解密出所需系统 DLL 名称（`Msi.dll`、`user32`、`advapi32`、`shell32`、`mshtml.dll`）、伪装 User-Agent、注册表持久化项 `Software\Microsoft\Windows\CurrentVersion\RunOnce` 以及载荷下载地址。
  2. **动态协议前缀拼接规避静态 URL 扫描**：GuLoader 在加密 URL 字符串前端预置 7 至 8 个随机字符（如样本中的 `isidMedozd.com.ar/wp-includes/nHMoYlbGLWls101.qxd`），运行时根据第 4 个字符判定将其替换为 `http://` 或 `https://`，最终拼接出真实下载地址 `http://ozd[.]com[.]ar/wp-includes/nHMoYlbGLWls101.qxd`。
  3. **内存解密权限切换与窃密/勒索最终载荷部署**：GuLoader 通过 `VirtualAlloc` / 内存页权限变更将自身多个内存页设为可写可执行（RWX），从远端服务器拉取加密封装的最终载荷并在内存完成解包执行——Unit 42 剖析样本最终落地的是 `FormBook` 窃密木马（SHA-256 `fa0b6404535c2b3953e2b571608729d15fb78435949037f13f05d1f5c1758173`）；ESET 2025 下半年全网遥测则证实 CloudEyE 广泛用于投递 `Remcos`、`FormBook`、`Agent Tesla` 等主流窃密器以及勒索软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **NSIS 脚本 `func_30` 解码逻辑与 `EnumWindows` Shellcode 触发流程（Unit 42 实证还原）**：
  * 从 `Programmeludviklinger210.Kon` 偏移 `3551` 起以步长 `507` 字节抽取指令字符，遇 `'Z'` 即通过 `System::Call` 顺序触发以下 Windows API：

```c
int r5, r3;
void* r3;
char* r4 = "$INSTDIR\Filterposerne\Malkekvg.Nat"
r5 = kernel32::CreateFileA(r4, 0x80000000, 0, 0, 4, 0x80, 0)
r3 = kernel32::SetFilePointer(r5, 6078, 0, 0)
r1 = kernel32::VirtualAlloc(0, 0x101000, 0x3000, 0x40)
r3 = kernel32::ReadFile(r5, r1, 0x101000, 0, 0)
user32::EnumWindows(r1, 0)
```

* **二阶段字符串已知明文（`User-Agent`）爆破 XOR 密钥还原的解密配置片段（Unit 42 实证输出）**：

```text
Using key for decryption: 38d45279998ce6f1d737dc8dcebaf88e4964ee5d2aabccc033cf4526b27ab2309bf33c429a95a7490aff0a4dceabbde720aa98e99290e97c4b5f48e1
0x1457b: Mozilla/5.0 (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko
0x147af: Msi.dll
0x14827: user32
0x14845: advapi32
0x1485e: shell32
0x14c91: windir=
0x14e91: mshtml.dll
0x14fc0: isidMedozd.com.ar/wp-includes/nHMoYlbGLWls101.qxd
0x154e0: Software\Microsoft\Windows\CurrentVersion\RunOnce
0x15ea8: C:\Program Files\qga\qga.exe
0x15f21: C:\Program Files\Qemu-ga\qemu-ga.exe
Payload URL: http://ozd[.]com[.]ar/wp-includes/nHMoYlbGLWls101.qxd
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Threat Report H2 2025 (PDF)](https://web-assets.esetstatic.com/wls/en/papers/threat-reports/eset-threat-report-h22025.pdf)
  * [Unit 42 Malware Detection Accuracy & GuLoader Analysis](https://unit42.paloaltonetworks.com/malware-detection-accuracy)
