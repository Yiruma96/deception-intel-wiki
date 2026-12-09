# [APT] Silence金融黑客集团利用同行失陷邮箱投递伪装开户与银行结算请求的帮助文档入侵银行内网案

* **攻击类型**：金融行业定向 APT 鱼叉式网络钓鱼（Spearphishing Attachment）· 恶意编译 HTML 帮助文件（`.chm`）执行 · 服务驻留式伪视频流桌面监控与内网横向窃密
* **活跃时间与地区**：2017 年 9 月发现并持续活跃（各核心模块编译时间戳跨度为 2016 年 7 月 19 日至 2017 年 10 月 12 日，2017 年 11 月由 Kaspersky Securelist 披露） · 受害目标主要集中在俄罗斯商业银行，同时在马来西亚和亚美尼亚发现受感染金融机构 · 披露 1 个 C2 IP 与 11 组恶意组件 MD5 哈希
* **涉事软件与样本**：
  * **仿冒身份与诱饵载体**：借用已被攻陷的其他真实金融机构员工企业邮箱发送俄语公务邮件（以在目标银行开设账户等日常业务请求为由）；武器化 Windows 编译 HTML 帮助文件 `.chm`（MD5 `dde658eb388512ee9f4f31f0f027a7df`，内嵌 `start.htm`）
  * **恶意下载器与后门套件（Silence 木马）**：混淆 `.VBS` 脚本、Win32 Dropper（MD5 `404D69C8B74D375522B9AFE90072A1F4`）、监控与控制服务模块（MD5 `242b471bae5ef9b4de8019781e553b85`，注册为 Windows 服务 `"Default monitor"`）、实时屏幕采集模块 `mss.exe`（MD5 `242b471bae5ef9b4de8019781e553b85`）、C2 反向控制台通信模块（MD5 `6A246FA30BC8CD092DE3806AE3D7FC49`）、远程服务执行工具 `Winexesvc` / `winexesvc.exe`（MD5 `0B67E662D2FD348B5360ECAC6943D69C`，Win64）
  * **C2 与进程间通信管道**：硬编码 C2 IP `185.161.209[.]81`；命名管道 `\\.\pipe\{73F7975A-A4A2-4AB6-9121-AECAE68AABBB}`
  * **补充 IOC 哈希（MD5）**：`15e1f3ce379c620df129b572e76e273f`、`D2c7589d9f9ec7a01c10e79362dd400c`、`1b17531e00cfc7851d9d1400b9db7323`、`324D52A4175722A7850D8D44B559F98D`、`B43f65492f2f374c86998bd8ed39bfdd`、`cfffc5a0e5bdc87ab11b75ec8a6715a4`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用已失陷同行员工真实邮箱投递俄语开户申请鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击团伙首先利用此前已攻陷的金融机构内部网络，控制真实银行员工的企业邮箱账户作为发件跳板，向其他目标银行发送俄语鱼叉式钓鱼邮件，使来信发件身份在银行收件人看来完全真实可信。
  2. 邮件正文以日常同业往来、请求在目标银行开设账户为名义，随信附带一个伪装成业务说明资料的 Windows `.chm`（Microsoft Compiled HTML Help）编译帮助文件附件（MD5 `dde658eb388512ee9f4f31f0f027a7df`），诱导银行工作人员双击打开查看。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者利用已被感染金融机构的真实员工邮箱地址发信，在俄语邮件中以在目标银行开立账户等日常业务请求作为社会工程诱饵，降低收件人的怀疑（"The cybercriminals using Silence send spear-phishing emails as initial infection vectors, often using the addresses of employees of an already infected financial institution, with a request to open an account in the attacked bank. The message looks like a routine request."）。

#### 阶段 2：双击打开 `.chm` 帮助文档自动触发 `start.htm` 脚本下载落地 Dropper

* **行为序列与强迫交互**：
  1. 受害银行职员双击打开 `.chm` 附件后，系统帮助查看器自动解析并执行包内嵌入的 HTML 页面 `start.htm`。
  2. `start.htm` 内含的恶意 JavaScript 无需用户进一步点击提示，直接从硬编码 URL 下载并执行经过混淆的 `.VBS` 脚本；该 `.VBS` 脚本随即再次联网下载最终的 Win32 二进制 Dropper（MD5 `404D69C8B74D375522B9AFE90072A1F4`）并在终端上运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Dropper 回传受害机标识并注册多个 Windows 恶意服务持久化驻留

* **行为序列与强迫交互**：
  1. Dropper 运行后通过 HTTP GET 请求连接 C2 服务器并上报生成的受害主机唯一 ID，随后拉取后续功能载荷并使用 `CreateProcess` 启动执行。
  2. 所有功能载荷均被注册为 Windows 系统服务以实现隐蔽持久化驻留，其中包括核心监控与控制服务 `"Default monitor"`（MD5 `242b471bae5ef9b4de8019781e553b85`）以及控制台反向连接服务（MD5 `6A246FA30BC8CD092DE3806AE3D7FC49`）。
  3. `"Default monitor"` 服务启动后创建硬编码命名管道 `\\.\pipe\{73F7975A-A4A2-4AB6-9121-AECAE68AABBB}`，解密内置数据块释放 `mss.exe` 至 Windows 临时目录，并调用 `CreateProcessAsUserA` 在用户桌面会话中启动屏幕采集进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：连续录制银行职员桌面伪视频流摸清业务软件并横向实施资金盗窃

* **行为序列与强迫交互**：
  1. 屏幕采集模块 `mss.exe` 持续调用 Windows GDI 与系统 API（`CreateCompatibleBitmap`、`GdipCreateBitmapFromHBITMAP`）高频截取受害银行员工当前活动屏幕画面，通过命名管道传回监控服务拼接为实时伪视频流（pseudo-video stream）。
  2. 攻击者通过长期潜伏银行内网、观看操作员日常工作录屏，掌握目标银行内部业务运转流程与所使用的专有金融软件。
  3. 与此同时，C2 反向控制台服务连接硬编码 IP `185.161.209[.]81`，通过 `cmd.exe` 执行控制台命令，并利用 `sc create` 部署额外模块或配合基于 Linux `winexe` 的 `winexesvc.exe` 服务在内网横向移动执行远程命令，在充分摸清内部流程后实施大额资金窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`.chm` 多级脚本触发链与 Dropper**：
  * `.chm` 压缩包（`dde658eb388512ee9f4f31f0f027a7df`）打开即运行 `start.htm` 内嵌 JavaScript，依次拉取混淆 `.VBS` 与 Win32 Dropper（`404D69C8B74D375522B9AFE90072A1F4`，编译于 `2017-10-12 02:53:12`），Dropper 通过 GET 请求携带受害者 ID 从 C2 拉取载荷并以 `CreateProcess` 启动。
* **服务驻留、跨进程命名管道与 GDI 伪视频流录制**：
  * 监控与控制服务注册名：`Default monitor`；进程间通信命名管道：`\\.\pipe\{73F7975A-A4A2-4AB6-9121-AECAE68AABBB}`。
  * 服务端解密释放 `%TEMP%\mss.exe` 并通过 `CreateProcessAsUserA` 以当前交互用户权限运行，避免服务进程在 Session 0 中无法截取用户桌面；`mss.exe` 借助 `CreateCompatibleBitmap` 与 `GdipCreateBitmapFromHBITMAP` 连续捕获位图并写入命名管道形成伪视频流。
* **API 动态解析与俄语键盘映射 C2 指令**：
  * 反向控制台服务（`6A246FA30BC8CD092DE3806AE3D7FC49`，编译于 `2017-06-08 03:28:44`）初始化时解密 Windows API 名称并通过 `LoadLibrary` / `GetProcAddress` 动态解析，连接硬编码 C2 IP `185.161.209[.]81`。
  * C2 响应指令采用俄语键盘布局对应的拉丁字母音译（Transliteration）关键字：`"htrjyytrn"`（俄语 `"реконнект"`，即 `reconnect`）、`"htcnfhn"`（俄语 `"рестарт"`，即 `restart`）及 `"ytnpflfybq"`（俄语 `"нет заданий"`，即 `no tasks`），其余指令则直接传入新起的 `cmd.exe` 进程执行（常通过 `sc create` 安装新服务模块）。
* **横向渗透辅助工具**：
  * 在部分受害终端上检出 `Winexesvc`（`0B67E662D2FD348B5360ECAC6943D69C`，Win64，编译于 `May 18 03:58:26`），系攻击者从 Linux 端运行 `winexe` 针对内网 Windows 服务器远程创建并注册 `winexesvc.exe` 服务以执行命令，功能类似 `psexec`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silence – a new Trojan attacking financial organizations - Kaspersky Securelist](https://securelist.com/the-silence/83009)
  * [Silence: Moving into the darkside of financial institutions - Group-IB](https://www.group-ib.com/media-center/press-releases/silence)
