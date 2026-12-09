# [事件] HackTricks macOS 辅助功能PostEvent模拟点击TCC允许与全隐私自授权链

* **攻击类型**：macOS TCC 高危隐私权限滥用 · 辅助功能（`kTCCServiceAccessibility`）与输入注入（`kTCCServicePostEvent`）驱动的系统设置自授权及输入/屏幕监控链
* **活跃时间与地区**：机制专题归档（覆盖 macOS 12.3+ `ScreenCaptureKit` 与 macOS Sonoma 录屏指示器等桌面版本演化） · 全球 macOS 桌面终端
* **涉事软件与样本**：
  * **核心 TCC 权限与服务**：`kTCCServiceAccessibility`（辅助功能）、`kTCCServicePostEvent`（输入注入）、`kTCCServiceListenEvent`（输入监控）、`kTCCServiceScreenCapture`（屏幕录制）及 `Full Disk Access`（完全磁盘访问）、摄像头与麦克风
  * **涉及系统组件与接口**：`TCC.db`（用户级与系统级授权库）、Quartz `CGEventTap` / `CGEventPost`、`AXUIElement` API、`ScreenCaptureKit` / `CGWindowListCreateImage`、`osascript`、`System Events`、`System Settings`
  * **典型受波及应用上下文**：`Safari`、`Chrome`、`1Password`、`Finder`、`Terminal`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：单点诱导获取辅助功能权限或注入已授权宿主

* **行为序列与强迫交互**：
  1. 攻击载荷诱骗用户为其授予 `kTCCServiceAccessibility`（辅助功能）或 `kTCCServiceListenEvent`（输入监控）权限；若目标主机已存在获授上述权限且关闭库验证或允许 `DYLD` 环境变量的应用，攻击者也可通过动态库加载继承其现有 TCC 授权。
* **真实诱骗原话 / 界面文案**：原文为权限机制解析专题，未披露前端具体社工话术。

#### 阶段 2：取得跨应用 UI 树控制与合成键鼠注入能力

* **行为序列与强迫交互**：
  1. 拥有 `kTCCServiceAccessibility` 后，恶意进程可通过 `AXUIElement` API 读取任意可见应用的界面控件、文本输入框及菜单状态，并执行点击与输入操控。
  2. 结合 `kTCCServicePostEvent`，攻击者可创建可注入事件类型的会话级事件监听，向系统投递合成鼠标点击与键盘敲击事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 3：自动点击 TCC 授权弹窗或驱动系统设置自勾选隐私开关

* **行为序列与强迫交互**：
  1. 恶意程序主动触发新的权限请求弹窗，利用合成鼠标事件定位并自动点击弹窗中的确认按钮，静默通过授权校验。
  2. 通过 `osascript` 调用 `System Events` 拉起并操控 `"System Settings"`，导航至 `"Privacy & Security"` 面板依次勾选摄像头、麦克风、屏幕录制与完全磁盘访问，将单一辅助功能权限滚雪球式放大为整机隐私控制。
* **真实诱骗原话 / 界面文案**：原文未披露前端社工话术（自动化脚本内部涉及定位系统授权弹窗的 `"Allow"` 确认按钮及 `"System Settings"` 隐私面板控件）。

#### 阶段 4：全量键盘监控、屏幕录制与跨应用凭据窃取

* **行为序列与强迫交互**：
  1. 借助 `kTCCServiceListenEvent` 捕获全局按键并关联当前前台应用名称（如 `Safari`、`Chrome` 登录页）提取密码、聊天与卡号信息。
  2. 利用 `kTCCServiceScreenCapture`（`CGWindowListCreateImage`、`ScreenCaptureKit` 或系统截屏工具）抓取桌面画面并通过 OCR 还原密码，或直接通过辅助功能刮取已解锁密码管理器（如 `1Password`）及终端窗口内的敏感数据，实现等效物理接触的远程操控。
* **真实诱骗原话 / 界面文案**：本阶段在后台静默监控或借自动化点击执行，无额外诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键权限与 API 组合特征**：macOS 将输入监控、事件注入、屏幕捕获与辅助功能划归四项关联 TCC 服务。其中单点辅助功能权限配合 `AXUIElement` 接口与 `System Events` 自动化即可改写其余高敏开关，属于权限放大高危边界；事件注入机制与屏幕捕获 API 则分别用于弹窗自动确认及持续图形监听。
* **可注入宿主与 Entitlements 风险**：若具备 `kTCCServiceListenEvent` 权限的签名二进制同时配置了放宽动态库校验或允许 `DYLD` 环境变量的 Entitlements，外部加载的动态库可直接继承宿主已取得的 TCC 信任状态。
* **防御与审计检测要点**：
  * **TCC 授权库核查**：通过查询用户级与系统级 `TCC.db` 中上述四项服务的 `auth_value` 授权记录，识别异常非信任客户端。
  * **代码签名与运行时告警**：审计获授权应用是否携带动态库注入例外权限；监测短时间内由进程自动唤起 `System Settings` 或向系统授权弹窗坐标投递合成点击的事件流；macOS Sonoma 起系统已在菜单栏提供持续录屏指示器以降低静默录屏隐蔽性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HackTricks — macOS Input Monitoring, Screen Capture & Accessibility TCC Self-Grant Chain](https://hacktricks.wiki/en/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-input-monitoring-screen-capture-accessibility.html)
