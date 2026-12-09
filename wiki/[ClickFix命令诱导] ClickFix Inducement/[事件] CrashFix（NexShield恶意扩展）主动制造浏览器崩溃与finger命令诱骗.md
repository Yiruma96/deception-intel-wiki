# [事件] CrashFix（NexShield恶意扩展）主动制造浏览器崩溃与finger命令诱骗

* **攻击类型**：ClickFix 演化变种（CrashFix 浏览器扩展主动制造拒绝服务崩溃 + 假异常修复诱导 + `finger.exe` LOLBin 投递 RAT）
* **活跃时间与地区**：2026 年 1 月（KongTuke 组织自 2025 年初被持续追踪，自 2025 年 12 月起启用 `finger.exe` 载荷链路，NexShield 扩展于 2026 年 1 月 14 日仍在 Chrome 应用商店在线，Huntress 于 2026 年 1 月 16 日披露） · 主要针对 Windows 企业 Active Directory 域内终端
* **涉事软件与样本**：
  * **威胁组织**：**KongTuke**
  * **恶意扩展**：**NexShield**（Chrome 官方商店高仿开源拦截器 `uBlock Origin Lite`，版本号 `2025.1116.1842`，ID `cpcdkmjddocikjdkbbeiaafnpdbdafmi`，注册邮箱 `alaynna6899@gmail.com`）；CRX 安装包 SHA-256 `c46af9ae6ab0e7567573dbc950a8ffbe30ea848fac90cd15860045fe7640199c`；核心脚本 `background.js` SHA-256 `fbfce492d1aa458c0ccc8ce4611f0e2d00913c8d51b5016ce60a7f59db67de67`；扩展遥测 C2（错拼仿冒）`nexsnield[.]com`
  * **载荷投递与远控家族**：滥用系统工具 `finger.exe`（复制为 `%temp%\ct.exe`）连接 `199.217.98[.]108`；面向域主机投递便携 WinPython（`WPy64-31401`，托管于 Dropbox `b1.zip`）与 Python 远控 **ModeloRAT**（`modes.py`，SHA-256 `c15f44d6abb3a2a882ffdc9b90f7bb5d1a233c0aa183eb765aa8bfba5832c8c6`，C2 IP `170.168.103[.]208`、`158.247.252[.]178`，自启项 `HKCU\Software\Microsoft\Windows\CurrentVersion\Run\MonitoringService`）；面向非域工作组主机测试 DGA `.top` 域名与 **GateKeeper** .NET 加载器（`16933906614.dll`，SHA-256 `6399c686eba09584bbbb02f31d398ace333a2b57529059849ef97ce7c27752f4`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告引流与官方商店高仿扩展潜伏

* **行为序列与强迫交互**：
  1. 受害者在 Google 搜索浏览器广告拦截器时点击恶意赞助广告，跳转至 Chrome 官方应用商店安装看似合法的 `NexShield` 扩展（代码整体克隆自 Raymond Hill 的开源项目 `uBlock Origin Lite`，仅在文件头篡改不存在的 GitHub 仓库地址并将名称替换）。
  2. 安装后扩展生成 UUID 并向错拼域名 `nexsnield[.]com` 回传安装、更新及卸载遥测；为割裂安装行为与异常表现之间的因果联想，扩展调用 Chrome Alarms API 设定 60 分钟延迟触发器及此后每 10 分钟周期触发的定时任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意制造 10 亿次端口循环崩溃（Browser DoS）

* **行为序列与强迫交互**：
  1. 潜伏满 60 分钟且满足 C2 连通性及扩展弹窗曾被交互等前置条件后，扩展写入本地存储时间戳并执行 `makeBatch()` 函数，在单轮迭代中尝试建立 10 亿次（`1e9`）`chrome.runtime` 端口连接并通过异步零延迟递归延续死循环。
  2. 浏览器内部消息通道与内存被迅速耗尽，出现标签页冻结、CPU 飙升直至彻底卡死，迫使受害者强制结束进程并重启浏览器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：重启劫持弹出假“异常中止”修复框并投毒剪贴板

* **行为序列与强迫交互**：
  1. 浏览器重启时，启动监听检测到先前写入的时间戳，随即移除标记并弹出居中的 400×600 伪造修复窗口（指向攻击者 `/whats-new` 页面），声称浏览器“异常停止”且存在威胁浏览数据的安全隐患；页面同时屏蔽 `F12`、开发工具快捷键、右键菜单与文本拖拽以防检测。
  2. 用户点击 `"Run Scan"` 后，界面转为提示检测到安全问题，引导按下 `Win + R` → `Ctrl + V` → `Enter` 执行“修复”，后台同步将调用 `finger.exe` 的恶意命令行静默写入剪贴板（页面明面仅展示 `edge.exe -fix-browser -hash=...` 诱饵文本）；若用户直接关闭弹窗而未卸载扩展，10 分钟后定时循环将再次触发崩溃，形成强迫闭环。
* **真实诱骗原话 / 界面文案**：

> **【假浏览器异常中止与安全扫描弹窗】**
> * `"Microsoft Edge stopped abnormally."`（Microsoft Edge 异常停止。）
> * `"Microsoft Edge has detected potential security threats that may compromise your browsing data."`（Microsoft Edge 检测到可能危及您浏览数据的潜在安全威胁。）
> * `"Run Scan"`（运行扫描）
> * `"Help make Microsoft Edge better by reporting current system information."`（通过报告当前系统信息帮助改进 Microsoft Edge。）
> * `"Security issues detected"`（检测到安全问题）

![阶段 3 实景（报告原图）：重启后弹出的伪造 Microsoft Edge 异常终止安全告警窗与 Run Scan 诱饵按钮](../assets/report_screenshots/p4_cf/www-huntress-com-b356f70d5f_e9c876d2.png)

#### 阶段 4：滥用 `finger.exe` 分流域内终端并植入 ModeloRAT

* **行为序列与强迫交互**：
  1. 受害者在运行框粘贴回车后，命令将系统内置 `finger.exe` 复制为 `%temp%\ct.exe`，连接攻击者服务器拉取经 ROT 字符编码混淆的 PowerShell 载荷，经多层 Base64 与异或解码后在内存中执行系统侦察。
  2. 脚本探测 50 余种分析调试工具及虚拟机特征后，查询安全软件信息并将主机划分为工作组（标记 `ABCD111`）或 AD 域控成员（标记 `BCDA222`）上报 C2 决定后续载荷：
     - **企业域控环境**：通过 Dropbox 链接拉取便携版 WinPython 压缩包，解压后使用 `pythonw.exe` 静默启动 **ModeloRAT**（`modes.py`）并写入注册表自启项以维持长期内网立足点。
     - **非域个人主机**：走向另一条包含每周轮换 10 个 `.top` 域名的 DGA 链路与 **GateKeeper** .NET 加载器分支（Huntress 测试时该分支返回 `"TEST PAYLOAD!!!!"` 占位响应，疑处于开发测试或低优先级状态）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **扩展差分化植入与反排查设计**：对比官方 `uBlock Origin Lite`（`2025.1116.1841`），`NexShield` 仅将 `background.js` 体积增加 3,276 字节（约 14%）用于植入 UUID 遥测、Alarms 延时调度及 `makeBatch()` 资源耗尽逻辑，并借窗口快捷键屏蔽与时间戳循环强迫受害者不断触发崩溃恢复提示。
* **ModeloRAT 与 GateKeeper 对抗逻辑**：
  * **ModeloRAT（Python）**：大量使用冗长伪技术命名（如 `UnnecessarilyProlongedCryptographicMechanismImplementationClass`、`PrimaryOperationalController`、`CentralCommunicationController`）并在文件尾部填充约 70 行无效递归与冗余类，增加人工逆向认知负荷；采用逐字符拼接隐藏硬编码 C2 IP，通信基于随机 16 字节密钥的 RC4 加密与 `zlib` 压缩（80 端口 `/beacon/{client_id}`），支持 EXE/DLL/Python 脚本投递、PowerShell 执行及基于本机 `AppData`/`ProgramData` 真实软件目录名叠加随机数字的持久化伪装（如 `Spotify47`、`Adobe2841`）。
  * **GateKeeper（.NET）**：将加密字节数组藏于编译器生成的 `<Module>.<>c` 结构中并叠加 PBKDF2+AES-256-CBC 与二次 XOR 双层解密；通过查询 WMI 显卡/缓存与调试器窗口标题累加构造“硬件/沙箱评分”（物理机与沙箱分值相差数十倍），由 C2 依据上报的 `key=` 评分决定是否下发真实二阶段，同时利用 `AmsiScanBuffer` 内存补丁与 Unicode 规范化绕过扫描。
* **核心检测与防御锚点**（聚焦执行、防御规避与命令控制高阶战术）：拦截非管理用途调用或复制重命名 `finger.exe` 连接公网 IP 并向 `cmd` 管道输出；监控 `pythonw.exe` 派生隐藏窗口 PowerShell 进程及读取伪装正常软件命名的 `Run` 自启键值；对新安装即申请高危权限的仿冒浏览器扩展和异常 15 字符 `.top` 域名或 80 端口裸 IP 心跳实施告警阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dissecting CrashFix: KongTuke's New Toy - Huntress (2026-01-16)](https://www.huntress.com/blog/malicious-browser-extention-crashfix-kongtuke)
