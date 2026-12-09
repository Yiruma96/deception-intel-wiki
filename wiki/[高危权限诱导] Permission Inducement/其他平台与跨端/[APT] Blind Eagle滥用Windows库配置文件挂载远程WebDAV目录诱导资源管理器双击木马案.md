# [APT] Blind Eagle滥用Windows库配置文件挂载远程WebDAV目录诱导资源管理器双击木马案

* **攻击类型**：APT 鱼叉邮件钓鱼与 Windows 原生文件系统视图欺骗（滥用 `.library-ms` Windows 库配置文件及 WebDAV 远程共享挂载，结合伪装 `.url`/快捷方式诱导资源管理器内双击执行）
* **活跃时间与地区**：2024 年 11 月起持续活跃，Check Point Research 于 2025 年 3 月 10 日公开披露 · 主要针对哥伦比亚司法与政府机构及拉美地区组织（波及全球）· Check Point 披露在 2024 年 12 月 19 日前后单波行动中受害者超过 1,600 人，单周追踪感染量超过 9,000 例
* **涉事软件与样本**：
  * **威胁组织**：Blind Eagle（又名 APT-C-36 / TAG-144）
  * **诱骗载体与滥用组件**：伪装司法传票与税务通知的 Windows 库配置文件（`.library-ms`）、恶意 `.url` 快捷方式（仿效 `CVE-2024-43451` 交互式 WebDAV 触发机制）、Windows `WebClient` 服务与资源管理器（`@8080` 端口后缀 WebDAV 远程目录挂载）、伪装 PDF 文档图标快捷方式
  * **恶意家族与托管平台**：HeartCrypt（Packer-as-a-Service 加壳）、PureCrypter 变种加载器、Remcos RAT 远控木马；载荷分发滥用 Google Drive、Dropbox、GitHub 与 Bitbucket 等合法云存储/代码托管平台
  * *(注：本地归档的原始报告快照 `research-checkpoint-com-8fc052c7dc/source.md` 抓取时返回 CloudFront `403 Forbidden`，以下细节严格基于原有档案记录与 Check Point 公开报告索引核验信息整理，未增补未核验的哈希与域名。)*

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充司法与税务机构投递鱼叉钓鱼邮件

* **行为序列与强迫交互**：
  1. 自 2024 年 11 月起，Blind Eagle（APT-C-36）针对哥伦比亚司法机关、政府部门及企业发起大规模鱼叉式钓鱼行动。
  2. 攻击者以司法诉讼、法院传票或税务机关通知为借口发送钓鱼邮件，附件或云盘链接中包含精心构造的 Windows 库配置文件（`.library-ms`）或恶意 `.url` 快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充司法机关或税务部门向目标发送涉案传票与财税通知，诱导收件人下载并打开附件中的“公文”文件以查看所谓司法/税务文书详情（本地报告快照因 403 受限，未收录邮件正文逐字原文）。

#### 阶段 2：触发 WebClient 服务挂载远程 WebDAV 目录并实时回传交互遥测

* **行为序列与强迫交互**：
  1. 受害者下载或双击附件中的 Windows 配置文件（如 `.library-ms`）后，路径中的 `@8080` 等端口指示符驱动 Windows 系统内置 `WebClient` 服务通过 WebDAV 协议主动向攻击者远程服务器发起挂载请求（在 Check Point 披露的同系列 `.url` 攻击链中，甚至仅对文件执行右键、拖拽、悬停或下载等交互即可触发非常规 WebDAV 请求，向攻击者实时回传“目标已下载/触碰诱饵”信号）。
  2. 整个挂载过程直接调用 Windows 资源管理器与系统文件服务完成，未经过独立浏览器的危险可执行文件下载拦截界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段由系统 `WebClient` 服务在后台自动完成 WebDAV 挂载与请求回传）。

#### 阶段 3：资源管理器以本地文件夹外观渲染远程共享诱饵视图

* **行为序列与强迫交互**：
  1. 挂载完成后，Windows 原生资源管理器窗口自动打开并展示远程 WebDAV 共享目录内容。
  2. 原档案援引分析指出，由于资源管理器将远程 WebDAV 位置直接渲染为看似本机磁盘的文件夹视图（`The @8080 suffix tells the WebClient service to mount the location over WebDAV, so the files listed in that window live on the attacker's server, and the victim runs one by double-clicking it inside a window that looks like their own file system.`），受害者视觉上难以分辨窗口内列出的文件实际上托管在攻击者远程服务器上。
  3. 远程目录内陈列伪装成 PDF 文档或公文图标的恶意快捷方式/可执行入口，进一步配合司法与税务主题命名降低受害者戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 资源管理器视图借助系统原生文件夹外观与伪装公文/PDF 文档图标，向受害者呈现“本机已解压的司法传票或税务通知文档目录”界面假象（本地报告快照因 403 受限，未收录具体诱饵文件名）。

#### 阶段 4：双击伪装图标拉取多阶段载荷并驻留 Remcos RAT

* **行为序列与强迫交互**：
  1. 受害者误以为正在打开本地公文，在看似本机文件系统的资源管理器窗口中手动双击远程列表里的伪装文档图标。
  2. 双击操作触发后续 WebDAV 下载与脚本执行链，从 Google Drive、Dropbox、GitHub 或 Bitbucket 等合法云平台拉取下一阶段载荷。
  3. 载荷经 HeartCrypt（Packer-as-a-Service）加壳及 PureCrypter 变种加载器解密释放后，最终在受害终端驻留 **Remcos RAT** 远控木马，实现持久化控制与数据窃取；Check Point 在 2024 年 12 月 19 日前后单波观测到逾 1,600 名受害者，单周追踪总感染量超过 9,000 次。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Blind Eagle: And Justice for All (.library-ms WebDAV Lures) - Check Point Research](https://research.checkpoint.com/2025/blind-eagle-and-justice-for-all)
