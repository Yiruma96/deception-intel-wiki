# [事件] macOS Sonoma Electron子进程继承用户已授TCC权限（Wojciech）

* **攻击类型**：隐私权限绕过 / TCC 权限继承滥用
* **活跃时间与地区**：2023 年（DEF CON 31、Objective By the Sea 披露）至 2024-01-23（博客与演示工具公开）· 全球 macOS Sonoma 终端
* **涉事软件与样本**：macOS Sonoma TCC 隐私保护框架 · 未禁用调试熔断开关的 Electron 桌面应用（报告演示对象包括 Microsoft Teams、Visual Studio Code；背景提及 GitHub Desktop）· 关键 Electron Fuses 开关（`EnableNodeCliInspectArguments` 等）· 公开自动化演示项目 `electroniz3r`（`https://github.com/r3ggi/electroniz3r`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置合法授权与 App Protection 背景

* **行为序列与强迫交互**：
  1. 受害者在日常使用中已通过系统弹窗点击同意（"OK"），向 Microsoft Teams、Visual Studio Code 等 Electron 应用授予了 TCC 隐私权限。
  2. macOS Ventura 起引入的 App Protection 机制阻止了早期通过直接篡改应用包内 HTML/ASAR 文件冒用 TCC 权限的手法，但 macOS Sonoma 中由用户手动授予的 TCC 权限仍会被目标应用派生的子进程继承（与私有 Entitlement 授权不继承的行为不同）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：macOS Ventura App Protection 阻止 Terminal.app 修改 GitHub Desktop.app 应用包内文件的系统提示](../assets/report_screenshots/p1_perm/wojciechregula-blog-64f70fb19d_58d4b837.png)

#### 阶段 2：探测调试熔断开关与激活本地调试接口

* **行为序列与强迫交互**：
  1. 本地低权限攻击者检查目标 Electron 应用的 Fuses 配置，确认 `EnableNodeCliInspectArguments` 是否处于开启状态（若已关闭，旧版未加固版本仍可能面临降级或旧式注入风险）。
  2. 在不修改磁盘应用包的前提下，以 `--inspect` 调试标志启动目标 Electron 应用，开放本地 WebSocket DevTools 调试接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免弹窗派生子进程继承 TCC 隐私权限

* **行为序列与强迫交互**：
  1. 攻击者连接本地暴露的 DevTools 调试接口，在合法 Electron 宿主进程上下文中执行 JavaScript 以派生受控子进程。
  2. 派生子进程自动继承宿主应用已获得的用户级 TCC 隐私授权，在不触发任何新增系统隐私弹窗的情况下访问受保护资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Electron Fuses 风险面**：通过 `@electron/fuses` 审计应用构建配置时，若 `EnableNodeCliInspectArguments`（以及 `RunAsNode`、`EnableNodeOptionsEnvironmentVariable`）保持启用，应用在运行时将接受外部调试参数并暴露本地代码执行面。
* **TCC 权限继承差异**：macOS Sonoma 仅阻断私有 TCC Entitlement 向子进程传递，未阻断用户交互授权型 TCC 权限沿父子进程链继承，使高权限办公类 Electron 应用成为免弹窗隐私越权跳板。
* **防御与修复要点**：Electron 应用发布时应通过 Fuses 关闭 `EnableNodeCliInspectArguments`、`RunAsNode` 与 `EnableNodeOptionsEnvironmentVariable`，并开启 `EnableEmbeddedAsarIntegrityValidation`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wojciech Reguła (2024-01-23) — ELECTRONizing macOS Privacy (electroniz3r)](https://wojciechregula.blog/post/electroniz3r)
