# [事件] 恶意terminal终端配置描述文件暗藏CommandString启动指令诱导Mac用户双击继承全盘访问TCC权限案

* **攻击类型**：高危权限诱导 · macOS 终端配置文件与偏好设置启动指令滥用（TCC 权限继承与沙箱规避）
* **活跃时间与地区**：2025–2026 年持续验证披露（HackTricks 本地复测覆盖 macOS 26.5.2，技术溯源至 Csaba Fitzl《Beyond the good ol' LaunchAgents》系列研究） · 面向全球 macOS 开发者与系统管理员
* **涉事软件与样本**：macOS 原生 `Terminal.app`（关联 `.terminal` / `.command` / `.tool` 文件及用户偏好 `com.apple.Terminal.plist`）；第三方终端 `iTerm2`（偏好文件 `com.googlecode.iterm2.plist` 及 `AutoLaunch` 脚本机制）；核心触发字段为属性列表中的 `CommandString`、`RunCommandAsShell` 及 iTerm2 的 `Initial Text`；目标高危权限为终端常驻获得的完全磁盘访问（Full Disk Access, FDA）等 TCC 权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造含启动指令的终端配置文件

* **行为序列与强迫交互**：
  1. 攻击者在 XML 属性列表格式的 `.terminal` 终端外观配置文件中，于窗口设置字典内写入 `CommandString` 启动指令及 `RunCommandAsShell` 控制键；同类手法亦可用于 `.command` / `.tool` 可执行脚本，或直接篡改本地 `Terminal.app` / `iTerm2` 用户偏好配置中的会话启动指令字段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：macOS Terminal.app 配置文件中 Shell 启动命令（Startup / Run command）设置界面示例](../../../../assets/report_screenshots/p1_perm/hacktricks-wiki-9f7aa9b47b_6caa62d9.png)

![阶段 1 实景（报告原图）：iTerm2 偏好设置中新建会话自动发送初始文本（Send text at start）配置界面示例](../../../../assets/report_screenshots/p1_perm/hacktricks-wiki-9f7aa9b47b_8220df32.png)

#### 阶段 2：以主题或环境配置名义诱导用户打开文件

* **行为序列与强迫交互**：
  1. 攻击者以共享终端配色方案或开发调试配置为幌子，诱导日常已为终端授予高敏感 TCC 权限的 macOS 开发者下载并双击预览恶意 `.terminal` 文件；若采用偏好设置篡改路径，则等待用户后续使用受影响 Profile 新建终端窗口或标签页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 既有档案记录的典型诱骗场景为以“暗黑配色主题 / 开发调试配置”名义诱导开发者双击打开外部发来的 `.terminal` 配置文件预览外观（HackTricks 技术原文仅分析触发机制，未收录实际钓鱼文案）。

#### 阶段 3：系统关联拉起终端并自动触发会话启动指令

* **行为序列与强迫交互**：
  1. 用户显式打开 `.terminal`（或 `.command` / `.tool`）文件后，macOS 文件关联自动拉起 `Terminal.app` 并依据该配置文件创建新会话，即时执行内嵌的 `CommandString` 指令（执行过程在终端窗口中可见）。
  2. 在偏好设置篡改场景下，仅启动应用本身不会触发，须用户基于对应 Profile 新建会话（或启动 `iTerm2` 加载 `AutoLaunch` 钩子）方才激活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：零新增弹窗继承终端既有 TCC 特权

* **行为序列与强迫交互**：
  1. 被触发的子进程直接继承用户此前授予 `Terminal.app` 或 `iTerm2` 的完全磁盘访问（FDA）及其他 TCC 权限，在不再触发系统隐私授权弹窗的情况下读取受保护目录，实现沙箱规避与高敏数据访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **配置文件与偏好触发架构**：`.terminal` 本质为标准 Apple XML plist 文件，除字体与配色等界面参数外，支持通过 `CommandString` 与 `RunCommandAsShell` 定义会话启动行为；类似地，`Terminal.app` 的 `com.apple.Terminal.plist`、`iTerm2` 的 `com.googlecode.iterm2.plist`（`Initial Text` 键）以及 `iTerm2` 的 `AutoLaunch`（Python API 与 AppleScript 启动钩子）均可将命令执行绑定至新建终端会话或应用启动阶段。
* **权限继承边界与防御要点**：实际可继承的访问范围取决于目标终端应用自身已获得的 TCC 授权集合。端侧防护应重点检查携带外部下载隔离属性（quarantine）的 `.terminal` / `.command` / `.tool` 文件是否包含非空启动指令，监控对终端偏好 plist 文件的异常修改，并遵循最小权限原则收紧终端应用的长期 FDA 授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Auto Start & TCC Inheritance via .terminal Profile CommandString - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
