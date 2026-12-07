# HackTricks macOS 辅助功能 PostEvent 模拟点击 TCC 允许与全隐私自授权链

- **追踪批次**：`Hop 212B`（v8.3.0）
- **涉及地区**：全球（macOS 桌面终端）
- **披露/更新时间**：2026-01-01
- **所属子类**：`M1（Accessibility + PostEvent 模拟点击 TCC 弹窗 + osascript 自勾选完全磁盘访问）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

HackTricks macOS 安全机制专题系统拆解了 macOS 端最危险的三联高危隐私权限组合——辅助功能（Accessibility）、输入监控（Input Monitoring）与屏幕录制（Screen Capture），重点揭示了“单点辅助功能权限 → 链式自授全部 TCC 权限”的放大机制：一旦恶意程序通过伪造工具引导骗取了辅助功能（或 `PostEvent` 合成输入）权限，即可主动触发自身所需的其他 TCC 弹窗并注入鼠标点击自动按下“允许”，或通过 `osascript` 操控 `System Events` 自动打开“系统设置 → 隐私与安全性”依次勾选摄像头、麦克风、屏幕录制与完全磁盘访问。

## 2. 端侧四阶段交互链

1. 【阶段1·单点诱导获取辅助功能权限】恶意软件伪装为窗口管理工具、快捷键助手或效率插件，仅以温和话术集中诱导受害者在“隐私与安全性 → 辅助功能”中为其打开单一开关。
2. 【阶段2·获取合成事件注入与 UI 树操控能力】获批辅助功能权限后，恶意进程同时掌握全局键盘监听、界面元素读取以及合成点击（`CGEvent`/`PostEvent`）与 `System Events` 自动化操控能力。
3. 【阶段3·自动点击 TCC 弹窗或操控系统设置自勾选】恶意程序主动触发摄像头、麦克风、屏幕录制等 TCC 权限请求弹窗，随即通过合成鼠标点击直接命中“允许”按钮；或拉起“系统设置”并借 `osascript` 自动导航勾选完全磁盘访问。
4. 【阶段4·全维度静默监控与凭据收割】由单一辅助功能权限滚雪球式扩展为全盘文件读取、持续录屏、全键盘密码记录与完整图形界面远程控制。

## 3. 核心要点提炼

- 阐明了 macOS 权限诱导的核心放大定律：在端侧防护视角下，**辅助功能（Accessibility）权限等价于“准完全设备接管”**，一旦失守即可链式自授其余全部 TCC 隐私权限。
- 揭示了 `PostEvent` 合成点击自动确认 TCC 弹窗与 `osascript` 驱动 `System Events` 操作 `System Settings` 两条高危自动化自提权路径。
- 要求端侧检测对“获取辅助功能权限后的首个 60 秒内是否出现拉起系统设置或合成点击 TCC 弹窗”建立强规则拦截。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：对非知名厂商签名的工具类应用申请辅助功能（Accessibility）或输入监控权限建立严格白名单审计；通过 MDM 禁止普通用户随意为未公证程序授予辅助功能权限。
- **HSDR（端侧运行时行为审计）**：基于 ESF 与窗口事件审计监测合成输入事件（`CGEventPost` / `PostEvent`）落点位于系统 TCC 授权弹窗或 `System Settings` 隐私开关区域，以及 `osascript` 操控 `System Events` 修改隐私面板的行为。
- **page-tagger（界面与话术语义识别）**：对伪装为窗口分屏、快捷键增强、自动连点工具并给出图文步骤强诱开启“系统设置 → 隐私与安全性 → 辅助功能”的引导页进行高危标注。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在用户准备为陌生应用开启 macOS 辅助功能前，用直白语言警示“该权限可模拟您的鼠标点击并接管所有隐私开关”，并在检测到自动化操控系统设置时立即阻断。

## 5. 一手验证来源

- [HackTricks — macOS Input Monitoring, Screen Capture & Accessibility TCC Self-Grant Chain](https://hacktricks.wiki/en/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-input-monitoring-screen-capture-accessibility.html)（收录日期：2026-12-08）
