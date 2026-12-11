# [事件] macOS ClaudeFix共享对话ClickFix诱导FDA授权与假密码框（Zscaler）

* **攻击类型**：高危权限诱导 · AI 共享对话 ClickFix 社会工程投递 + 完全磁盘访问（FDA）授权诱导 + 假系统密码框窃密
* **活跃时间与地区**：2026 年 6 月 12 日–19 日集中活跃（Zscaler 于 2026 年 7 月 15 日披露）· 面向全球通过 Google 搜索 Claude 下载入口的 macOS 用户（投递域名广泛采用美国地方服务行业主题）· Zscaler Internet Access（ZIA）共观测到 22 个独立 Google 广告活动 ID 与 7 个独立搜索触发词（`utm_term`）；Anthropic 接报后已在报告发布前下架涉事共享对话
* **涉事软件与样本**：滥用 Anthropic Claude 平台共享对话链接（账号显示名伪造为 `Apple Support`）；投递恶意家族 **MacSync Stealer**（Zscaler 检测名 `HTML.Trojan.ClickFix`、`OSX.PWS.MacSync`）；典型一阶段及载荷托管域名 `lasvegaslaminateflooring[.]com`（报告另披露 200 余个同类托管域名，如 `realtorsmichigan[.]com`、`centralfloridapowerwash[.]com`、`syracusefertilitycenter[.]com`、`dogtrainersgeorgia[.]com`、`miamipcsupport[.]com`、`homeinspectionsdelaware[.]com` 等）；目标覆盖 13 款 Chromium 内核浏览器、4 款 Gecko 内核浏览器、36 款密码管理器及 2FA 扩展、80 余款加密货币浏览器钱包扩展与 21 个桌面钱包目录

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Google 恶意广告与伪装官方共享对话）

* **行为序列与强迫交互**：
  1. 攻击者在 Google 投放付费搜索广告，精准拦截搜索 `claude`、`claude ai`、`claude code`、`claude mac`、`ai claude`、`claude code desktop mac` 及中文关键词 `claude 客户 端` 等词条的 macOS 用户。
  2. 广告链接直接指向 Anthropic 官方域名的 Claude 共享对话页面，利用可信主域名降低受害者戒备。
  3. 攻击者预先将自身 Claude 账号显示名称设为 `Apple Support`，使共享对话右上角呈现官方背书外观。
* **真实诱骗原话 / 界面文案**：

> **【共享对话发布者标识】**
> * `"Shared by Apple Support"`（由 Apple Support 分享）

#### 阶段 2：诱导执行（ClickFix 终端粘贴运行）

* **行为序列与强迫交互**：
  1. 共享对话页面以安装软件或排障步骤为包装，展示经 Base64 编码隐藏真实 URL 的终端安装指令。
  2. 受害者按页面指引将指令复制并粘贴至 macOS 终端（Terminal）运行，从而绕过常规下载与 Gatekeeper 校验，拉取并内存中执行后续 Zsh 与 AppleScript 载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 共享对话页面伪装成软件安装/修复指南，诱导用户将包含 Base64 混淆外链的终端命令复制并粘贴至 macOS 终端执行。

#### 阶段 3：端内强迫交互与权限授权（FDA 探测、弹窗诱导与假密码框）

* **行为序列与强迫交互**：
  1. 三阶段 AppleScript 载荷启动后首先尝试读取 `~/Library/Cookies/`，以此探测当前终端进程是否具备 macOS 完全磁盘访问（Full Disk Access, FDA）权限。
  2. 若缺乏 FDA 权限，载荷向用户 Shell 启动配置（`~/.zshrc`）写入持久化重新拉取逻辑，同时弹出明确提示框催促用户授予权限并重启终端，并自动打开 macOS“安全性与隐私”设置面板引导手动开启 FDA。
  3. 当用户授予 FDA 并重新打开终端触发载荷后，脚本清理 `~/.zshrc` 中的持久化条目，随后创建本地互斥锁目录，并弹出伪造的 macOS 系统密码框诱骗受害者输入开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【完全磁盘访问权限诱导弹窗】**
> * 标题：`"Full Disk Access required!"`（需要完全磁盘访问权限！）
> * 正文：`"Please allow access and reopen the terminal"`（请允许访问并重新打开终端）
>
> **【原文转述话术】**
> * 在确认获取完全磁盘访问权限后，弹出仿冒系统样式的密码输入框，诱骗受害者输入 macOS 登录密码。

#### 阶段 4：窃密、分片外传与硬件钱包组件替换尝试

* **行为序列与强迫交互**：
  1. 载荷将采集内容暂存至 `/tmp/sync[随机数字]` 目录：窃取系统钥匙串（`~/Library/Keychains/*.keychain-db`）、13 款 Chromium 浏览器与 4 款 Gecko 浏览器的 Cookie 与登录数据库、36 款密码管理器与 2FA 扩展数据、系统与运行进程指纹、Shell 历史与云凭据（`~/.ssh`、`~/.aws`、`~/.kube`）、Telegram Desktop 数据、Safari/Apple Notes 数据、常见敏感后缀本地文档，以及 80 余款 Web 钱包扩展和 21 个桌面加密钱包目录。
  2. 将暂存目录压缩为 `/tmp/osalogging.zip`，由二阶段脚本按 10 MB 分片经 HTTP PUT 请求外传至 C2 门控接口（单片失败最多重试 8 次），传输完成后删除临时压缩包、暂存目录与锁目录以清除痕迹。
  3. 载荷最后检测主机是否安装 Ledger Wallet、Ledger Live 或 Trezor Suite，若存在则尝试从控制端对应路径（`/ledger/`、`/ledger/live/`、`/trezor/`）拉取疑似特洛伊化替换载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三阶段无文件内存接力架构**：一阶段利用经 Base64 编码隐藏路径的下载请求获取经 Base64 与 gzip 双重封装的脚本；二阶段将标准输出与错误输出静默重定向后，携带硬编码令牌与 `api-key` 请求头拉取三阶段核心载荷并直接管道交由 `osascript` 执行，尽量减少磁盘落地文件。
* **条件式 Shell 持久化与自清理机制**：不同于常规长期驻留木马，MacSync Stealer 仅在 `~/Library/Cookies/` 权限探测失败时短暂注入 `~/.zshrc`，利用用户“授予 FDA 后重开终端”的交互闭环完成二次唤醒，成功获取权限后立即自删持久化语句并在外传结束时清除 `/tmp/osalogging.zip`。
* **作者语言痕迹**：Zscaler 在三阶段 AppleScript 载荷中发现了俄语开发注释（如提及直接复制含 WAL/SHM 在内的重要文件、移除在 Firefox 运行时易崩溃的 `SafeSQLiteCopy`），指向讲俄语的威胁开发背景。
* **端侧防御要点**：重点监测终端执行混淆外链脚本后紧随探测受保护目录、改写 `~/.zshrc`、自动唤起系统隐私设置面板以及经 `osascript` 触发非原生密码弹窗的异常行为链，并在网络侧阻断仿冒本地商户主题的异常分片上传基础设施。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zscaler ThreatLabz (2026-07-15) — ClaudeFix: Shared Claude Chats Meet ClickFix (MacSync Stealer)](https://threatlabz.zscaler.com/blogs/security-research/claudefix-shared-claude-chats-meet-clickfix)
