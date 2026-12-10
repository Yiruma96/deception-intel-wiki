# [事件] macOS窃密脚本与XCSSET滥用自动化权限弹窗诱导单点允许操控访达越权读盘案

* **攻击类型**：高危权限诱导 · 隐私保护绕过（TCC 授权降级与跨进程代理滥用）
* **活跃时间与地区**：2020年8月（XCSSET 零日 TCC 绕过曝光）— 2025年3月（macOS 15.4 新增端点安全 TCC 事件审计） · 全球 macOS 终端（波及 macOS Mojave 10.14 至 Sequoia 15.x 等多代系统）
* **涉事软件与样本**：恶意家族 `XCSSET`、`ColdRoot`、`WindTape`、`JokerSpy`（含 `xcc` 权限探测组件）；滥用系统组件 `Finder`（访达）、`tccd`（`/System/Library/PrivateFrameworks/TCC.framework/Support/tccd`）、`/usr/sbin/screencapture`、`Terminal`（`com.apple.Terminal`）；涉及高危权限 `kTCCServiceAppleEvents`（自动化）、`kTCCServiceSystemPolicyAllFiles`（完全磁盘访问，FDA）、`kTCCServiceScreenCapture`（屏幕录制）、`kTCCServiceAccessibility`（辅助功能）；关联漏洞 `CVE-2020-9771`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始落地与环境权限探测

* **行为序列与强迫交互**：
  1. 恶意软件（如 XCSSET、JokerSpy、WindTape 等）在受害者 macOS 终端落地运行后，面临系统透明性、同意与控制框架（TCC）对桌面、文稿、下载目录及录屏、辅助功能等资源的访问拦截。
  2. 部分样本（如 JokerSpy 的 `xcc` 组件）先行查询当前会话锁屏状态、活跃前台应用以及 FDA、屏幕录制与辅助功能等 TCC 授权状态；XCSSET 则遍历 `/Applications` 目录，检索硬编码列表中的高频已授权第三方应用（如 Xcode、Camtasia、Zoom 等）以寻找可借壳利用的权限上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过失败或低门槛触发自动化 / 仿冒系统授权弹窗

* **行为序列与强迫交互**：
  1. 在直接修改 `TCC.db`（早期 ColdRoot 手法）或利用应用包嵌套继承权限（XCSSET 于 2020 年 8 月被披露、苹果于 2021 年 5 月在 macOS 11.4 及 10.15.7 安全更新中修补的 TCC 绕过漏洞）失效后，攻击者转向更普遍的显式弹窗诱导路径。
  2. 常规申请完全磁盘访问（FDA）需用户在“系统设置”中输入管理员密码手动勾选；而攻击脚本通过 AppleEvents 向 `Finder` 发起自动化控制请求，或如 XCSSET 直接伪造名为 `"Finder"` 的恶意应用请求目录/控制权限，将高门槛的密码鉴权降级为免密码单点确认弹窗。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（系统自动化授权框 / 仿冒 Finder 弹窗）】**
> * 触发系统原生的自动化控制确认对话框，提示应用程序请求控制 `"Finder"`，或由 XCSSET 伪造的假 `"Finder"` 应用弹出目录访问确认框，全程不要求输入管理员密码，仅提供 `"OK"`（「好」）单点放行按钮。

#### 阶段 3：端内单点放行形成持久隐蔽授权

* **行为序列与强迫交互**：
  1. 受害者在缺乏权限后果提示的情况下点击 `"OK"`（「好」）完成授权，误以为仅允许了一次普通文件协同操作。
  2. 系统将该控制权持久写入 TCC 数据库（并非单次有效），且被授权控制 `Finder` 的应用仅列于“自动化”面板，既不显示在“完全磁盘访问（FDA）”列表中，`Finder` 自身也因拥有不可撤销的系统级 FDA 特权而不会出现在 FDA 面板中，导致用户与管理员长期难以察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借访达代理越权读盘与隐蔽驻留

* **行为序列与强迫交互**：
  1. 获得自动化控制权后，攻击脚本借由 `Finder` 的不可撤销 FDA 特权跨目录访问并复制受 TCC 保护的桌面、文稿等敏感文件；若终端 `Terminal` 此前曾被管理员授予 FDA，甚至连非管理员标准用户也可借 APFS 本地快照机制读取全盘其他用户的私密数据（关联 `CVE-2020-9771` 设计边界）。
  2. 同时，由于 TCC 并不阻止未授权进程向受保护目录（如桌面、文稿、iCloud 目录）写入文件并回读自身写入的内容，恶意软件可借此将载荷隐藏在缺乏 FDA 权限的安全监测工具盲区内；而 WindTape 等样本则在获得用户放行后调用 `/usr/sbin/screencapture` 持续截屏窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨进程权限代理与认证降级机制**：macOS 的 `tccd` 守护进程以 `kTCCService*` 标识管理百余项隐私权限。其中 `Finder` 天生持有不可撤销的 `kTCCServiceSystemPolicyAllFiles` 特权；当任意进程取得 `kTCCServiceAppleEvents` 对 `Finder` 的控制许可后，即可通过 AppleEvents 代理执行受保护路径文件操作，实质形成免管理员密码的 FDA 后门路径。
* **历史恶意家族 TCC 对抗演化**：
  * **XCSSET**：先尝试利用历史 TCC 包边界缺陷，将编译态 AppleScript 载荷植入已获权宿主应用包内借用权限；补丁生效后回退至伪装 `Finder` 名称与图标的应用包，直接诱导用户单点放行 TCC 弹窗。
  * **JokerSpy（`xcc`）与 WindTape**：分别体现权限侦察与系统内置工具（`screencapture`）调用触发用户授权的典型模式。
* **端侧审计机制演进与归因盲区**：苹果在 macOS 15.4 的 Endpoint Security 框架中新增 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY` 通知事件（对应结构 `es_event_tcc_modify_t`，涵盖 `service`、`identity`、`update_type`、`instigator`、`responsible`、`right`、`reason` 等字段）。但 Objective-See 实测表明，该事件仅在权限发生授予或撤销变更时触发（静默拒绝或自带私有 TCC 权限声明的二进制不触发），且通过终端运行的恶意工具（如 JokerSpy `xcc`）往往仅归因到 `com.apple.Terminal` 而缺失真实恶意子进程信息，且目前尚缺乏同步拦截型 `AUTH` 事件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bypassing macOS TCC User Privacy Protections By Accident and Design - SentinelLabs](https://www.sentinelone.com/labs/bypassing-macos-tcc-user-privacy-protections-by-accident-and-design)
  * [TCCing is Believing: Apple finally adds TCC events to Endpoint Security! - Objective-See](https://objective-see.org/blog/blog_0x7F.html)
