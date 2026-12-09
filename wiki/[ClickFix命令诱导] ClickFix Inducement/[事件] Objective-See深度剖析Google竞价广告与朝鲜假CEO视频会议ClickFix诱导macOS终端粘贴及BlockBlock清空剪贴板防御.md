# [事件] Objective-See深度剖析Google竞价广告与朝鲜假CEO视频会议ClickFix诱导macOS终端粘贴及BlockBlock清空剪贴板防御

* **攻击类型**：ClickFix 社会工程剪贴板命令投毒诱导终端执行（借 Google Sponsored 竞价广告、LLM 公共 Artifact 页面、仿冒 Apple "Support Team" 故障排查文章及朝鲜 APT 假冒 CEO 视频会议诱导用户按 `⌘+V` 粘贴恶意 Shell 命令，绕过 Gatekeeper 与 Notarization）
* **活跃时间与地区**：2026-02-11（Moonlock Lab 披露 Google 赞助广告与 Anthropic 公共页面 ClickFix 投毒）至 2026-02-15（Objective-See 发布专题分析并推出 BlockBlock v2.3.0 粘贴防护） · 全球 macOS 与 Windows 用户，其中朝鲜 `UNC1069` 重点针对加密货币行业人员 · 单日即有逾 15,000 名 macOS 搜索用户触达恶意 Google Sponsored 结果（Moonlock Lab 观测同一天内发现 2 种滥用合法平台的 ClickFix 变体）
* **涉事软件与样本**：涉事威胁组织与载荷包括朝鲜国家级威胁组织 `UNC1069`、窃密恶意软件 `MacSync` loader；被滥用的合法平台与搜索入口包括 Google Sponsored 竞价广告、`Anthropic` 公共 Artifact 页面、仿冒 Apple "Support Team" 磁盘空间工具排查文章；诱导粘贴目标终端覆盖 `com.apple.Terminal`、`com.googlecode.iterm2`、`com.mitchellh.ghostty`、`net.kovidgoyal.kitty`、`dev.warp.Warp-Stable`；端侧防护工具为 Objective-See `BlockBlock v2.3.0`（Paste Protection Mode）。原文未披露具体样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Google 竞价广告、LLM 公共页面与假冒 CEO 视频会议）

* **行为序列与强迫交互**：
  1. **案例 1（Google Sponsored 广告 + LLM 公共页面与仿冒 Apple 支持文章，2026-02-11 Moonlock Lab 披露）**：攻击者购买针对常见 macOS 问题（如磁盘空间管理等）的 Google Sponsored 置顶搜索广告，并滥用合法平台（包括 `Anthropic` 公共 Artifact 页面）托管恶意排障指导文本，使大语言模型（LLM）向毫无防备的搜索用户直接输出 ClickFix 指令；另一变体则伪装成 Apple 官方 `"Support Team"` 文章，针对搜索 macOS 磁盘空间工具的用户提供终端排查指南。该类广告在披露当日即触达超过 15,000 名用户。
  2. **案例 2（朝鲜 `UNC1069` 假冒 CEO 视频会议，2026-02 Google Mandiant 披露）**：朝鲜国家级威胁组织 `UNC1069` 在加密货币行业物色目标并主动接洽，诱使受害者加入一场看似由知名企业 CEO 主持的在线视频会议。会议接通后，假冒 `"CEO"` 声称受害者电脑存在音频故障，借机实时指挥受害者在系统上运行排障命令以“修复音频”。
* **真实诱骗原话 / 界面文案**：

> **【假冒官方与高管界面/口头转述话术】**
> * 原文转述（Moonlock 仿冒支持文章）：搜索 macOS 磁盘空间清理工具的用户被引导至一篇冒充 Apple `"Support Team"`（“支持团队”）的文章，文章指示用户在 Terminal 中执行命令以解决问题。
> * 原文转述（UNC1069 假冒 CEO 会议）：假冒 `"CEO"` 在视频通话接通后声称受害者电脑正遭遇音频问题（`"experiencing audio issues"`），并指示受害者在系统上运行排障命令以解决该故障。

#### 阶段 2：诱导复制恶意 Shell 载荷并打开终端

* **行为序列与强迫交互**：
  1. 在上述 Google 竞价广告指向的 LLM 公共 Artifact 页面、仿冒 Apple 支持文章或视频会议聊天指引中，攻击者要求受害者复制一段预先构造好的终端排障命令。
  2. 受害者将恶意文本写入系统剪贴板（`NSPasteboard`）后，按页面或假冒 CEO 指引切换并打开 macOS 原生 `Terminal`（或 `iTerm2`、`Ghostty`、`Kitty`、`Warp` 等终端应用）。
* **真实诱骗原话 / 界面文案**：

> **【LLM 公共 Artifact 页面给出的诱导终端命令原话】**
> * `echo "..." | base64 -D | zsh` （诱导受害者复制该命令并粘贴到 Terminal 中执行）

#### 阶段 3：端内强迫交互（按 `⌘+V` 粘贴）绕过 Gatekeeper 与端侧剪贴板拦截边界

* **行为序列与强迫交互**：
  1. 受害者在终端窗口内按下 macOS 通用粘贴快捷键 `⌘+V`（Command+V）或通过右键粘贴将攻击者控制的命令输入交互式 Shell；此类用户主动在已有终端会话中执行的任意命令会直接绕过 macOS 的 `Gatekeeper` 与公证（`Notarization`）校验（因为系统防护仅管制应用程序启动，不管制终端内置命令解释）。
  2. 端侧防护响应（`BlockBlock v2.3.0` Paste Protection Mode）：若终端已开启基于辅助功能（Accessibility）的全局按键监听，在检测到焦点窗口属于终端列表且触发 `⌘+V` 时，会立即向目标终端进程发送 `kill(frontApp.processIdentifier, SIGSTOP)` 暂停执行，提取并展示剪贴板命令内容弹窗确认；若用户选择阻断（`Block`），则直接调用 `[NSPasteboard.generalPasteboard clearContents]` 清空剪贴板，在命令落入 Shell 解释器前完成截断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外施害方话术（绝大多数已观测 ClickFix 活动均明确指示用户使用键盘快捷键 `⌘+V` 完成粘贴）。

#### 阶段 4：载荷解码执行与恶意后门/窃密器植入

* **行为序列与强迫交互**：
  1. 在未部署粘贴拦截防御的终端上，`echo "..." | base64 -D | zsh` 或等效排障指令被 `zsh` 逐行解析执行，将内嵌 Base64 数据解码并通过管道直接送入 Shell 解释器（由于 `echo` 等内建命令由 Shell 直接处理，甚至不会立刻在部分执行前点产生独立外部进程事件）。
  2. 解码后的脚本下载并执行第二阶段载荷——在 Moonlock 案例中为 `MacSync` 窃密器（stealer）加载器，在 `UNC1069` 案例中则直接导致受害者加密货币行业终端设备感染恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ClickFix 终端投毒核心命令模式与检测难点**：
  * 典型诱骗载荷采用 `echo "..." | base64 -D | zsh` 管道解码直执行范式，配合 `curl` 管道、`osascript`、`exec*` 调用规避传统落地可执行文件检测与 `Gatekeeper` / `Notarization` 审查。
  * 原文指出 Apple Endpoint Security 框架并不存在 `ES_EVENT_TYPE_AUTH_PASTE` 事件，且终端按行解释粘贴输入时对 `echo` 等 Shell 内建命令不会触发独立的 `ES_EVENT_TYPE_AUTH_EXEC` / `ES_EVENT_TYPE_NOTIFY_EXEC` 进程创建事件，导致仅靠进程执行层遥测在行为已部分生效后才可见。
* **Objective-See `BlockBlock v2.3.0` 全局按键监听与剪贴板清空机制源码摘录**：
  1. 校验并申请辅助功能权限（`AXIsProcessTrusted` / `AXIsProcessTrustedWithOptions`）：
     ```objc
     if(!AXIsProcessTrusted()) {
         AXIsProcessTrustedWithOptions((__bridge CFDictionaryRef)@{
             (__bridge id)kAXTrustedCheckOptionPrompt:@YES
         });
     }
     ```
  2. 注册全局 `⌘+V` 键盘监听（`NSEvent addGlobalMonitorForEventsMatchingMask:handler:`）：
     ```objc
     [NSEvent addGlobalMonitorForEventsMatchingMask:NSEventMaskKeyDown
                                            handler:^(NSEvent *event) {
         if ((event.modifierFlags & NSEventModifierFlagCommand) &&
             ([[event.charactersIgnoringModifiers lowercaseString] isEqualToString:@"v"])) {
             // Command+V was pressed!
         }
     }];
     ```
  3. 识别前台终端应用（`NSWorkspace.sharedWorkspace.frontmostApplication`）、发送 `SIGSTOP` 冻结进程并在拦截后清空剪贴板：
     ```objc
     static NSSet *terminalBundleIDs = nil;
     static dispatch_once_t onceToken;
     dispatch_once(&onceToken, ^{
         terminalBundleIDs = [NSSet setWithArray:@[
             @"com.apple.Terminal",
             @"com.googlecode.iterm2",
             @"com.mitchellh.ghostty",
             @"net.kovidgoyal.kitty",
             @"dev.warp.Warp-Stable"
         ]];
     });

     NSRunningApplication *frontApp = NSWorkspace.sharedWorkspace.frontmostApplication;
     if (frontApp && [terminalBundleIDs containsObject:frontApp.bundleIdentifier]) {
         // Command+V was pressed in a terminal application!
     }
     ```
     确认目标为终端后调用 `kill(frontApp.processIdentifier, SIGSTOP)` 挂起进程，用户点击 `Block` 后执行 `[NSPasteboard.generalPasteboard clearContents]` 清空剪贴板；启用 `Apply Heuristics`（`shouldAllowPaste:`）时还会针对文本长度、Shell 管道、`base64`、`curl`、`osascript`、`exec*` 等特征过滤告警，并支持按同一 Terminal 实例信任后续粘贴以缓解告警疲劳。原文同时指出该机制存在未覆盖 `右键菜单 -> 粘贴`（Right-click → Paste）及无官方剪贴板写入回调 API 等边界局限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix: Stopped at ⌘+V - Objective-See's Blog](https://objective-see.org/blog/blog_0x85.html)
