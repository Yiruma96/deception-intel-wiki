# [sample] Gozi / Ursnif 欧洲网银木马 2.09 MB 符号查表数组 VBScript 样本（36599208287637_182387937827.vbs · 假 MS Word 错误弹窗计时反沙箱与 regsvr32 加载载荷 · 54663fd1）

* **攻击类型**：其他用户行为诱骗（Windows VBScript 符号常量查表加壳、交互式假错误弹窗计时反沙箱与 WMI 派生 regsvr32 加载 / Script Packer + User-Interaction Anti-Sandbox） · 伪装成数字编号财务附件 VBScript 脚本（`2.09 MB`），运行后弹出嵌入当前登录用户名的假 `MS Word` 模态报错框计时检测人工操作（关闭耗时 `< 2 秒` 即陷入死循环阻断分析），校验 `%TEMP%` 文件数后通过 `306` 个大小写混淆 `Const` 映射表解码 `78` 段符号数组重建 `719 KB` 内嵌 ZIP 压缩包，释放 `1.07 MB` 伪 `.txt` 后缀 Win32 DLL 并借 `winmgmts:Win32_Process` 调用 `regsvr32.exe -s` 无声执行
* **活跃时间与地区**：2024-11-26 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面端用户（原档案关联欧洲主流网银 WebInject 攻击木马家族 `Gozi / Ursnif`）；具体受害国家、感染规模与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **诱饵载体文件名**：`36599208287637_182387937827.vbs`（原档案记录交付文件名；`2,097,979` 字节纯文本 VBScript，头部含 `78` 组两字符符号数组，尾部含 `306` 条大小写随机化 `CoNsT` 常量定义）
  * **恶意家族与归属标签**：`Gozi / Ursnif`（`ISFB` / `Gozi-Ursnif-Banker-VBS`；MalwareBazaar 归档标签：`Gozi, vbs`）
  * **内嵌释放文件与执行链产物（本地静态完整解码实测）**：
    * 感染防重入标记：`%TEMP%\puVohgpEN`（写入内容 `PpkkVoZk`）
    * 过渡拼装归档：`%TEMP%\xYLpcOS.txt` -> 重命名为 `%TEMP%\xYLpcOS.txt.zip`（`719,713` 字节标准 ZIP 压缩包）
    * 解压释放二阶段载荷：`%TEMP%\larbYbcl.txt`（`1,077,309` 字节 x86 Win32 PE/DLL，魔数 `MZ`，SHA-256：`05b508103f8f3d634d04cdfb0eaa52ca2be07638a6d23a749888029dc6d1fee5`，内含 `tabletoc.dll` 初始化日志特征与 `KERNEL32.dll`、`user32.dll`、`SHLWAPI.dll` 导入）
  * **SHA-256**：`54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gozi-Ursnif-Banker-VBS_54663fd1d131_54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gozi-Ursnif-Banker-VBS_54663fd1d1312b20.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以数字编号财务附件 `.vbs` 投递并借 2.09 MB 符号查表掩盖全篇载荷

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将 `2,097,979` 字节的 VBScript 投递器命名为数字编号样式 `36599208287637_182387937827.vbs`，假借企业财务单据或编号回执主题诱导用户双击运行。
  2. 脚本全篇不出现任何明文 API 名称、文件路径或数字字节流：前段将 `719,713` 字节压缩载荷拆分为 `78` 个由两字符符号组成的 `array(r5,G2,E1,R9,...)` 数组并层层赋予别名；文件最末尾集中配置 `306` 条大小写随机混排的 `CoNsT` 数值常量映射表（例如 `COnst Y8=231:COnST a7=113:CoNst n2=107`），所有数值均预先叠加 `82` 偏移，静态读取完全无法直接识别恶意意图。
* **真实诱骗原话 / 界面文案**：原文未披露邮件投递正文话术（仅以长数字编号形式 `.vbs` 文件名伪装财务文档）。

#### 阶段 2：弹出伪造 `MS Word` 报错框计时检验人工交互并实施沙箱环境排查

* **行为序列与强迫交互**：
  1. 受害者双击 `.vbs` 触发 `wscript.exe` 执行后，入口最先进入欺骗与人机检测函数 `kkAYIeRXn()`：记录起始时间 `xuNgXsvwF = Now()`，并通过 `WScript.Network` 读取当前主机登录用户名。
  2. 脚本调用 `MsgBox(..., vbSystemModal+vbExclamation, "MS Word")` 强制置顶弹出带黄色感叹号图标的系统级报错窗口，并把当前用户名填入提示语中，以此伪装成 Word 打开失败的正常错误，消除受害者双击后未看到文档界面的疑虑。
  3. 弹窗被点击关闭后，脚本立刻比对关闭耗时 `DateDiff("s", xuNgXsvwF, kbUbsEw) < 2`：若耗时低于 2 秒（典型自动化沙箱自动点击确认按钮特征），即跳入延迟陷阱函数 `hZdHfZlp()` 执行大计数循环（且在特定条件下递归自调用陷入死循环）；随后 `KlAlkRpH()` 再核验 `%TEMP%` 目录文件总数是否少于 `2` 个，同样以耗尽超时阻止空沙箱分析；最后 `cCirwlq()` 写入 `%TEMP%\puVohgpEN`（内容 `PpkkVoZk`）作为单实例防重入标记。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Microsoft Word 系统模态报错弹窗（静态解码自脚本函数 `kkAYIeRXn`）】**
> * 弹窗标题：`"MS Word"`（英语：MS Word）
> * 弹窗正文：`"User <UserName>  An unexpected error has occurred. Your request cannot be processed at this time. Please try again later. (0x3718310) "`（英语：“用户 `<当前Windows用户名>` 发生意外错误。您的请求目前无法处理。请稍后再试。(0x3718310)”）

#### 阶段 3：查表解码还原 719 KB 内嵌 ZIP 归档并释放伪 `.txt` 载荷

* **行为序列与强迫交互**：
  1. 通过人机交互计时校验后，函数 `WZhIbVa()` 实例化两个 `ADODB.Stream` 流对象，并借助解码函数 `iiSIvBy()` 利用 VBScript 标识符大小写不敏感特性反查尾部 `306` 个 `Const` 映射表，逐字节执行 `ChrW(x - 82)` 还原操作。
  2. 脚本按 `qYipbtqxh` 序列依次将 `78` 段数组解码写为文本流，经 `ISO-8859-1` 字符集转换写盘为 `719,713` 字节的 `%TEMP%\xYLpcOS.txt`。
  3. 随后函数 `ZKDRYstDN()` 通过 `Scripting.FileSystemObject` 将 `xYLpcOS.txt` 改名为 `%TEMP%\xYLpcOS.txt.zip`，再利用 `Shell.Application` 的 `NameSpace().copyHere(..., 16)` 静默解压出内含的 `1,077,309` 字节二进制载荷 `%TEMP%\larbYbcl.txt`，并立即删除中间 `.zip` 文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借助 WMI 进程脱离调用 `regsvr32.exe -s` 加载执行二阶段银行木马

* **行为序列与强迫交互**：
  1. 函数 `cPrSlkfG()` 通过 WMI 接口 `GetObject("winmgmts:Win32_Process")` 调用 `.Create(...)` 异步创建脱离 `wscript.exe` 进程树的新系统进程。
  2. 传入的启动命令为 `%SystemRoot%\System32\regsvr32.exe -s %TEMP%\larbYbcl.txt`，借合法组件 `regsvr32.exe` 静默参数（`-s`）直接装载名为 `.txt` 的 `1,077,309` 字节 Win32 DLL 可执行体。
  3. 依据原档案与 MalwareBazaar `Gozi` 情报归属，该二阶段 DLL（静态提取含 `tabletoc.dll` 消息日志特征与 `KERNEL32` / `user32` / `SHLWAPI` 导入）用于向主流浏览器进程注入模块，对欧洲主流网银登录及转账表单实施内存级 WebInject 窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层符号查表与大小写混淆结构（实样 `54663fd1...vbs`，2,097,979 字节）**：
  * **数组数据区**：78 段 `array(...)` 数据数组，共包含 `719,713` 个符号元素，经查表并 `- 82` 还原为完整标准 ZIP 归档（`PK\x03\x04` 头），唯一条目 `larbYbcl.txt` 解压后为 `1,077,309` 字节 x86 PE/DLL（`MZ` 头，SHA-256：`05b508103f8f3d634d04cdfb0eaa52ca2be07638a6d23a749888029dc6d1fee5`）。
  * **常量映射表区**：文件末尾共 `306` 条随机大小写混拼的 `CoNsT` 语句，利用 VBScript 标识符大小写不敏感特性实现源码级混淆。
* **核心解码、`MsgBox` 反沙箱门控与静态还原后明文片段（提取自本地 `.vbs` 实样）**：

```vbscript
' 1. 偏移 -82 查表字符还原函数
fUNCTiOn iiSIvBy(rNLsyviZg)
  iRPxIhqn=0 : cotdJRmKY=""
  Do whILE iRPxIhqn =< UBouNd(rNLsyviZg)
    cotdJRmKY=cotdJRmKY+ChrW(rNLsyviZg(iRPxIhqn)-82)
    iRPxIhqn=iRPxIhqn+1
  loOP
  iiSIvBy=cotdJRmKY
enD fUNCTiOn

' 2. 假 MS Word 系统弹窗与 <2 秒关闭反沙箱门控 (kkAYIeRXn 解码等效逻辑)
xuNgXsvwF = Now()
GwZkjSWK = CreateObject("WScript.Network").UserName
FsJmnlfo = MsgBox("User " & GwZkjSWK & "  An unexpected error has occurred. Your request cannot be processed at this time. Please try again later. (0x3718310) ", vbSystemModal + vbExclamation, "MS Word")
kbUbsEw = Now()
If DateDiff("s", xuNgXsvwF, kbUbsEw) < 2 Then hZdHfZlp()

' 3. ADODB.Stream 重建 ZIP 解压并通过 WMI 拉起 regsvr32 (WZhIbVa / ZKDRYstDN / cPrSlkfG 解码等效逻辑)
' - 写入 %TEMP%\xYLpcOS.txt (ISO-8859-1, 719,713 B) -> 重命名为 .zip -> Shell.Application.CopyHere 解出 larbYbcl.txt (1,077,309 B)
' - 执行: GetObject("winmgmts:Win32_Process").Create "%SystemRoot%\System32\regsvr32.exe -s %TEMP%\larbYbcl.txt", null, null, processid
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `Gozi-Ursnif-Banker-VBS_54663fd1d1312b20.vbs` 静态完整解码与内嵌载荷还原整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7/](https://bazaar.abuse.ch/sample/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7/)（来源池：`live_malwarebazaar`；原档案记录交付名 `36599208287637_182387937827.vbs`）
  * **SHA-256**：`54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gozi-Ursnif-Banker-VBS_54663fd1d131_54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gozi-Ursnif-Banker-VBS_54663fd1d1312b20.vbs`
  * **关联本地历史归档路径**：[54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/54663fd1d1312b20/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs)；[54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/54663fd1d1312b20/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip)
