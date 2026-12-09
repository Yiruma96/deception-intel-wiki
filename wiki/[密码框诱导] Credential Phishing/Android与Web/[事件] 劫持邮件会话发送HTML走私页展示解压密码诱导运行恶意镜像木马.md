# [事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马

* **攻击类型**：高危权限与执行诱导 · 邮件线程劫持（Email Thread Hijacking）+ HTML/SVG 走私（HTML Smuggling）本地重构加密包诱骗运行 ISO 恶意镜像
* **活跃时间与地区**：2022 年 8 月（Menlo Security 剖析 Qakbot HEAT 战役）至 2022 年 12 月（Cisco Talos 披露 SVG 嵌入 HTML 走私新变体，实测样本截获于 2022 年 9 月 28 日并劫持 2020 年 2 月历史邮件）· 全球范围 · Qakbot（自 2007 年活跃的银行木马，兼具凭据窃取、横向传播与勒索投递能力）
* **涉事软件与样本**：
  * **恶意家族**：Qakbot（又名 QBot / Pinkslipbot；Menlo 剖析样本 Botnet ID：`Obama 201`）
  * **仿冒界面载体**：Adobe Acrobat DC / PDF 文档预览页面
  * **核心样本文件与 MD5（Menlo Security 披露）**：
    * HTML 走私附件：`2881945BDF1DB34216CC565FEF4501D4`
    * 加密压缩包：`Report Jul 14 71645.zip`（密码 `abc444`，MD5 `5F57C9BF0923DE15046CCB14E41CE0A6`）
    * 磁盘镜像：`Report Jul 14 71645.iso`（MD5 `0C9164296949B72BF82EC1951AB7AC3B`）
    * 镜像内组件：`Report Jul 14 71645.lnk`（MD5 `622D21C40A25F9834A03BFD5FF4710C1`）、正版 Windows 7 `calc.exe`（MD5 `60B7C0FEAD45F2066E5B805A91F4F0FC`）、侧载恶意库 `WindowsCodecs.dll`（MD5 `21930ABBBB06588EDF0240CC60302143`）、Qakbot 主载荷 `7533.dll`（MD5 `1FFFB3FDB0A4B780385CC5963FD4D40C`）
  * **同期关联变体（Menlo Security 披露）**：外链下载加密 ZIP（`hxxp[://]zigmatravels[.]lk/inmo/Main3173988897[.]zip`，密码 `U523`，MD5 `afd1d504d88971e6f09d89e9dde8aeb8`）、Excel 4.0 宏文档、CVE-2022-30190（Follina，文档 MD5 `7a91b01a037ccbfe6589161643d0a65a`，外部 HTML MD5 `ea48f95ab4f3ca3b0c687a726cb00c49`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持历史往来邮件会话投递 HTML 附件

* **行为序列与强迫交互**：
  1. Qakbot 窃取历史受害者的往来邮件上下文（Cisco Talos 实测案例劫持了 2020 年 2 月 18 日 Lisa 与 Grace 关于签字表单和证件照的真实旧邮件线程），并于 2022 年 9 月 28 日以原发件人名义直接回复该会话。
  2. 回复正文极简自然，借熟悉联系人与真实历史记录降低警惕，诱导收件人双击打开随附的恶意 HTML 附件。
* **真实诱骗原话 / 界面文案**：

> **【劫持历史会话后的钓鱼邮件正文（Cisco Talos 报告截图原话）】**
> * `"Good afternoon, Take a look at the attached file. Thanks,"`（下午好，请查看附件文件。谢谢，）

![阶段 1 实景（报告原图）：Qakbot 劫持 2020 年历史邮件线程并于 2022 年 9 月回复投递恶意 HTML 附件](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-24e5580df1_34d84bed.png)

#### 阶段 2：浏览器打开 HTML 触发 SVG 走私并本地弹窗保存加密 ZIP

* **行为序列与强迫交互**：
  1. 受害者双击打开 HTML 附件后，浏览器渲染出仿冒 Adobe Acrobat DC 的 PDF 预览页面，同时自动解码并执行隐藏于 Base64 编码 SVG 图像（或 Base64 脚本变量）中的恶意 JavaScript。
  2. 脚本完全在受害者浏览器端内存重构出完整的加密 ZIP 文件（全程不经网络传输恶意压缩包，直接绕过邮件网关与网络内容过滤），并立即弹出本地「保存文件」对话框诱导保存（Talos 截图为 UUID 命名文件，Menlo 案例为 `Report Jul 14 71645.zip`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Adobe Acrobat DC 走私页面文案（Cisco Talos 报告截图原话）】**
> * `"Acrobat DC. It's how the world gets work done. View, sign, comment on, and share PDFs for free."`（Acrobat DC。世界由此高效运转。免费查看、签署、批注和共享 PDF。）

![阶段 2 实景（报告原图）：Cisco Talos 绘制的 SVG 嵌入 HTML 走私本地重构恶意文件原理图](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-24e5580df1_7a98e096.png)

![阶段 2 实景（报告原图）：浏览器渲染高仿 Adobe Acrobat DC 页面并自动触发本地文件保存对话框](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-24e5580df1_243f6523.png)

#### 阶段 3：页面明文展示解压密码诱导手动解压并挂载 ISO

* **行为序列与强迫交互**：
  1. HTML 页面在弹出下载框的同时，直接在页面醒目展示用于打开该加密 ZIP 压缩包的访问密码（例如 Menlo 案例中展示密码 `abc444`），诱导受害者复制密码手动解压。
  2. 压缩包密码加密使网关与终端静态引擎难以查杀内部载荷；受害者输入密码解压后，本地释出恶意磁盘镜像文件（`.iso`，如 `Report Jul 14 71645.iso`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * HTML 预览页面直接向受害者明文展示对应加密 ZIP 压缩包的解压口令（如 `abc444`），提示其凭密码打开本地已下载的加密文档包。

#### 阶段 4：双击镜像内快捷方式触发 DLL 侧载与 Qakbot 注入潜伏

* **行为序列与强迫交互**：
  1. 受害者挂载并打开 `.iso` 镜像后，双击其中伪装为文档的快捷方式（`Report Jul 14 71645.lnk`）。
  2. 快捷方式启动镜像内自带的合法 Windows 7 `calc.exe`，借 DLL 侧载（DLL Sideloading）加载同目录恶意 `WindowsCodecs.dll`，再经 `regsvr32.exe` 加载 Qakbot 核心载荷 `7533.dll`。
  3. 载荷在内存解壳后注入系统进程 `wermgr.exe`，随即连接 C2 服务器窃取银行与登录凭据、窥探金融操作、继续劫持邮件线程外扩传播，并为后续勒索软件部署提供入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **SVG 载体与字符实体混淆（Cisco Talos）**：恶意 HTML 附件对页面关键词（如 `"File"` 中的 `F`、`"Password"` 中的 `P`）进行 HTML 字符编码混淆以对抗静态关键词规则，并通过 `<embed>` 标签嵌入 Base64 编码的 SVG 矢量图；SVG 的合法 XML `<script>` 特性被滥用于携带走私 JavaScript，利用 `charCodeAt()` 与 `createObjectURL()` 在浏览器端将脚本字符串还原为二进制 Blob 并触发 ZIP 下载。
* **多阶段逃逸执行链（Menlo Security）**：除 HTML 走私外，同期 Qakbot 战役还组合使用加密 ZIP 外链、Excel 4.0 宏及 CVE-2022-30190（`ms-msdt` 协议滥用）等高逃逸投递手法；ISO 镜像落地后通过 `.lnk` → 正版 `calc.exe` 侧载 `WindowsCodecs.dll` → `regsvr32.exe` 加载 `7533.dll` → 注入 `wermgr.exe` 的白利用链规避终端行为监控。
* **运行时解壳与 RC4 配置隐藏**：`7533.dll` 经运行时加壳器（XOR 解密）还原为 32 位 DLL（编译于 2022 年 6 月 21 日）；其 C2 列表与 Botnet ID（`Obama 201`）分别加密存放于 PE 资源节 `RCDATA`（资源标识 `3C91E639` 与 `89210AF9`），运行时通过基于固定字符串 SHA-1 摘要派生的密钥执行 RC4 解密，解析出多组基于 TCP 443/995/2222/993 等端口的 C2 节点地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HTML smugglers turn to SVG images - Cisco Talos Blog](https://blog.talosintelligence.com/html-smugglers-turn-to-svg-images)
  * [An anatomy of HEAT attacks used by Qakbot campaigns - Menlo Security](https://www.menlosecurity.com/blog/an-anatomy-of-heat-attacks-used-by-qakbot-campaigns)
