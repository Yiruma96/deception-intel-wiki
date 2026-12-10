# [事件] Huntress披露DEF CON后Google文档侧边栏ClickFix钓鱼（2026-08）：Apps Script假DocSend安装器投递macOS AMOS链

* **攻击类型**：高危权限诱导 · 会后社交工程滥用 Google Apps Script 侧边栏 ClickFix 与跨平台假安装器投递
* **活跃时间与地区**：2026 年 8 月 9 日发起私信接触、8 月 10 日追加二次投递（2026-08-19 披露） · 面向 Black Hat / DEF CON 参会安全研究员群体 · 攻击者在 X 平台向大量账号群发模板邀约，Huntress 1 名研究员识破骗局并持续周旋取证
* **涉事软件与样本**：冒牌 X 账号 `@HartmansDoeke`（冒充 CoinDesk 营销副总裁）；滥用平台 `docs.google.com`（Google Docs + Apps Script `DecryptPanel.html`）、`github[.]com/ariasalmonterachel13/gapi/releases`、`docsend[.]com/view/evdfym2aj5tend76`；伪装应用 `Google API Connector`、`Google Workspace Marketplace`、假 `DocSend` 桌面版；盗用/伪造代码签名证书 `BARNEHAGEN GUNHILDS MINNE AS`（ClickOnce）、`Discord Inc.`（`DocsendInstaller.exe`）、`Lenovo`（二阶段载荷）；恶意家族 `AMOS`（macOS）、`NetSupport Manager 14.10.0004 RAT`（Windows，使用共享破解许可 `"NSM1234"`）、本地伪造 CA 代理（`O=Google Trust Services, CN=WR3`）、Ledger 钱包植入体；基础设施与 C2：`apple-googleapi[.]com`、`gapidriver[.]com`、`1foqo[.]lat`、`2fksf[.]lat`、`3pqow[.]lat`、`86.54.25[.]213`、`192.253.248[.]181`、`docsend[.]online`、`apple.eu03hub[.]com`、`microsoft.eu02hub[.]com`、`docsend[.]web12api[.]com`、`signow[.]web12api[.]com`、`eu03hub[.]com`、`eu07connect[.]com`、`msedgewebview1[.]pro`、`msedgewebview2[.]pro`（`87.120.104[.]88:443`）；关键哈希：`GAPIUpdate` 可执行体 SHA-256 `15afe14b5db2896d35a0c4f3139db85158da120fa90613c975c88f10bbbcc420`；Windows 样本 MD5：`DocsendInstaller.exe`（`8ca79bd95f73a7f984b95e487dc1552b`）、`App.asar`（`281f1d9e0638517ac90d61e47fd8be60`）、`Manager.msi`（`6dd77235aaa99153ad790b5e59b49372`）、`Localcertificate.exe`（`f4769ba9e8065727ef26cca72e894f83`）、`Asusdriverld.exe`（`cd08e22dbfe032d15b5e487f4f4ed350`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：会后社交身份冒充与合法 Google 文档投递

* **行为序列与强迫交互**：
  1. 2026 年 8 月 9 日（Black Hat 与 DEF CON 会后），X 账号 `@HartmansDoeke` 冒充 CoinDesk 营销副总裁（头像与姓名不匹配），在大量安全从业者推文下使用模板话术评论互动，甚至发布假借与 CoinDesk 团队开会的帖文营造可信度（遭多名网友公开识破）。
  2. 攻击者私信 Huntress 研究员，借口几周后筹备线上会议寻求合作，待目标表达兴趣后发来一份托管在官方 `docs.google.com` 的“会议规划文档”及所谓的“访问解密密钥”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过 X 私信询问研究员未来参会安排，声称正在筹备几周后举办的线上安全会议，并将“部分加密”的 Google Doc 合作文档与访问密钥发送给目标。

#### 阶段 2：Google Apps Script 侧边栏制造解密失败并分流诱骗

* **行为序列与强迫交互**：
  1. 受害者打开 Google Docs 并授权运行内嵌 Apps Script 后，文档右侧弹出自定义侧边栏 `DecryptPanel.html`；输入攻击者提供的硬编码密钥必然提示“解密失败”，界面随即为不同操作系统展示对应更新/解密诱导路径。
  2. **macOS 分支**：通过 ClickFix 式 `"Document Decryption"` 面板引导在终端粘贴执行指向 `apple-googleapi[.]com/i` 的远程下载指令（实测指向环回地址触发 108 次 `301` 跳转死循环），或通过 `"Manual Update"` 跳转 GitHub Releases 下载 `GAPIUpdate.dmg`，内含提示要求用户手动绕过 Gatekeeper 并输入系统密码。
  3. **Windows 分支**：引导更新 `"Google API Connector"`，可触发带盗用挪威公司签名的 ClickOnce 清单 `GapiUpdate.application`（弹出伪造 `"Google Workspace Marketplace"` 页面并在后台拉取载荷），或按手动 ClickFix 指引在终端执行编码 PowerShell 下载加载器（弹出伪造 `"Installing"` 进度条窗口，再从 `2fksf[.]lat`、`3pqow[.]lat` 拉取伪装为 Docker/Steam/TeraCopy 的加密载荷）。
* **真实诱骗原话 / 界面文案**：

> **【Google Docs 恶意侧边栏与假安装界面文案】**
> * `"Document Decryption"`（文档解密）
> * `"Manual Update"`（手动更新）
> * `"Google API Connector Update"`（Google API 连接器更新）
> * `"Installing"`（正在安装）
>
> **【原文转述话术】**
> * 侧边栏故意令目标输入的密钥验证失败，随后提示只有按引导运行更新命令或下载“手动更新/连接器更新”才可完成文档解密与阅读。

#### 阶段 3：次日追加假 DocSend 桌面版安装包与二次骗局转进

* **行为序列与强迫交互**：
  1. 见研究员未在首日运行恶意程序，攻击者于 8 月 10 日发来第二份伪装为 Dropbox DocSend 安全分享页的文档链接（`docsend[.]com/view/evdfym2aj5tend76`），诱导下载 `"desktop version"` 客户端；跳转至 `docsend[.]online/download/drivers` 后依据浏览器 User-Agent 实施操作系统分流。
  2. **macOS 分流**：跳转 `apple.eu03hub[.]com` 投递 `DocSendInstaller.zip`，内容与前述 Google 文档路径相同的 AMOS 窃密木马。
  3. **Windows 分流**：跳转 `microsoft.eu02hub[.]com` 投递伪装为 `DocsendInstaller.exe` 的 Electron/NSIS 假安装器；运行后展示盗用真实 Dropbox 宣传素材的五步引导轮播，末尾点击 `"Open Dropbox"` 时按钮转圈卡顿 8 至 11 秒假装启动后台程序，且所有通信错误均被静默吞掉以避免引起怀疑。
  4. 研究员随后故意询问是否有 Linux 版本载荷，攻击者因无现成载荷随即改口兜售“资金资助骗局”（funding scam），企图进一步套取受害者凭据或个人身份信息（PII）。
* **真实诱骗原话 / 界面文案**：

> **【假 DocSend 页面与伪造安装器引导按钮文案】**
> * `"desktop version"`（桌面版本）
> * `"Get Started"`（开始使用）
> * `"Open Dropbox"`（打开 Dropbox）
>
> **【原文转述话术】**
> * 假分享页面诱导收件人安装所谓的“DocSend 桌面版本”以解锁查阅；在发现目标索要 Linux 版本后，攻击者转而抛出融资/资助话术企图骗取个人身份与账号凭据。

#### 阶段 4：端内窃密、伪造本地根证书代理与持久化控制

* **行为序列与强迫交互**：
  1. **macOS（AMOS）端收割与后门**：`GAPIUpdate` 搜刮浏览器密码、Cookie、加密钱包、钥匙串及 Telegram 数据，且仅弹窗请求单一的 `Notes.app` 备忘录 TCC 访问权限（刻意放弃遍历 `~/Desktop`、`~/Documents` 以减少 TCC 告警），暂存 `/tmp/lksopo` 后外传至 `86.54.25[.]213/log`；同时拉取 `/Library/LaunchDaemons/com.xdivcmp.plist` 持久化轮询 `192.253.248[.]181` 接收 `uninstall`、`doshell`、`enablesocks5` 等指令。
  2. **Windows（三载荷协同控制）**：`DocsendInstaller.exe` 上报主机指纹至 `docsend[.]web12api[.]com` 并在内存运行二阶段 JS（同源兄弟活动位于 `signow[.]web12api[.]com`）；三阶段先截屏上传，再从 `eu03hub[.]com` 下载 3 个加密压缩包并以隐藏窗口及提权方式启动：
     - **NetSupport Manager RAT**（`Manager.msi`）：配置静默模式禁用托盘图标与连接提示，通过伪装 Edge WebView 域名的 443 端口明文 HTTP 通道回连，并安装键盘过滤驱动与服务实现长期持久化控制；
     - **本地伪造根证书代理**（`Localcertificate.exe`）：注入系统进程 `MsBuild.exe`，在本机新生成伪装为 `Google Trust Services` 的自签名根证书导入系统根存储，为 `www.virustotal.com` 签发可信证书并配合修改 `hosts` 与防火墙放行规则，劫持并篡改安全查询响应；
     - **Ledger 钱包植入体**（`Asusdriverld.exe`）：同样注入 `MsBuild.exe`，枚举 `Ledger Live` / `Ledger Wallet` 并在目录写入伪装校验文件作为 Bot ID，持续轮询 `eu07connect[.]com` 等待任务下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Google Apps Script 载体与双平台分流**：侧边栏页面 `DecryptPanel.html` 包含俄语注释及 Emoji，内置硬编码密钥校验、Telegram 活动回传及操作系统分支渲染逻辑，充分利用 `docs.google.com` 可信域名绕过传统钓鱼网关过滤。
* **TCC 极简授权与点文件配置解耦**：macOS 端 AMOS 仅针对 `Notes.app` 发起单次 TCC 申请以降低警觉；持久化 AppleScript 不硬编码 C2，而是拆解读取主目录下的 `~/.phost`、`~/.bhost`、`~/.pwd`、`~/.botid`、`~/.uninstalled` 等隐藏点文件实现灵活调度。
* **Windows 无痕内存加载与本地 PKI 劫持**：安装器借助盗用商业签名证书（Discord、Lenovo）配合 Electron `Function()` 内存执行及 `MsBuild.exe` 进程镂空逃避静态查杀；其中在受害机动态生成并安装自签名根证书以劫持 `www.virustotal.com` HTTPS 流量的机制具有极高隐蔽残留风险。
* **防御与清理要点**：收紧企业 Google Workspace 中非授信外部文档的 Apps Script 权限；应急清理时除移除远控进程、持久化驱动和计划任务外，务必核查并吊销受影响主机系统根证书存储中的异常伪造 CA、恢复被篡改的 `hosts` 记录及清除 `LocalProxy` 防火墙规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Post-DEF CON Phishing Uses Google Doc Apps Script to Deliver Malware - Huntress](https://www.huntress.com/blog/defcon-phishing-google-doc-malware)
