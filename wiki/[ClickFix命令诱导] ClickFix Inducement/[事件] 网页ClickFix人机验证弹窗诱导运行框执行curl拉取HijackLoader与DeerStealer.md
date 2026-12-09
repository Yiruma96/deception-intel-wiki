# [事件] 网页ClickFix人机验证弹窗诱导运行框执行curl拉取HijackLoader与DeerStealer

* **攻击类型**：ClickFix 命令诱导（网页伪造人机验证弹窗 + 剪贴板静默写入编码 PowerShell + `curl` 拉取 MSI 安装包 + HijackLoader DLL 劫持/模块踩踏加载 DeerStealer 窃密器）
* **活跃时间与地区**：2025年5月（eSentire 威胁响应团队 TRU 持续监测，报告发布于 2025年6月12日） · 全球范围（Windows 终端）。定量指标：eSentire TRU 在 2025年5月捕获多起试图下载并执行 HijackLoader 并最终投递 `DeerStealer`（又名 `XFiles` / `XFiles Spyware`）的入侵事件；该商业窃密器由暗网账号 `@LuciferXfiles` 按月分四档订阅售卖（`Premium` $200/月、`Thief` $450/月、`Thief+` $1,500/月、`Professional` $3,000/月，其中 `$450/月` 起的 `Thief` 档位即打包提供 `HTML WIN+R (Run Prompt) ClickFix` 诱骗脚本）；支持窃取 50+ 浏览器凭据、800+ 浏览器扩展、14+ 类加密货币剪贴板地址替换（Clipper）及最高 30 FPS 的 Hidden VNC 远控。
* **涉事软件与样本**：
  * **恶意家族**：`HijackLoader`（2023 年首次出现，擅长通过加密 PNG 隐写或伪装文件存储配置与模块）与 `DeerStealer` / `XFiles Spyware`。
  * **恶意下载域名与安装载体**：`hxxps://luckyseaworld[.]com/now.msi`（下载落地至 `%AppData%\now.msi`）。
  * **被滥用的合法签名程序与投递组件**：合法签名 COMODO Internet Security 组件 `EngineX_Co64.exe`、未签名劫持 DLL `cmdres.dll`、合法签名 Q-Dir 文件管理器（被重命名为 `SecureLoader_test.exe`）、模块踩踏目标系统 DLL（`vssapi.dll`、`input.dll`、`d3d9.dll`）、加密载荷文件 `Bairrout.xd` 及 HijackLoader 配置/模块文件 `Kleanmean.py`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页重定向进入假人机验证页

* **行为序列与强迫交互**：
  1. **钓鱼重定向触达**：受害者在浏览网页过程中被重定向至攻击者搭建的 ClickFix 钓鱼验证页面。
  2. **高仿人机校验界面阻断**：页面整体呈灰色遮罩背景，中央弹出灰底卡片式验证窗口，要求访客证明自己是人类后方可继续访问目标内容，界面中央配有带刷新图标的深蓝色 `"I'm not a robot"` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【假人机验证主界面文案（eSentire 报告图 2 实拍）】**
> * 主标题：`"Verify You Are Human"`（“验证您是真人”）
> * 引导副标题：`"Please verify that you are a human to continue."`（“请验证您是真人以继续。”）
> * 验证按钮：`"I'm not a robot"`（“我不是机器人”）

#### 阶段 2：点击按钮静默写入编码 PowerShell 并弹出 `Win + R` 操作卡

* **行为序列与强迫交互**：
  1. **点击触发隐藏剪贴板写入**：当受害者点击 `"I'm not a robot"` 按钮（DOM ID 为 `verifyButton`）时，绑定在点击事件上的 `verify()` 函数立即在后台动态创建一个临时 `<textarea>` 元素，将经过编码的 `powershell.exe -eC ...` 恶意命令填入其中，调用 `document.execCommand("copy")` 写入系统剪贴板并随即移除该 `<textarea>`，受害者全程无感知。
  2. **激活交互式引导弹窗**：紧接着，脚本为页面元素 `recaptchaPopup` 与 `overlay` 添加 `"active"` 类，在按钮正下方弹出白底黑字的 `"Verification Steps"` 三步指引浮层，诱导受害者按快捷键打开 Windows“运行”框、粘贴并回车执行。
* **真实诱骗原话 / 界面文案**：

> **【点击后弹出的分步操作指引卡片原话（eSentire 报告图 2 实拍）】**
> * 弹窗标题：`"Verification Steps"`（“验证步骤”）
> * 第 1 步：`"1. Press Windows Button + R"`（“1. 按下 Windows 键 + R”）
> * 第 2 步：`"2. Press CTRL + V"`（“2. 按下 CTRL + V”）
> * 第 3 步：`"3. Press Enter"`（“3. 按下回车键”）

![阶段 1-2 实景（报告原图）：假人机验证页点击 I'm not a robot 后弹出 Verification Steps（Win+R / Ctrl+V / Enter）引导浮层，右侧 DevTools 源码显示 verify() 静默将 powershell.exe -eC 载荷写入剪贴板](../assets/report_screenshots/p4_cf/www-esentire-com-005c8e150f_1fe45ebc.png)

#### 阶段 3：运行框调用 `curl` 下载 `now.msi` 并借 COMODO 组件侧载 HijackLoader

* **行为序列与强迫交互**：
  1. **执行编码 PowerShell 下载 MSI**：受害者在 `Win + R` 运行框粘贴回车后，解码后的 PowerShell 脚本定义辅助下载函数，调用系统自带 `curl` 工具从 `hxxps://luckyseaworld[.]com/now.msi` 拉取安装包保存至 `%AppData%\now.msi`，随即调用 `msiexec.exe /i` 静默执行安装。
  2. **释放文件并劫持合法签名程序**：`now.msi` 将多份载荷文件（含合法程序、恶意 DLL 及加密载荷 `Bairrout.xd`、`Kleanmean.py`）写入 `C:\ProgramData` 目录，并启动带有 COMODO Internet Security 合法数字签名的 `EngineX_Co64.exe`。
  3. **DLL 侧载与多级模块踩踏（Module Stomping）**：`EngineX_Co64.exe` 按同目录加载逻辑拉起未签名版本的 `cmdres.dll`，其 C 运行时（CRT）初始化路径已被打补丁劫持；`cmdres.dll` 解密 `Bairrout.xd` 并在内存中先后对系统合法 DLL `vssapi.dll`、`input.dll` 实施模块踩踏以激活 HijackLoader 核心 Shellcode。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（命令行执行后全程在后台静默安装与内存侧载）。

#### 阶段 4：挂起进程注入与 DeerStealer 全量凭据、加密钱包收割

* **行为序列与强迫交互**：
  1. **Q-Dir 挂起注入与恢复执行**：HijackLoader 将合法签名的 Q-Dir 工具重命名为 `SecureLoader_test.exe` 并以挂起（Suspended）状态启动，随后从 `Kleanmean.py`（HijackLoader 典型隐写/加密配置载体）解密并解析出最终的 `DeerStealer` 载荷写入目标进程新节区，最后通过对 `d3d9.dll` 实施模块踩踏恢复挂起进程，正式在内存中激活 DeerStealer。
  2. **主机指纹采集与 HTTPS 回连**：DeerStealer 通过注册表 `InstallTime`、`InstallDate`、`MachineGuid` 及 `CPUID` 指令获取 CPU 型号，经加密结构化报文向代理 C2 基础设施（Gasket 代理域名系统）回传上线指纹并拉取配置。
  3. **浏览器内存解 Cookie 与全量窃密**：启动带 `--no-startup-window` 等参数的无窗口 `msedge.exe` / `chrome.exe` 实例从内存提取 Chromium Cookie；横扫 50+ 浏览器、800+ 加密钱包/密码管理/2FA 扩展、10 款桌面钱包（Armory、Atomic、Coinomi、Bitcoin Core、Exodus、Jaxx Liberty、Guarda、Ever Surf、Monero Core、Electrum）、Discord/Telegram、FileZilla/WinSCP、OpenVPN/ProtonVPN、Steam、4 款 VNC 客户端、AnyDesk/RDP、Thunderbird/Outlook 凭据及按规则抓取本地文件，同时驻留剪贴板劫持（Clipper）实时篡改 14+ 类加密货币转账地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **网页端剪贴板投毒脚本（报告图 2 DevTools 实拍）**：
  * 页面通过 `verifyButton.addEventListener('click', verify)` 监听点击事件；`verify()` 函数利用 `document.createElement('textarea')` 写入编码的 `powershell.exe -eC ...` 指令，执行 `select()` 与 `document.execCommand("copy")` 后删除临时节点，同时高亮显示 `recaptchaPopup` 与 `overlay` 指导框。
* **一阶段 PowerShell 下载器反混淆逻辑（报告图 3）**：
  * 解混淆后通过匿名/随机命名函数封装 `curl`（如 `kWERDs` 与 `zPWQQKzb`），将远程 `now.msi` 写入 `$env:AppData + '\now.msi'` 并通过 `msiexec.exe /i` 启动安装。
* **HijackLoader 逆向与载荷解密细节（报告图 5–9）**：
  * **CRT 钩子劫持**：对比合法签名版 `cmdres.dll`，恶意版本对 `__scrt_initialize_crt` 调用点打了跳转补丁，将控制流转入恶意解密例程。
  * **动态 API 哈希解析**：枚举 `kernel32` 导出表，按 `hash_value = (ord(char) + (constant * 2)) & 0xFFFFFFFF` 滚动计算导出名哈希，动态定位 `FatalAppExitW`、`LocalAlloc`、`SetCurrentDirectoryW`、`GetModuleFileNameW`、`CreateFileA`、`GetFileSize`、`ReadFile`、`LoadLibraryA` 与 `VirtualProtect`（模块踩踏 `vssapi.dll` 后再以 `VirtualProtect` 恢复原始内存页权限）。
  * **`Bairrout.xd` 分段解密**：硬编码偏移读取 8 字节头部（前 4 字节 DWORD 为密文长度，后 4 字节 DWORD 为累加密钥），以每 4 字节为单位循环累加密钥完成原位解密；配置模块容器 `Kleanmean.py` 可被公开的 Zscaler HijackLoader 配置提取脚本直接解析。
* **DeerStealer 控制流混淆、虚拟机解密与 C2 报文结构（报告图 10–16）**：
  * **控制流膨胀与低相似度**：构建器生成的不同样本间整体相似度仅约 50%（不同样本的 C2 URL 解密函数相似度低至 44%），基本块中充斥无意义寄存器操作与虚假函数调用。
  * **跳转表简易虚拟机（Jump-table VM）**：每个样本均独立定制基于 `XOR`、`AND` 等位运算的跳转表小型虚拟机用于运行时解密 C2 URL 与敏感字符串。
  * **初始 C2 上线结构体**：报文包含变长处理器字符串（`processor_length` + `processor_string`）、硬编码魔数 `magic1`（`\xA0\xCE`）、4 字节 `install_date`、魔数 `magic2`（`\xCF`）、8 字节 `install_time`、魔数 `magic3`（`\xD9\x24`）、36 字节 `hwid`（`MachineGuid`）及 16 字节 `\xFF` 填充。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [eSentire TRU: DeerStealer Delivered via ClickFix & HijackLoader](https://www.esentire.com/blog/dont-get-caught-in-the-headlights-deerstealer-analysis)
