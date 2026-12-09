# [事件] macOS 26屏幕录制权限改版为Screen & System Audio Recording且周期重确认按钮由Allow For One Month简写为Allow引发认知错位案

* **攻击类型**：高危权限诱导 · 屏幕与系统音频录制周期复核交互认知错位（跟踪软件与后台录屏滥用风险）
* **活跃时间与地区**：2024 年 8 月（macOS 15 Sequoia 引入周期复核）至 2026 年 9 月（macOS 26 Tahoe 界面改版实测披露）· 全球（波及 macOS Sequoia 与 macOS 26 Tahoe 终端用户；原文未披露具体发案数及经济损失）
* **涉事软件与样本**：macOS TCC 隐私保护框架（`ScreenCapture` 服务）、系统设置面板 `Screen & System Audio Recording` 与新增独立列表 `System Audio Recording Only`；原文以会议与录屏场景常见应用（如 Zoom、Microsoft Teams、Slack、Google Chrome、OBS Studio 等）及跟踪软件（Stalkerware）风险为例，无特定恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置诱导首次触发屏幕与音频录制授权

* **行为序列与强迫交互**：
  1. macOS 仅在应用首次调用系统捕获接口时将其列入隐私授权清单，跟踪软件或伪装录屏/会议类工具需诱导用户启动并触发首次权限弹窗，随后在系统设置中开启开关。
  2. 自 macOS 15 Sequoia 起，系统取消了通过 Control-点击菜单直接绕过 Gatekeeper 警告的方式，要求用户在「系统设置 → 隐私与安全性」审查未公证软件，并同步引入周期性屏幕录制告警机制以揭示隐蔽监控软件。
* **真实诱骗原话 / 界面文案**：

> **【macOS 应用首次请求录屏系统提示文案】**
> * `"wants to record this computer's screen."`（请求录制此电脑的屏幕。）

#### 阶段 2：按月周期复核机制弹出系统隐私告警

* **行为序列与强迫交互**：
  1. 约每隔一个月（早期 Sequoia 测试版为每周一次，后续调整为按月提示），macOS 会强制弹出系统复核对话框，提醒用户该应用可捕获屏幕与音频并收集桌面上所有打开窗口的信息。
  2. 个人终端上系统不提供关闭此周期提示或“永久静默允许”的选项（仅企业受管设备可通过 MDM 配置文件预授权豁免）。
* **真实诱骗原话 / 界面文案**：

> **【macOS 周期屏幕录制复核系统弹窗文案】**
> * `"[APP] can access this computer's screen and audio. Do you want to continue to allow access? This application may be able to collect information from any open applications on your desktop while the app is running."`（“[APP] 可访问此电脑的屏幕和音频。是否要继续允许访问？该应用运行时可能从您桌面上任何打开的应用中收集信息。”）

#### 阶段 3：macOS 26 按钮文案简写导致「单次放行」错觉

* **行为序列与强迫交互**：
  1. 在 macOS 26（Tahoe）中，周期复核对话框取消了原明确标注有效期的 `"Allow For One Month"` 按钮，改为无时长提示的 `"Allow"`（与 `"Open System Settings"` 并列），而底层按月授权机制保持不变。
  2. 用户在会议或日常操作前夕面对简化的 `"Allow"` 按钮时，容易误认为仅授予当次临时访问权限而直接点击放行，实质上继续开放了长达一个月的后台静默屏幕与音频捕获能力。
* **真实诱骗原话 / 界面文案**：

> **【macOS 26 周期复核对话框按钮变更对比】**
> * 改版前：`"Allow For One Month"`（允许一个月）
> * 改版后：`"Allow"`（允许） / `"Open System Settings"`（打开系统设置）

#### 阶段 4：设置项更名与音频列表分拆延误人工排查撤权

* **行为序列与强迫交互**：
  1. macOS 26 将原 `Screen Recording` 设置面板更名为 `Screen & System Audio Recording`（路径：`System Settings → Privacy & Security → Screen & System Audio Recording`），并单独拆出 `System Audio Recording Only` 独立权限列表。
  2. 普通用户按旧名称排查可疑录屏程序时易产生路径迷失，或在仅关闭屏幕录制项后遗漏独立系统音频录制权限，从而推迟对潜伏监控应用的完整撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **TCC 数据库构建绑定机制**：macOS 将屏幕录制授权记录于受系统完整性保护（SIP）约束的 TCC 数据库中，并与应用的代码签名及可执行路径绑定；若应用更新、移动安装路径或从挂载磁盘映像运行，原有授权不再匹配并将触发重复弹窗。
* **授权重置与范围控制**：用户侧无法直接编辑受保护的 TCC 数据库文件，只能通过系统设置开关或 `tccutil` 管理 `ScreenCapture` 项；重置时需指定具体应用 Bundle ID，避免无参数执行导致全机应用录屏授权清空。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS 26 Tahoe Renames Panel to 'Screen & System Audio Recording' and Changes Monthly Button to Plain 'Allow' - Qureco](https://qureco.qurio-inc.com/en/blog/macos26-screen-recording-permission)
  * [macOS Sequoia Introduces Periodic Screen Recording Stalkerware Warnings & Tighter Gatekeeper Protections - BleepingComputer](https://www.bleepingcomputer.com/news/apple/macos-sequoia-brings-better-gatekeeper-stalkerware-protections)
