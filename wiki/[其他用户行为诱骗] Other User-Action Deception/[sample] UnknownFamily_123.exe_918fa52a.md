# [sample] UnknownFamily_123.exe_918fa52a（Go 编译多模假进度条诱饵与 ChromeKatz App-Bound 凭据窃密远控实样）

* **攻击类型**：其他用户行为诱骗 · 伪装系统/软件进度弹窗执行窃密与远控木马（多模态假进度条社会工程诱饵 + 浏览器 App-Bound Cookie/密码窃取 + 全功能远控）
* **活跃时间与地区**：2026-08-01 05:53:40 首次捕获（MalwareBazaar，原始提交文件名 `123.exe`） · 面向 Windows 桌面终端用户；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **伪装载体与界面模式**：原始交付文件 `123.exe`（Windows x64 GUI 可执行程序，PE 子系统 `IMAGE_SUBSYSTEM_WINDOWS_GUI`、`0x8664`、编译时间戳清零 `1970-01-01 00:00:00`，体积 `8,113,978` 字节）；内置多场景假进度弹窗模板，支持伪装系统更新/软件安装向导、浏览器更新、DirectX 组件安装与 PDF 文档加载界面
  * **恶意家族与编译特征**：`UnknownFamily`（Go `go1.26.4` 编译自研远控与窃密代理，工程内部模块含 `cmd/agent`、`internal/chromekatz`、`internal/protocol`）
  * **涉事网络与配置机制**：配置通过 `obfvars_gen.go`、`main.xdcfgServer`、`main.xdcfgSecret`、`main.xdcfgAgentID` 与 `main.rot13` 混淆存储，并内置 DNS 回退（`main.tryDNSFallback`）及本地状态/服务监听能力；静态未直接暴露明文 C2 域名或 IP
  * **SHA-256**：`918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UnknownFamily_918fa52ae45e_918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/UnknownFamily_918fa52ae45ed60b.exe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工投递诱导双击运行 GUI 可执行程序

* **行为序列与强迫交互**：
  1. 受害者获取伪装为正常文档、安装包或更新程序的 `123.exe` 并双击启动；因 PE 头子系统设为 Windows GUI（`subsys=2`），进程启动时不弹出黑色命令行控制台窗口，降低用户警觉。
  2. 样本首先执行单实例互斥锁检查（`ensureSingleInstance`、`instanceMutexName`）并加载混淆运行时配置（`initConfig`、`loadRuntimeConfig`、`applyRuntimeConfig`），同步检测自身是否以投放器模式运行（`runDropperMode`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外层投递通道（如邮件或网页）的具体话术。

#### 阶段 2：弹出高仿真多模伪装进度窗口掩护后台驻留

* **行为序列与强迫交互**：
  1. 程序在独立协程中调用 `showProgressWindow` 与 `dlgRunProgressWindow`，通过原生 Win32 GUI 绘制（`dlgWndProc`、`dlgDrawLogo`、`dlgDrawProgressBar`、`CreateDIBSection`）向受害者展示带图标与进度条的模态等待窗口。
  2. 窗口依据运行时样式配置（`windowStyle`、`dlgActiveStyle`）切换不同伪装主题（`Windows`、`directx`/`DirectX`、`browser`、`pdfview`），在受害者等待“文档打开”“浏览器更新”或“安装程序校验组件”期间掩盖恶意模块初始化。
* **真实诱骗原话 / 界面文案**：

> **【文档/PDF/浏览器更新伪装窗口界面文案（静态字符串实测）】**
> * `"Opening document..."`（英语：“正在打开文档……”）
> * `"Opening PDF file..."`（英语：“正在打开 PDF 文件……”）
> * `"Updating your browser"`（英语：“正在更新您的浏览器”）
> * `"Finalising display..."`（英语：“正在完成显示设置……”）
>
> **【通用安装与系统修复伪装进度框文案（静态字符串实测）】**
> * `"Preparing to install..."`（英语：“正在准备安装……”）
> * `"Please wait while Setup downloads required components..."`（英语：“安装程序正在下载所需组件，请稍候……”）
> * `"Verifying digital signature..."`（英语：“正在验证数字签名……”）
> * `"Extracting package contents..."`（英语：“正在提取安装包内容……”）
> * `"Defragmenting file segments..."`（英语：“正在整理文件分段……”）
> * `"Verifying package integrity..."`（英语：“正在验证安装包完整性……”）
> * `"Fixing your network connection"`（英语：“正在修复您的网络连接”）
> * `"Configuring your system..."`（英语：“正在配置您的系统……”）
> * `"Downloading and Installing"`（英语：“正在下载并安装”）
> * `"Click Close to exit Setup."`（英语：“单击“关闭”退出安装程序。”）

#### 阶段 3：AMSI 绕过、安全态势侦察与持久化驻留

* **行为序列与强迫交互**：
  1. 驻留模块调用 `main.patchAmsi` 针对 `amsi.dll` 的 `AmsiScanBuffer` 实施内存修补，并探测主机上运行的终端安全软件（含 `bitdefender`、`crowdstrike`、`sentinelone`、`trend micro`、`cylance` 等字符串匹配逻辑）、Microsoft Defender 排除路径（`collectDefenderExclusions`）及 UAC 配置级别（`collectUACLevel` / `ConsentPromptBehaviorAdmin`）。
  2. 样本通过注册表 Run 键（`collectRunKeys` / `regSetString`）、启动文件夹与计划任务（`ensurePersistence`、`scheduleTask`、`launchViaSchtask`、`DisallowStartIfOnBatteries`）建立持久化，并启动持久化看门狗（`startPersistWatchdog`）防止驻留项被清理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段交互话术（后台静默执行，未向用户弹出授权提示框）。

#### 阶段 4：ChromeKatz App-Bound 凭据收割与全量端侧远控窃密

* **行为序列与强迫交互**：
  1. 凭据窃密模块调用内置 `internal/chromekatz` 对 Chrome、Edge（含 124/130+ 新旧 Cookie 结构 `CanonicalCookieChrome130`、`CanonicalCookieEdge130`）、Vivaldi、Thorium 及 Firefox 进行扫描：对 Chromium 系通过 `extractAppBoundKey` 与远程线程内存注入（`virtualAllocEx`、`writeProcessMemory`、`createRemoteThread`、`buildDecryptShellcode`）解密 App-Bound 加密 Cookie 与密码；对 Firefox 通过 `DumpKey4NssPrivate`、`mozDecrypt3DES`、`mozDecryptPBES2` 解析 `key4.db` 与登录数据库，打包为 `_chromekatz/%s.json` 与 `_chromekatz/p_%s.json` 上传。
  2. 远控与监控模块同步启用键盘与剪贴板监听（`AddClipboardFormatListener`、`RegisterRawInputDevices`、`klHandleClipboard`、`klHandleRawInput`）、前景窗口追踪（`startWindowMonitor`）、定时截屏（`takeScreenshot`、`sessionScreenshot`）、摄像头与麦克风采集（`captureWebcam`、`captureAudio`）、USB 设备文件监控（`startUSBMonitor`）及文件系统遍历回传，经 `connectLoop` 与 `uploadWorker` 持续外传至 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PE 结构与 Go 编译包拓扑**：
  * 样本为 8 节区（`.text`、`.rdata`、`.data`、`.pdata`、`.xdata`、`.idata`、`.reloc`、`.symtab`）Windows x64 GUI PE 文件，使用 `go1.26.4` 构建；源码工程路径前缀经随机标识符混淆，核心包结构如下：
    * `cmd/agent`：`main.go`、`config.go`、`obfvars_gen.go`、`dialog_windows.go`、`dropper_windows.go`、`persist_windows.go`、`posture_windows.go`、`keylog_windows.go`、`camera_windows.go`、`audio_windows.go`、`winmon_windows.go`、`usb_windows.go`、`shell_windows.go`、`fsops_windows.go`、`chromekatz_windows.go`
    * `internal/chromekatz`：`chromekatz.go`、`passwords.go`、`collect.go`、`firefox.go`
    * `internal/protocol`：`protocol.go`
* **可编程多模假弹窗伪装架构**：
  * `dialog_windows.go` 通过结构体 `windowStyle` 与 `dlgActiveStyle` 预先封装 `Windows`、`directx`/`DirectX`、`browser`、`pdfview` 等多套界面风格及 14 条以上标准提示文案，可根据投放场景动态渲染自绘图标（`dlgDrawLogo`）与进度条（`dlgDrawProgressBar`），将恶意落地伪装为常规文档预览或组件更新。
* **配置混淆与静态分析边界**：
  * C2 服务器地址、Agent ID 与通信密钥受 `obfvars_gen.go` 与 `main.rot13` 等机制保护，静态字节扫描仅能提取接口与内部字段名称（`main.xdcfgServer`、`main.xdcfgSecret`、`main.xdcfgAgentID`），未能直接还原明文外联 C2 域名或 IP。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档：918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593](https://bazaar.abuse.ch/sample/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593/)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593`）：[https://bazaar.abuse.ch/sample/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593/](https://bazaar.abuse.ch/sample/918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593/)
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/UnknownFamily_918fa52ae45e_918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/UnknownFamily_918fa52ae45ed60b.exe`
