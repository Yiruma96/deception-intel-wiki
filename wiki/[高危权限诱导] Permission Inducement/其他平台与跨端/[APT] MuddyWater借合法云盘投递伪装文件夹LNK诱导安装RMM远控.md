# [APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控

* **攻击类型**：高危权限诱导 · 鱼叉式钓鱼投递合法云盘嵌套压缩包，利用伪装为文件夹图标的 LNK 快捷方式与诱饵 PDF 掩护，诱导安装合法远程监控与管理（RMM）工具或定制后门实现远控窃密
* **活跃时间与地区**：2020 年起持续演进（其中 Storyblok + 伪装 LNK 活动发现于 2023-10-30，Deep Instinct 于 2023-11-01 披露；后续换装 Egnyte + PDF 内嵌链接与 MuddyRot 定制后门活动发现于 2024-06-09，Sekoia.io 于 2024-06-20 向客户发布并于 2024-07-15 公开） · 以色列及中东、西方实体（2023-10 活动确认针对 2 个以色列目标；2024-06 活动据 ClearSky 披露疑似针对土耳其、阿塞拜疆、约旦、沙特阿拉伯与以色列）
* **涉事软件与样本**：
  * **威胁组织与关联归因**：MuddyWater（伊朗情报与安全部 MOIS 关联网络间谍组织）
  * **滥用合法云存储与分发 URL**：
    * `ws.onehub[.]com/files/7f9dxtt6`（Atera Agent 压缩包）
    * `a.storyblok[.]com/f/253959/x/b92ea48421/form.zip`（Atera Agent 压缩包）
    * `a.storyblok[.]com/f/255988/x/5e0186f61d/questionnaire.zip`（Atera Agent 压缩包）
    * `a.storyblok[.]com/f/259791/x/94f59e378f/questionnaire.zip`（SimpleHelp 压缩包）
    * `a.storyblok[.]com/f/259837/x/21e6a04837/defense-video.zip`（Advanced Monitoring Agent 压缩包）
    * `a.storyblok[.]com/f/259791/x/91e2f5fa2f/attachments.zip`（Advanced Monitoring Agent 压缩包）
    * Egnyte（`egnyte.com`，2024-06 活动中由诱饵 PDF 内嵌链接跳转至该平台下载 MuddyRot ZIP 压缩包）
  * **滥用合法 RMM 与自研载荷**：
    * `Atera` / `Atera Agent`、`SimpleHelp`、`Tactical RMM`
    * `Advanced Monitoring Agent`（N-able / eN-Able 合法带签名远程管理工具，文件伪装为 `Windows.Diagnostic.Document.EXE`）
    * `Diagnostic.exe`（中间加载器，负责执行隐藏目录中的 RMM 安装程序并打开诱饵文件夹窗口）
    * `Attachments.lnk`（伪装为文件夹图标的 LNK 快捷方式）
    * `MuddyRot`（2024-06 替代 Atera 的定制 C 语言 x64 植入体，Check Point Research 同期称之为 `BugSleep`；落盘路径 `c:\programdata\softwarememory\documentsmanagerreporter.exe`；计划任务 `DocumentsManagerReporter`；互斥体 `DocumentUpdater`）
    * 后续远控/C2 框架：`PhonyC2`、`MuddyC2Go`
  * **C2 与远控服务器基础设施**：
    * SimpleHelp 服务器：`146.70.149[.]61`（确认）、`146.70.124[.]102`（疑似）、`37.120.237[.]204`（疑似）、`37.120.237[.]248`（疑似）
    * MuddyRot C2：`91.235.234[.]202`、`146.19.143[.]14`
  * **样本哈希（MD5 / SHA-256）**：
    * MD5（Deep Instinct 披露）：
      * `37c3f5b3c814e2c014abc1210e8e69a2`（含 Atera Agent 压缩包）
      * `16923d827a440161217fb66a04e8b40a`（Atera Agent 安装器）
      * `7568062ad4b22963f3930205d1a14df7`（含 Atera Agent 压缩包）
      * `39eea24572c14910b67242a16e24b768`（含 Atera Agent 压缩包）
      * `2e09e53135376258a03b7d793706b70f`（Atera Agent 安装器）
      * `1f0b9aed4b2c8d958a9b396852a62c9d`（含 SimpleHelp 压缩包）
      * `065f0871b6025b8e61f35a188bca1d5c`（SimpleHelp 安装器）
      * `146cc3a1a68be349e70b79f9115c496b`（`defense-video.zip`）
      * `dd247ccd7cc3a13e1c72bb01cf3a816d`（`Attachments.lnk`）
      * `8d2199fa11c6a8d95c1c2b4add70373a`（`Diagnostic.exe`）
      * `04afff1465a223a806774104b652a4f0`（Advanced Monitoring Agent 安装器）
      * `6167f03c8b2734c20eb02d406d3ba651`（`defense-video.zip` 内诱饵文档）
      * `e8f3ecc0456fcbbb029b1c27dc1faad0`（`attachments.zip`）
      * `952cc4e278051e349e870aa80babc755`（`attachments.zip` 内诱饵文档）
    * SHA-256（Sekoia.io 披露 MuddyRot 相关代码）：
      * `94278fa01900fdbfb58d2e373895c045c69c01915edc5349cd6f3e5b7130c472`
      * `b8703744744555ad841f922995cef5dbca11da22565195d05529f5f9095fbfca`
      * `73c677dd3b264e7eb80e26e78ac9df1dba30915b5ce3b1bc1c83db52b9c6b30e`
      * `960d4c9e79e751be6cad470e4f8e1d3a2b11f76f47597df8619ae41c96ba5809`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（受陷邮箱投递鱼叉邮件或单页诱饵 PDF）

* **行为序列与强迫交互**：
  1. 自 2020 年起，MuddyWater 频繁使用预先攻陷的合法邮箱账号发送鱼叉式钓鱼邮件（或通过即时通讯消息投递），以绕过安全策略并在收件人眼中提升可信度。
  2. 在 2023 年底以色列—哈马斯冲突期间的活动中，邮件正文直接附带链接或通过 PDF、RTF、HTML 附件内嵌链接，诱导受害者从第三方文件共享平台 `a.storyblok[.]com`（早期亦用过 `ws.onehub[.]com`）下载伪装为表单、问卷或国防视频的压缩包（如 `form.zip`、`questionnaire.zip`、`defense-video.zip`、`attachments.zip`）。
  3. 至 2024 年 6 月的演进活动中，攻击者将下载链接从邮件正文转移至单页诱饵 PDF 文档中，PDF 版式简洁、无任何配图，以网络威胁应对在线课程或网络研讨会为主题诱导收件人点击内置跳转链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2023-10 活动以 `defense-video.zip`、`attachments.zip`、`form.zip`、`questionnaire.zip` 等常见办公/表单/防务视频命名诱导目标下载压缩包。
> * 2024-06 活动中的单页诱饵 PDF 模仿 MuddyWater 既往邮件风格，采用无图纯文字格式，内容以“应对网络威胁的在线课程或网络研讨会”（`"online courses or webinars to face cyber threats"`）为名诱导点击其中嵌入的云盘下载链接。

#### 阶段 2：诱导进入与下载（借 Storyblok / Egnyte 合法云盘落地压缩包）

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼邮件或诱饵 PDF 中的链接后，浏览器跳转至 `a.storyblok[.]com` 或 `egnyte.com` 等合法公共云存储托管页面。
  2. 在 2023-10 活动中，受害者从 Storyblok 下载 `defense-video.zip` 或 `attachments.zip`；在 2024-06 活动中，受害者从 Egnyte 下载携带定制植入体 `MuddyRot` 的 ZIP 压缩包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与执行（伪装文件夹 LNK 欺骗双击 + 合法备忘录掩护）

* **行为序列与强迫交互**：
  1. 在 2023-10 的 Storyblok 活动中，受害者解压 `defense-video.zip` 后，需逐层点开多个嵌套子文件夹，最终看到一个图标被刻意伪装成普通文件夹的 LNK 快捷方式文件 `Attachments.lnk`（外观显示为名为 `Attachments` 的文件夹）。
  2. 同一压缩包内还包含多组隐藏文件夹与文件，包括隐藏目录 `Windows.Diagnostic.Document`（其下嵌套隐藏目录 `.end`）以及隐藏的 `Document` 目录。
  3. 受害者在 Windows 资源管理器中误以为 `Attachments` 是下级目录而双击打开 `Attachments.lnk` 后，快捷方式立即触发执行隐藏目录中的中间可执行程序 `Diagnostic.exe`。
  4. `Diagnostic.exe` 同时执行两项操作：一方面在后台静默启动位于 `Windows.Diagnostic.Document\.end` 下的 `Windows.Diagnostic.Document.EXE`——该文件实为带合法数字签名的 `Advanced Monitoring Agent`（N-able/eN-Able）远程管理工具安装程序；另一方面主动弹出一个新的 Windows 资源管理器窗口打开隐藏的 `Document` 文件夹，向受害者展示一份可从以色列公务员事务委员会（Israeli Civil Service Commission）官网公开下载的官方备忘录，使受害者误以为刚才双击的确实是一个普通附件文件夹，从而掩盖后台安装 RMM 的异常行为。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 资源管理器中以普通文件夹图标伪装呈现的快捷方式名称：`Attachments`（`Attachments.lnk`）。
> * 弹出掩护文档内容：以色列公务员事务委员会（Israeli Civil Service Commission）官方公开备忘录，主题为“当政府雇员在社交网络上发表反对以色列国家言论时应采取的处置措施”。

![阶段 3 实景（报告原图）：Deep Instinct 披露的 MuddyWater 借 Storyblok 云盘与伪装 LNK 诱导安装合法 RMM 工具的攻击概览图](../../assets/report_screenshots/p1_perm/www-deepinstinct-com-3ab7ef69d3_7eb3c5d6.png)

#### 阶段 4：窃密、远控与持久化收割（合法 RMM 接管或 MuddyRot 定制后门驻留）

* **行为序列与强迫交互**：
  1. **RMM 远控阶段（2023-10 活动）**：合法 RMM 工具（`SimpleHelp`、`Atera Agent` 或 `Advanced Monitoring Agent`）在后台完成安装并上线后，MuddyWater 操作员直接通过该合法远程管理工具连接受感染主机开展内网侦察。
  2. 完成初步侦察后，操作员通常继续下发并执行 PowerShell 脚本，使受感染主机向定制 C2 服务器（既往使用 `PhonyC2`，近期转向 `MuddyC2Go`）发起回连信标，实现持久化控制。
  3. **定制后门替代阶段（2024-06 活动）**：可能由于安全厂商加强了对被滥用 RMM 工具的监控或目标网络禁止执行 Atera，MuddyWater 在 2024 年 6 月的活动中放弃 RMM 验证器，改由 Egnyte 压缩包投递自研 C 语言 x64 植入体 `MuddyRot`，通过计划任务持久化后经 TCP 443 端口提供反向 Shell 与文件传输能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **LNK 与双轨掩护加载链路（2023-10 样本）**：
  * 压缩包通过多层嵌套目录与隐藏属性（`Windows.Diagnostic.Document`、`.end`、隐藏 `Document` 文件夹）隐藏真实载荷。
  * `Attachments.lnk` 图标伪装为文件夹并指向隐藏目录中的 `Diagnostic.exe`。
  * `Diagnostic.exe` 一方面执行合法签名的 `Windows.Diagnostic.Document.EXE`（`Advanced Monitoring Agent` 安装器），另一方面调用资源管理器打开隐藏 `Document` 目录展示以色列公务员事务委员会 PDF 备忘录以消除用户疑虑。
* **MuddyRot 定制 C 语言 x64 植入体逆向特征（2024-06 样本）**：
  * **单实例互斥锁**：启动时检查并创建名为 `DocumentUpdater` 的互斥体，若已存在则立即退出。
  * **字符串混淆**：所有关键配置、路径与导出/导入方法名均采用逐字符十进制减法混淆，所用偏移整数包括 `3`、`4`、`5` 或 `6`。
  * **动态 API 解析**：通过解析 PE 头结构遍历 `InMemoryOrderModuleList` 双向链表及 `_LDR_DATA_TABLE_ENTRY` 结构体定位已加载模块，并结合 `LoadLibrary` / `GetProcAddress` 动态获取 `Kernel32.dll`、`Advapi32.dll`、`Ole32.dll` 和 `Ws2_32.dll` 中的函数地址。
  * **隐蔽持久化（绕过 `at` / `schtasks.exe` 监控）**：将自身复制至 `c:\programdata\softwarememory\documentsmanagerreporter.exe`，并调用 `CoCreateInstance`（报告原文给出的 CLSID 字符串为 `0F87369F-A4E5-4CFC-BD3E-73E6154572DDBD3E73E6154572DD`，对应 Scheduled Task 类对象）创建名为 `DocumentsManagerReporter` 的计划任务，设定为每日于初始感染时间加 1 分钟执行。
  * **C2 通信协议与指令集**：通过端口 `443` 的原始 TCP 套接字通信，报文使用固定减 `3` 混淆；首个数据包发送主机指纹（`<主机名>/<用户名>`，前 4 字节为指纹长度，后续为混淆后的指纹字符串）。若收到 `-1` 则终止运行，否则循环接收并执行以下指令：
    * `0x1`：上传文件（缓冲区文件名 `exit`）
    * `0x2`：下载文件（缓冲区文件名 `exit`）
    * `0x3`：反向 Shell（原文在正文中亦提及收到指令 ID `2` 触发反向 Shell）
    * `0x4` / `0x61`：更新/修改 socket `optval`
    * `0x5`：结束进程
    * `0x8`：删除计划任务
    * `0x9`：检查计划任务是否存在
    * `0xA`：创建计划任务
    * `0x60`：更新休眠间隔
    * `0x62`：向 C2 原样回传 PingBack 消息
  * **匿名管道反向 Shell**：创建匿名管道并将其句柄绑定至 `STARTUPINFO` 结构体的 `hStdInput`、`hStdOutput` 与 `hStdError` 成员，以此重定向派生的 `cmd` 进程标准输入输出；接收指令时对每字节减 `3` 解码，回传输出时每字节加 `3` 编码，并支持通过 `terminate` 命令终止反向 Shell。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Deep Instinct: MuddyWater eN-Able spear-phishing with new TTPs](https://www.deepinstinct.com/blog/muddywater-en-able-spear-phishing-with-new-ttps)
  * [Sekoia.io: MuddyWater replaces Atera by custom MuddyRot implant in a recent campaign](https://blog.sekoia.io/muddywater-replaces-atera-by-custom-muddyrot-implant-in-a-recent-campaign)
