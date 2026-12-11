# [事件] 假Claude Code搜索广告开辟Batuhan Korkmaz苹果签名DMG免粘贴第二通道直装AMOS并执行xattr清隔离与osascript守护循环案

* **攻击类型**：初始访问与防御规避 · 恶意搜索广告双轨投递（剪贴板劫持 + 苹果开发者签名 DMG 免粘贴安装）与 macOS 窃密持久化后门
* **活跃时间与地区**：至少自2026年5月8日起持续活跃至2026年11月1日（含5月11日、6月9日、8月2日、9月4日—10月4日签名 DMG 扩线及10月2日 Claude Code 广告感染事件） · 全球 macOS 开发者群体 · 报告共解码177份一阶段加载器样本（108份 AES-128-CTR 变体、69份 base64+gzip 变体），追踪到708个威胁指标（其中461个为 Mate 首次披露）；截至11月1日的新建构建涉及28台新载荷服务器（26台注册距使用不超过2天），42份窃密构建向同一外泄服务器回传数据
* **涉事软件与样本**：伪装对象涵盖 Claude Code、Homebrew、OpenAI Codex、ChatGPT、Antigravity、WPS Office、macOS toolkit 与磁盘清理工具（如 AppCleanMac）；恶意搜索广告滥用站点 `uerp[.]com`（Google Ads 活动 ID `24303764142`）并跳转至仿冒页 `claude-desk-code[.]com`、`claude-desktop[.]com`、`promotion-chatgpt[.]com`、`macosrj-us[.]com`；四款持有效/后吊销 Apple Developer ID 签名的恶意 DMG 安装包——`Antigravity.dmg` 与 `Claude.dmg`（签名主体 `"OSMAN ASTUR"`，已吊销）、`WPS Office.dmg`（签名主体 `"Mehmet Denizli"`）、`macOSRJ.dmg`（签名主体 `"Batuhan Korkmaz"`，证书9月24日生效）；恶意家族为 **Atomic macOS Stealer（AMOS）**（早期部分基础设施曾被归类于 MacSync/PasteSwitch 套件）；持久化组件使用系统仿冒标签 `com.apple.accountsd.helper` 与 `com.apple.metadata.mds.worker`（对应模块 `AccountsHelper`、`mdworker_shared`）；代表性回传与后门基础设施包括 `lake-90[.]com`、`loop-88[.]com`、`152.42.143[.]45`、`199.91.221[.]4`、`193.233.210[.]226`、`delta-canvas[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意搜索广告引流与双轨仿冒落地页

* **行为序列与强迫交互**：
  1. 攻击者投放针对 Claude Code（以及 Homebrew、OpenAI Codex、ChatGPT 等热门开发工具）的 Google 赞助搜索广告（如10月2日滥用 ERP 站点 `uerp[.]com` 重定向至仿冒安装页 `claude-desk-code[.]com`），精准拦截正在检索安装方式的 macOS 开发者。
  2. 为覆盖警惕终端粘贴操作的目标，套件同时运营两条入口通道：路线 A 为伪造安装命令复制框（剪贴板调包，又称 PasteSwitch）；路线 B 为直接分发持有真实 Apple Developer ID 签名的 DMG 磁盘映像（如 `claude-desktop[.]com` 分发 `Claude.dmg`，`macosrj-us[.]com` 分发 `macOSRJ.dmg`，另有 `Antigravity.dmg` 与 `WPS Office.dmg`），无需用户执行任何复制粘贴即可绕过 Gatekeeper 初检。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 ChatGPT 诱饵页面标题原文】**
> * `"ChatGPT, now free for everyone"`（ChatGPT，现面向所有人免费开放）
>
> **【终端伪装下载回显文案原文】**
> * `"Downloading Claude: …"`（正在下载 Claude：…）
>
> **【原文转述话术】**
> * 仿冒安装弹窗在页面上展示与官方一致的真实安装命令，诱导开发者点击“Copy（复制）”按钮后粘贴进终端，但实际写入剪贴板的是携带伪装下载提示并静默拉取远端脚本的恶意命令。

#### 阶段 2：免粘贴签名 DMG / 剪贴板触发与多阶段解码加载

* **行为序列与强迫交互**：
  1. 若走剪贴板通道，开发者将看似正常的安装命令粘贴至终端执行，表面仅回显下载进度提示，后台却解码并拉取一阶段 `zsh` 诱饵加载脚本。
  2. 若走签名 DMG 通道，开发者双击运行经合法开发者证书签名的应用后，内置辅助脚本自动读取托管于 jsDelivr（GitHub 仓库）的远程配置笔记，或释放带有特定首行注释标记（`MEW_WHISK` 或 `NOCK_SHIFT`）的短脚本，无缝汇入同一一阶段加载链路。
  3. 一阶段脚本完成解码/解密（早期为 base64+gzip，2026年8月14日起切换为 AES-128-CTR 流加密并出现按块派生密钥变体）并执行二阶段逻辑：后台上报粘贴/加载遥测信标，将原生 Mach-O 载荷下载至 `/tmp/helper` 或隐藏的 `/tmp/.<随机名>` 路径，清除其隔离扩展属性后直接启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造系统弹窗索取开机密码与 root 持久化植入

* **行为序列与强迫交互**：
  1. AMOS 窃密核心启动后，调用 macOS 原生 AppleScript 界面机制（`osascript`）弹出带密码掩码输入框的对话框，仿冒系统级鉴权提示诱导受害者输入 macOS 登录密码。
  2. 获取管理员凭据后，恶意套件在系统级 `/Library/LaunchDaemons/` 目录写入两个仿冒苹果原生服务命名的持久化配置（`com.apple.accountsd.helper.plist` 与 `com.apple.metadata.mds.worker.plist`），并向用户目录隐藏路径（`~/Library/Application Support/.com.apple.accountsd/` 与 `.com.apple.metadata.mds/`）释放后门模块 `AccountsHelper` 与 `mdworker_shared`。
  3. 后门守护循环以5秒为周期持续检测控制台活跃用户并自动拉起模块（2026年6月版本基于 `osascript` 循环，9月至10月版本演进为 shell 守护循环），确保重启后与进程终止后均能自动恢复。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹出伪装成 macOS 系统鉴权提示的隐藏输入对话框，要求开发者输入系统登录密码以完成后续操作。

#### 阶段 4：云端开发凭据窃取与版本化后门控制

* **行为序列与强迫交互**：
  1. AMOS 窃密程序定向搜刮高价值开发者与个人资产，包括 AWS、gcloud、Docker 与 FileZilla 凭据、shell 历史记录、Bitwarden 等密码管理器数据、Telegram 会话资料以及加密货币钱包，通过明文 HTTP 回传至外泄服务器（如 `152.42.143[.]45`）并分阶段回报收集进度。
  2. 持久化后门向受控服务器注册获取唯一节点标识，并按演进协议版本（v1.4 至 v3.0）持续轮询任务指令与下发队列，导致单台开发者 Mac 失陷即可波及所在企业的云平台访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **快速轮换基础设施与低寿命域名对抗**：攻击者通常在每次新构建发布前1至2天注册全新载荷分发域名（回传信标域名则提前18至37天储备，且部分域名会在不同构建间切换角色），致使单纯依赖静态域名/IP 黑名单的防御机制对新构建普遍失效。
* **合法代码签名与托管滥用**：通过获取多个苹果开发者证书（`"OSMAN ASTUR"`、`"Mehmet Denizli"`、`"Batuhan Korkmaz"` 等）签署 DMG 安装包绕过 Gatekeeper 默认阻断，并借助 jsDelivr CDN 托管跳转指令文件隐蔽初始通信特征。
* **稳定不变的行为检测锚点与防御缓解**：尽管文件与域名频繁变化，该套件自2026年5月至11月的多项行为特征保持高度稳定，适合作为端侧行为检测重点：
  1. **固定信标与载荷路径特征**：跨版本持续向 `/api/metrics/run?event=pasted`（9月18日起新增 `event=stager`）发送信标，并采用固定形态的载荷拉取路径及 `/tmp` 隐藏文件落地后清除隔离属性的操作序列。
  2. **越权目录仿冒与高频守护循环**：苹果官方系统守护进程仅位于 `/System/Library/LaunchDaemons/`，检测非苹果官方组件向 `/Library/LaunchDaemons/` 写入 `com.apple.*` 配置、从用户 `Application Support` 隐藏 `.com.apple.*` 目录启动进程，或以每5秒高频查询控制台用户状态的异常循环，可有效发现存量感染。
  3. **交互式解码与密码弹窗审计**：重点审计交互式终端或签名应用子进程直接调用解码/解密管道执行远程脚本，以及非官方/未签名进程拉起隐藏输入 `osascript` 对话框的高危行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Claude Code Ads are Installing AMOS on Macs via Signed DMG Route & xattr -c Quarantine Bypass - Mate Security](https://mate.security/labs/fake-claude-code-ads-are-installing-amos-on-macs)
