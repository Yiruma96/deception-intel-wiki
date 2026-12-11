# [事件] North Pole Security解析MacSync与假Maccy冒充Finder防御（2026-12）：剪贴板工具伪装与Santa端侧拦截规则

* **攻击类型**：macOS 信息窃密木马与后门（Infostealer / Backdoor） / 开源剪贴板工具仿冒（假 `Maccy`）与伪装系统核心组件 `Finder`（`Finder.app` / `com.apple.finder.agent`）逃逸及完全磁盘访问诱导
* **活跃时间与地区**：2026 年 12 月 North Pole Security Santa Advent 2026 Day 6 专题披露（综合 ManageEngine 2026 年 6 月披露的假 `Maccy` 活动、Jamf Threat Labs 2026 年 7 月披露的 `PamStealer` 假 `Maccy` 链及 Kaspersky 2026 年 9 月披露的 `MacSync` Objective-C 后门变体） · 全球 macOS 桌面终端 · 面向开源效率工具用户、开发者与加密货币持有者（原文未披露具体感染数量或涉案金额）
* **涉事软件与样本**：
  * 恶意家族与仿冒对象：`MacSync`（Swift 窃密模块 + Objective-C 后门模块）及仿冒热门开源剪贴板管理器 `Maccy` 的木马化安装载荷（含关联 `PamStealer` 家族，分发钓鱼域名 `maccyapp[.]com`）
  * 假 `Finder` 伪装体与持久化路径：
    * `MacSync` 变体：Objective-C 后门伪装为系统原生 `Finder` 进程，备份部署于 `$HOME/Library/Application Support/System`，通过 LaunchAgent `com.apple.finder.agent`、`~/.zshrc` 与全局 Git hook 触发 `.repair-run` 维护驻留
    * 假 `Maccy` 变体：在 `~/Library/Application Support/`（如 `~/Library/Application Support/com.apple.finder.core/Finder.app`）下构建伪造应用包（Bundle ID 如 `com.apple.finder.core` 或 `com.apple.finder.monitor`，部分变体伪装为 `Software Update.app`），拷入正版 `Finder.icns` 图标并以 `codesign -fs - --deep` 进行 ad-hoc 签名，通过 Login Item（`SMAppService` 与旧版 `LSSharedFileList`）持久化
  * 其他关联线索与防御工具：C2 域名 `avenger-sync[.]live/api/sync`、自愈日志 `$HOME/Library/Logs/.sysnotif-agent.log`；防御方案依托 North Pole Security `Santa`（CEL 回退规则与 Lockdown 模式）及 `Workshop`；本篇暂无挂载本地单包报告

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒开源剪贴板工具 `Maccy` 与热门应用引流

* **行为序列与强迫交互**：
  1. 攻击者瞄准搜索免费开源剪贴板工具 `Maccy` 的 macOS 用户，搭建仿冒网站（如 `maccyapp[.]com`）或借虚假软件/加密应用网页引导下载恶意磁盘映像（`.dmg`）。
  2. 假 `Maccy` 磁盘映像内置编译后的 AppleScript/JXA 脚本文件（如 `Maccy.scpt`），部分诱饵文本在 `"Maccy"` 字样中混用外观相同的希腊/西里尔同形异义字符以规避简单字符串匹配；用户双击 `.scpt` 将绕过传统应用安装路径，由系统默认通过 `Script Editor` 打开，并被引导按 `⌘+R` 运行以避开部分针对下载应用的 Gatekeeper 与 `com.apple.quarantine` 拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装成 `Maccy` 安装包打开后展示精简指引文案，引导受害者在 `Script Editor` 中按下 `⌘+R`（或点击 ▶ Run 按钮）以运行脚本完成安装（真实载荷隐藏在大量空白行下方）。

#### 阶段 2：在 `~/Library/Application Support` 构造假 `Finder.app` 并执行本地自签名

* **行为序列与强迫交互**：
  1. 假 `Maccy` 载荷通过内嵌 JXA 调用原生 `NSURLSession` 拉取二阶段二进制，在用户可写的 `~/Library/Application Support` 子目录（例如 `com.apple.finder.core/Finder.app`）创建伪造应用包，写入伪造 `Info.plist` 并复制系统正版 `Finder.icns` 图标，随后调用 `codesign -fs - --deep` 执行 ad-hoc 签名并隐藏 Dock 图标静默启动。
  2. `MacSync` 变体则将伪装为 `Finder` 的 Objective-C 后门副本写入非常规系统名目录 `$HOME/Library/Application Support/System`，混迹于常见后台进程名称中逃避用户与管理员排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借 `Finder` 高信任外衣诱骗输入密码与授予完全磁盘访问

* **行为序列与强迫交互**：
  1. 假 `Maccy`（`PamStealer` 关联链）在交互桌面先以诱饵应用名义弹出高仿 macOS 原生样式的密码输入框，利用 PAM API 在本地核验登录密码，输错则循环重弹直至获得真实口令；随后立即弹出伪造的系统应用损坏警告，误导受害者将原始安装包移入废纸篓并以为下载失败。
  2. 为获取受 macOS 隐私边界限制的跨应用与邮件数据，载荷会在运行后延迟数十分钟（最长约 40 分钟）才弹出携带正版 `Finder` 图标的假系统告警，声称「Finder」已失去对受保护数据的访问权限；受害者点击「Open Settings」后被直达引导至系统设置「完全磁盘访问（Full Disk Access）」面板，并在授权列表中看到名为「Finder」且带正版图标的恶意条目，极易误信授权。
* **真实诱骗原话 / 界面文案**：

> **【假系统认证与损坏诱骗弹窗文案（假 Maccy 关联链）】**
> * `"Maccy wants to make changes. Enter your password to allow this,"`（“Maccy 想要进行更改。输入您的密码以允许此操作。”）
> * `"'Maccy' is damaged and can't be opened. You should move it to the Trash"`（“‘Maccy’已损坏，无法打开。您应该将它移到废纸篓。”）
>
> **【原文转述话术（冒充 Finder 诱导完全磁盘访问）】**
> * 恶意进程以正版 `Finder` 图标弹窗声称「Finder」失去对受保护数据的访问权限，并提供「Open Settings（打开设置）」按钮将受害者直接带往系统设置「完全磁盘访问」授权面板，利用列表中显示的「Finder」名称与图标诱骗用户开启高危访问开关。

#### 阶段 4：隐蔽持久化驻留、窃密外传与 Santa 端侧拦截

* **行为序列与强迫交互**：
  1. 驻留阶段，`MacSync` 写入并加载 LaunchAgent `com.apple.finder.agent`，同时在 `.ZSHRC` 与全局 Git hooks 植入 `.repair-run` 自愈脚本并终止 `BTMNotificationAgent`、`NotificationCenter` 与 `BackgroundTaskManagementAgent` 以屏蔽新增后台项系统通知；假 `Maccy` 则同步通过 `SMAppService` 与嵌入式 `/private/tmp/System Settings` 辅助程序调用旧版 `LSSharedFileList` 注册登录项。
  2. 驻留后载荷高频轮询剪贴板（`pbpaste`）并收割浏览器凭据、加密钱包、钥匙串及受完全磁盘访问保护的本地数据，经加密通道外传至 C2。
  3. North Pole Security 强调真正的 macOS `Finder` 必驻留于 `/System/Library/CoreServices/Finder.app` 且为 Apple Platform Binary；在端点启用 Santa CEL 规则或 Lockdown 模式可在执行瞬间直接拦截任何非平台二进制的假 `Finder` 执行链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Santa CEL 假 `Finder` 阻断规则（Advent 2026 Day 6 原生防御规则）**：
  ```cel
  !target.is_platform_binary && (path.lowerAscii().endsWith('/finder') || path.lowerAscii().contains('/finder.app/')) ? BLOCKLIST : UNSPECIFIED
  ```
  该规则在允许苹果官方平台二进制 `/System/Library/CoreServices/Finder.app` 正常运行的同时，直接将所有位于用户目录（如 `~/Library/Application Support/.../Finder.app`）或 `/tmp` 下且不具备 Apple Platform Binary 身份的仿冒 `Finder` 执行体置入 `BLOCKLIST`；配合 Santa Lockdown 模式可阻断一切未签名及 ad-hoc 签名辅助二进制，并建议对非系统目录的 `com.apple.finder.agent` 等 `com.apple.*` LaunchAgent 实施信号监控。
* **时间解耦与双层持久化特征**：假 `Maccy`（`PamStealer` 链）刻意将完全磁盘访问诱骗弹窗延迟至启动后长达 40 分钟触发，切断用户对“打开下载软件”与“Finder 权限报错”的因果联想；同时混合使用现代 `SMAppService` 与旧版 `LSSharedFileListInsertItemURL` 注册 Login Item。`MacSync` 则额外通过终止系统后台任务通知代理抑制用户侧感知。
* **资料核验说明**：本地语料快照 `northpole-security-10fc1bf97e/source.md` 在抓取时仅保留了 Day 6 标题而正文混入了同专栏 Day 1 页面内容，故本档案已基于 `advent/2026/6` 专栏实际 CEL 规则及其引述的 Kaspersky（MacSync）与 ManageEngine / Jamf（Fake Maccy）分析完成校验重构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacSync and fake Maccy posing as Finder | Santa Advent 2026 Day 6 - North Pole Security](https://northpole.security/advent/2026/6)
