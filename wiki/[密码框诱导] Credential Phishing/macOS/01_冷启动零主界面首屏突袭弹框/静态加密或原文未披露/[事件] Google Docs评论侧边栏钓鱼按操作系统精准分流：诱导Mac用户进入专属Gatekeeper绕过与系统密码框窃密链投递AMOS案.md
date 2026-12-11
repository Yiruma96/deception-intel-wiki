# [事件] Google Docs评论侧边栏钓鱼按操作系统精准分流：诱导Mac用户进入专属Gatekeeper绕过与系统密码框窃密链投递AMOS案

* **攻击类型**：跨平台精准分流社工钓鱼 / ClickFix 终端命令诱导 / macOS Gatekeeper 绕过与系统密码框窃密（AMOS 变种）/ Windows 窃密与远控载荷投递
* **活跃时间与地区**：2025 年 10 月起该伪装 X 账号已有诈骗投诉记录；2026 年 Black Hat 与 DEFCON 会后阶段（Huntress 于 2026 年 9 月披露分析） · 全球加密货币与安全研究从业者（X 平台私信广撒网“volume play”） · 攻击链涉及 3 枚被盗/滥用代码签名证书（挪威小企业证书、Discord Inc. 证书、Lenovo 真实被盗证书）、2 个俄语注释及 C2 相关生态线索，以及测试流量标注段 `203.0.113.x`
* **涉事软件与样本**：
  * **伪装身份与诱饵载体**：X 账号 `@HartmansDoeke`（冒充 CoinDesk 营销副总裁兼主管，混合使用他人姓名与照片）、真实 Google Docs 文档（内嵌绑定容器的 Google Apps Script 定制侧边栏）、Dropbox DocSend（冒充安装 DocSend 桌面端并展示 5 屏引导轮播）、SignNow 同源节点、虚假“Google API Connector”更新、虚假“Lenovo 驱动包”
  * **恶意家族与载荷**：macOS 端为低可见度 `AMOS`（Atomic macOS Stealer）变种（持久化架构与六阶段 `MacSync` 窃密链高度相似）；Windows 端为 Microsoft ClickOnce 部署器、PowerShell 加密加载器、`@sentry/electron` 恶意节点、`Manager.zip`（NetSupport Manager 14.10.0004）、`Localcertificate.zip`（伪装 Lenovo 驱动包的本地 TLS 劫持代理，含自签 CA `CN=WR3` 冒充 Google Trust Services 及 `www.virustotal.com` 叶证书）、`asusdriverld.zip`（Ledger 钱包植入体）
  * **恶意域名与基础设施**：`web12api[.]com`、`eu03hub[.]com/get_file`、关联同 IP 新注册诱导域名 `GTA6Mainserver[.]com` 与 `GTA6Mainweb[.]com`、攻击者自建 GitHub 仓库（托管 macOS DMG）及 Telegram Bot API（回传受害者信标）
  * **高危行为与权限**：无 OAuth 授权静默运行的 Google Apps Script 客户端探测、macOS `zsh` 管道执行与 Gatekeeper 绕过、系统登录密码弹窗、`login.keychain-db`/Apple Notes/Telegram/加密钱包窃取；Windows 端 `Start-Process -Verb RunAs` 提权、`MsBuild.exe` 进程镂空、向系统受信任根证书存储区植入流氓 CA、修改 `hosts` 文件与 `LocalProxy` 防火墙规则、键盘过滤驱动与服务/计划任务/`Run` 键持久化

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒冒充高管私信建联与高信誉文档投递

* **行为序列与强迫交互**：
  1. 在 Black Hat 与 DEFCON 大会结束后的社交私信高峰期，攻击者操控 X 账号 `@HartmansDoeke`（至少自 2025 年 10 月起即有社交用户曝光其诈骗行径），冒充 CoinDesk 营销副总裁兼负责人，使用混用他人姓名与照片的资料，向多名刚参会的安全研究人员及从业者批量发送私信（Huntress 研判为面向会后人脉场景的批量撒网）。
  2. 在与研究者进行多轮“友好”寒暄后，攻击者发来一个真实合法的 Google Docs 文档链接，并附带所谓的“访问密钥（access key）”，声称用于解锁即将举办的加密货币大会策划详情。
  3. 当最初的 Google Docs 诱饵未让目标机器中招时，攻击者在后续持续私信中继续投递第二份伪装文档链接（通过 DropBox DocSend 分享）；在多轮诱导均未得手后，最终甚至抛出“认识愿意为项目投资高达 100 万美元的投资人”的话术试图继续诱骗。
* **真实诱骗原话 / 界面文案**：

> **【X 平台私信诱饵话术】**
> * 原文引号词：`"access key"`（“访问密钥”）
>
> **【原文转述话术】**
> * 攻击者冒充 CoinDesk 营销副总裁兼负责人，以即将举办的加密货币大会策划合作作为常规模板话术与受害者寒暄，并在发来真实 Google Docs 文档链接时附上一串所谓的“访问密钥”，诱导对方打开文档解锁会议策划详情。
> * 在分析过程中，攻击者又在后续私信中发来另一份通过 DropBox DocSend 分享的文档链接；在最终孤注一掷的私信中，攻击者询问研究者是否有项目正在寻求融资，声称自己有渠道愿意提供高达 100 万美元的投资。

#### 阶段 2：文档侧边栏无授权指纹分流与操作系统精准路由

* **行为序列与强迫交互**：
  1. 受害者在登录状态下打开该真实 Google Docs 文档后，文档绑定的容器级 Google Apps Script 侧边栏（Sidebar）直接在浏览器客户端静默运行，全程无需用户点击任何按钮，也不会弹出 OAuth 权限同意框。
  2. 侧边栏脚本自动采集访客的公网 IP 地址、地理位置、浏览器信息，并扫描是否安装了 MetaMask / Ethereum、Phantom、Tron、Solana 等加密货币钱包扩展程序，随后立即通过 Telegram API 向攻击者发送 `VIEW` 等动作信标进行目标评级。
  3. 脚本依据终端操作系统精确分流：移动端访客仅触发 `MOBILE` 信标而不下发任何载荷；Windows 与 macOS 访客则被导流至截然不同的诱导分支与恶意下载路径。后续在 DropBox DocSend 二次投递环节中，同样执行双平台分流：macOS 访客被转至托管同款 `AMOS` 载荷的主机，Windows 访客则被提示安装所谓的“DocSend 桌面应用程序”。
* **真实诱骗原话 / 界面文案**：

> **【文档侧边栏伪装界面】**
> * 原文引号词：`"manual update"`（“手动更新”按钮）、`"Google API Connector"`（Windows 手动更新伪装组件）、`"DocSend desktop application"`（DocSend 桌面应用程序）
>
> **【原文转述话术】**
> * Google Docs 侧边栏向访客展示一条虚假的“解密失败（decryption failure）”提示信息，宣称文档内容无法正常解密，并提供按不同操作系统区分的“修复操作指引”：一方面提供可复制到终端执行的 ClickFix 命令行，另一方面在旁边提供“手动更新（manual update）”按钮（在 Windows 分支中诱导用户更新所谓的 `"Google API Connector"`）。

#### 阶段 3：端侧强迫交互——macOS Gatekeeper 绕过与系统密码框 / Windows 假进度条诱导

* **行为序列与强迫交互**：
  1. **macOS 分支（二选一控制幻觉）**：
     * **路径 A（ClickFix 终端粘贴）**：若用户按侧边栏指引复制“修复命令”并粘贴至 macOS 终端运行，将直接启动管道化的 `zsh` 下载执行链。
     * **路径 B（手动下载 DMG + Gatekeeper 绕过与假密码框）**：若用户点击手动下载，将被引导从攻击者自建的 GitHub 仓库下载 Apple 磁盘映像（`.dmg`）文件；该 `.dmg` 镜像内附带明确的 Gatekeeper 绕过操作指引，诱导用户自行绕过未签名拦截，运行后弹出高仿系统级的开机/登录密码输入框骗取 macOS 登录密码。
  2. **Windows 分支（假界面掩护与提权）**：
     * **ClickOnce 手动更新链**：点击更新 `"Google API Connector"` 后，借助微软 ClickOnce 机制部署一款由挪威小企业被盗（或欺诈签发）代码签名证书签名的应用，并随即弹出 HTML 形式的 Google Workspace Marketplace 门户页面分散受害者注意力，同时在后台静默拉取恶意代码。
     * **ClickFix PowerShell 链与虚假安装窗口**：粘贴执行加密 PowerShell 命令后，加载器在拉取三份加密载荷的同时，向受害者展示一个制作精细的虚假 `"installing"` 进度条窗口以伪装正常修复流程。
     * **DocSend 5 屏轮播掩护**：运行由 Discord Inc. 被盗证书签名（签名校验失败）的 DocSend 安装器时，界面利用真实的 Dropbox 营销素材与真实 Dropbox 链接展示一个 5 屏引导轮播（5-screen onboarding carousel）作为纯粹的视觉干扰。
* **真实诱骗原话 / 界面文案**：

> **【恶意界面与弹窗文案】**
> * 原文引号词：`"installing"`（Windows 加载器伪装进度条窗口提示）
>
> **【原文转述话术】**
> * macOS 端 `.dmg` 镜像内附带手把手的 Gatekeeper 绕过指示，并在执行过程中弹出密码提示框要求用户输入 macOS 登录密码；Windows 端加载脚本则弹出伪装 `"installing"` 修复进度条窗口或 5 屏 Dropbox 官方风格引导页掩护后台静默加载。

#### 阶段 4：本地提权、窃密打包、流氓根证书植入与多模块持久化收割

* **行为序列与强迫交互**：
  1. **macOS 窃密收割（AMOS 变种）**：恶意载荷获得执行与密码输入后，以低可见度、强隐蔽持久化方式（架构与六阶段 `MacSync` 窃密链相似）一次性打包窃取六类高价值资产：浏览器数据、加密货币钱包数据、Telegram 会话数据、Apple Notes 备忘录数据、Cookie 数据以及 macOS 登录钥匙串（login-keychain）信息。
  2. **Windows 全屏截屏与三模块提权执行**：加载器在向磁盘写入任何文件前，先截取完整桌面截图并回传；随后从 `eu03hub[.]com/get_file` 下载 3 个带密码保护的压缩包（解压密码由 C2 响应下发），先以隐藏分离模式启动，20 秒后再次调用 `Start-Process -Verb RunAs` 触发 UAC 提权执行：
     * **载荷一（`Manager.zip` — NetSupport Manager 14.10.0004）**：禁用聊天、消息、连接与断开提示，将远控流量重定向至攻击者服务器，并借助键盘过滤驱动、Windows 服务、Winlogon、`Run` 键与计划任务建立全套自恢复持久化。
     * **载荷二（`Localcertificate.zip` — 本地 TLS 拦截代理与流氓 CA）**：伪装成 Lenovo 驱动包（使用被盗的真实 Lenovo 代码签名证书），通过镂空 `MsBuild.exe` 建立本地 PKI，向系统根证书存储区写入伪装成 Google Trust Services（`CN=WR3`）的自签 CA（每台主机动态重新生成以规避单证书指纹封锁）及包含目标域与 `localhost` 的 `www.virustotal.com` 叶证书，同时修改 `hosts` 文件并添加 `LocalProxy` 防火墙规则，在无证书告警的情况下劫持、篡改或屏蔽特定域名（如安全查询、杀软更新或加密钱包通信）的 HTTPS 连接；即使进程重启消失，流氓 CA、`hosts` 条目与防火墙规则仍永久残留。
     * **载荷三（`asusdriverld.zip` — Ledger 钱包植入体）**：复用相同的加壳器、Lenovo 伪装证书与 `MsBuild` 镂空手法，创建名为 `Ledger Wallet Installer` 的 `Run` 启动项（但因开发失误仅指向裸 `msbuild` 未传参导致开机自启失败退出），搜索本地 Ledger Live 与 Ledger Wallet 安装目录，将 16 位十六进制 Bot ID 写入真实应用数据目录下的 `app.crc32` 文件，并持续轮询 C2 等待窃币指令（实测轮询 18 次）。

---

### 真实样本静态逆向与代码对抗特征

* **客户端容器脚本与 Telegram 信标分级**：绑定在 Google Docs 中的 Google Apps Script 在浏览器端无感运行（绕过 OAuth 授权提示），源码及 C2 PCAP 流量中出现多处俄语注释与大量 Emoji 图标。每触发一个行为节点即向攻击者 Telegram 发送动作信标（如打开即触发 `VIEW` 回传公网 IP、地理定位、浏览器指纹与钱包扩展检测结果；移动端触发 `MOBILE` 后终止投递）。
* **静默容错与协议重构**：Windows 端 `@sentry/electron` 样本中存在 3 组 `try/catch` 静默返回结构，无论 Git Token 失效、函数报错还是服务端下线均向界面返回空白，防止暴露异常；Huntress 通过逆向注册协议并向 `web12api[.]com` 同源活跃节点（SignNow）重放请求，还原出约 5.5 KB 未混淆 JavaScript、会话令牌、压缩包密码及 3 个阶段三载荷 URL。
* **进程镂空与本地受信任根证书（Rogue CA）持久化对抗**：
  * `Localcertificate.zip` 与 `asusdriverld.zip` 均滥用被盗的真实 **Lenovo** 代码签名证书，并对 `MsBuild.exe` 实施进程镂空（仅导入 `kernel32`）。
  * 前者在系统受信任根证书库植入伪装 Google Trust Services 的自签 CA（`CN=WR3`）及覆盖合法域名与 `localhost` 的 `www.virustotal.com` 叶证书，配合 `hosts` 篡改与 `LocalProxy` 防火墙放行规则，实现无需单次弹窗即可长期拦截指定 HTTPS 流量的本地中间人基础设施，常规查杀极易遗漏该流氓 CA。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google Doc Sidebar Sends Mac and Windows Users Down Different Paths to Gatekeeper-Bypass Password Prompt & AMOS - Huntress](https://www.huntress.com/blog/google-doc-sidebar-malware-mac-windows)
