# [APT] 朝鲜Contagious Interview跨出开发工具投递未公证macOS假安装器诱导清除隔离属性释放OtterCookie案

* **攻击类型**：APT 社工诱骗与高危权限/安全机制绕过（冒充知名 macOS 应用安装器、诱导剥离 `com.apple.quarantine` 扩展属性绕过 Gatekeeper、投递多阶段窃密远控载荷）
* **活跃时间与地区**：2026 年 6 月–2026 年 9 月（2026 年 6 月关联掩护仓库建仓，2026 年 9 月 3 日由 Jamf Threat Labs 披露） · 全球 · 共计发现 14 个木马化 macOS 样本（覆盖 DMG 磁盘映像与 PKG 安装包两类变体）及 1 个关联 GitHub 掩护组织仓库
* **涉事软件与样本**：
  * **恶意家族**：`OtterCookie`（核心 JS 载荷 `parser.js`，含 `scdata` 远控模块与 `ldata` 窃密模块）
  * **被冒充的 14 款 macOS 应用**：`The Unarchiver`、`Presentify`、`PDFify`、`Magic Disk Cleaner`、`Sketch2026.2`、`SiteSucker Pro`、`RAR Extractor Max`、`Mp3tag`、`Mole`、`HextEdit`、`Folder Preview Pro`、`Disk Doctor Pro`、`ServerCat`、`Bartender`
  * **恶意组件与路径**：无签名/未公证 DMG 应用内隐藏可执行文件 `.app/Contents/MacOS/.macos`（经开源工具 `Bunster` 将 Shell 脚本转译为仅限 Intel 架构的 Go 二进制，篡改 `Info.plist` 中 `CFBundleExecutable` 指向 `.macos`）；无签名 PKG 安装包内的 `postinstall` 脚本及释放至 `/Library/Application Support/<appname>Extra` 的 `preinstall` 脚本；二阶段载荷暂存目录 `~/.task/`（`tokenlinux.sh`）；官方 Intel 版 Node.js 与远端拉取的 `parser.js` / `package.json`
  * **掩护项目与社工渠道**：GitHub 组织及仓库 `W3PI-Protocol/w3pi-contracts`、Telegram 机器人 `t.me/W3PIBot`
  * **C2 与基础设施**：一阶段投递（Staging）服务器 `162.0.239[.]85`（HTTP 明文端口 `3000`，接口 `/task/mac`、`/task/tokenlinux`）；同 IP 关联域名 `w3pi[.]social`、`miniapp.w3pi[.]social`（TLS 证书 Common Name）、`softcus[.]net`、`pobelstudio[.]com`、`pobel[.]studio`、`kikaiverse[.]com`、`lalitae[.]com`；`OtterCookie` 操作端 C2 服务器 `147.124.202[.]205`（端口 `7671`、`7676`、`7679`）
  * **高危系统机制绕过**：诱导或依赖移除 `com.apple.quarantine` 扩展属性绕过 macOS Gatekeeper、强制依赖 Rosetta 2 转译运行 Intel 二进制、持久化内存驻留远控与剪贴板/文件系统/钱包窃密
  * **样本哈希**：原始报告未公开具体文件 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨出开发工作流投递木马化 macOS 安装器

* **行为序列与强迫交互**：
  1. 朝鲜关联行动组织 `Contagious Interview` 长期以虚假求职面试为借口，此前主要在编码测试、`.git/hooks/pre-commit`、`.githooks/post-checkout` 或 VS Code `tasks.json` 中植入恶意指令；在本轮演进中，攻击者跨出传统开发工具链，将同一套后台投毒链路直接打包进独立分发的木马化 macOS 磁盘映像（DMG）与安装包（PKG），冒充 `Mole`、`Magic Disk Cleaner`、`Bartender`、`The Unarchiver`、`PDFify` 等 14 款知名 Mac 工具软件向目标投递。
  2. 为维持与既有投递基础设施的关联伪装，攻击者同时在 `162.0.239[.]85` 标准 HTTPS 端口搭建真实可访问的 Web3 站点 `w3pi[.]social`（证书 CN 为 `miniapp.w3pi[.]social`），并配合 2026 年 6 月集中创建但零星标/零关注者的 GitHub 仓库 `W3PI-Protocol/w3pi-contracts` 与 Telegram 机器人 `t.me/W3PIBot` 充当正常业务掩护。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文指出，攻击者长期以虚假求职面试（fake job interview）作为借口诱骗受害者执行恶意代码（如在早先对比链中附带居家笔试 PDF 要求候选人执行 git 操作），而在本次变体中将同源投递链打包为冒充常见实用软件的 DMG 与 PKG 安装包，将原本仅在开发者终端内出现的加载链路移出开发工作流。

#### 阶段 2：触发 Gatekeeper 拦截并依赖清除 `com.apple.quarantine` 放行启动

* **行为序列与强迫交互**：
  1. 受害者挂载 DMG 后，界面呈现正常的被冒充应用图标（如 `Mole`）及 `Applications` 快捷方式引导拖拽安装；或直接打开对应的 PKG 安装包。
  2. 由于全部 14 组 DMG 与 PKG 样本均未配置有效 Apple 开发者代码签名且未通过苹果公证（Notarization），用户双击启动时默认会被 macOS Gatekeeper 弹窗拦截而无法直接执行。
  3. 仅当受害者主动或按外部指引手动移除文件上的 `com.apple.quarantine` 扩展隔离属性（且在 Apple Silicon 机型上确保系统已安装 Rosetta 2 以兼容仅面向 Intel 编译的载荷）后，木马化应用或 PKG 安装包方可顺利启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方引导用户手动移除隔离属性的具体聊天或文字话术；Jamf Threat Labs 指出默认拦截提示为 macOS 系统原生 Gatekeeper 未公证阻断弹窗。

#### 阶段 3：表面弹出正版宿主应用掩护，后台拉取多阶段脚本与独立 Node.js 运行时

* **行为序列与强迫交互**：
  1. **DMG 变体执行路径**：用户双击 `.app` 后，由于 `Info.plist` 中的 `CFBundleExecutable` 已被篡改为 `.macos`，系统优先启动隐藏的 Go 编译载荷 `.macos`。`.macos` 随即剥离同包内正常应用二进制（如 `Mole`）的 `com.apple.quarantine` 属性，调用 `open -a` 在前台拉起正版应用程序作为视觉诱饵，同时在后台静默执行 `curl` 请求 `162.0.239[.]85:3000/task/mac`。
  2. **PKG 变体执行路径**：未签名 PKG 获放行安装后，将正常宿主应用写入 `/Applications` 目录，将恶意脚本 `preinstall` 落地至 `/Library/Application Support/<appname>Extra`，再由包内 `postinstall` 脚本逆向触发该 `preinstall` 脚本，同样向 `162.0.239[.]85:3000/task/mac` 请求二阶段脚本。
  3. `/task/mac` 返回一段精简 Bash 脚本（该变体已将早期版本清屏用的 `clear` 命令注释掉，且不再使用 `.npl` 伪装后缀，改为在隐藏目录 `~/.task/` 直接落地 `.sh` 文件），携带包含受害者源 IP、`sessionId`、`step`、`timestamp`、`origToken` 等声明的短期 HS256 JWT（`st` 参数）继续向 `/task/tokenlinux` 拉取 `tokenlinux.sh`。
  4. `tokenlinux.sh` 放弃了旧版对 Apple Silicon（arm64）架构的适配判断，强制从 `nodejs.org` 下载官方 Intel 架构 Node.js 构建包，再从投递服务器拉取 `package.json` 与 `parser.js`，执行 `npm install` 后在后台运行 `parser.js`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：激活 OtterCookie 四合一窃密与 Socket.IO 远控通道

* **行为序列与强迫交互**：
  1. `parser.js` 解混淆后即在受害者 macOS 主机上运行 `OtterCookie` 最终载荷，并回连操作端 C2 `147.124.202[.]205`（端口 `7671`、`7676`、`7679`）。
  2. 同步启用四项核心恶意能力：通过 `scdata` 模块建立基于 Socket.IO 的持久化远控木马通道；通过 `ldata` 模块窃取浏览器数据与加密货币钱包凭据；利用内存级文件系统扫描器搜刮特定扩展名与敏感本地文件；运行内存级剪贴板监听循环（定期调用 `pbpaste`）捕获剪贴板敏感内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Bundle 入口劫持与 Bunster 编译器伪装**：
  * `Info.plist` 中的 `CFBundleExecutable` 键被修改为隐藏文件名 `.macos`，使双击 `.app` 时绕过原程序入口直接执行恶意可执行文件。
  * `.macos` 经 `codesign` 核验完全无签名，由开源项目 `Bunster` 将 Shell 脚本先转译为 Go 源码再编译为独立 Intel x86_64 Mach-O 二进制，以掩盖明文脚本特征并触发 Rosetta 2 依赖。
* **PKG 安装包脚本逆向调度**：
  * PKG 包将恶意下载器伪装命名为 `preinstall` 并释放至 `/Library/Application Support/<appname>Extra`，再由 `postinstall` 脚本在安装收尾阶段回调执行该 `preinstall` 文件拉取 `/task/mac`。
* **Staging 脚本演进与 JWT 防重放鉴权**：
  * 暂存目录由早期版本可见的 `~/Documents` 迁移至隐藏路径 `~/.task/`，脚本内部将终端清屏指令 `clear` 注释，印证攻击链已从“求职者终端可见执行”转入“纯后台静默运行”。
  * 二阶段起所有请求 URL 均附加 `st` 查询参数，内含 HS256 签名的短期 JSON Web Token（Claims 含源 IP、`sessionId`、`step`、`timestamp`、`origToken`、`iat`、`exp`），用以绑定目标会话并防分析人员重放抓取；脚本内嵌 `is_vmware_mac()` 虚拟机检测函数（当前样本中处于注释关闭状态）。
* **OtterCookie 四模块结构**：
  * `scdata`：Socket.IO 远控木马；
  * `ldata`：浏览器与加密钱包凭据窃密器；
  * 内存文件系统扫描器（检索敏感文件与扩展名）；
  * 内存剪贴板监控器（周期性调用 macOS 原生 `pbpaste`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Contagious Interview Steps Outside Developer Workflow with Trojanized macOS Installers Dropping OtterCookie - Jamf Threat Labs](https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers)
