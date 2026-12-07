# [事件] Apple官方Advances in macOS Security（WWDC19 701）：IOHIDCheckAccess与IOHIDRequestAccess输入监控及Apple Events自动化同意弹窗机制

- **追踪批次**：`Hop-158B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple官方WWDC19 Session 701《Advances in macOS Security》明确了IOHIDCheckAccess/IOHIDRequestAccess（kIOHIDRequestTypeListenEvent监听击键、kIOHIDRequestTypePostEvent合成注入）及Apple Events跨应用自动化同意弹窗机制，构成识别macOS键盘记录器与AppleScript跨应用劫持诱权（M1）的底层API指纹。

## 1. 机制与诱骗面综述

依据Apple Developer官方WWDC19 Session 701《Advances in macOS Security》：自macOS Catalina起，任何应用如需监听全局键盘输入（Input Monitoring）或注入合成键鼠事件，均须受TCC显式门控——应用可通过`IOHIDCheckAccess`静默探测状态，并调用`IOHIDRequestAccess`传入`kIOHIDRequestTypeListenEvent`（触发输入监控审批框）或`kIOHIDRequestTypePostEvent`（触发辅助功能/合成控制审批框）；同时，凡一个应用试图借AppleScript或原始Apple Events操控另一应用（如操控Finder、Safari、Terminal或Mail），系统亦强制弹出自动化同意对话框。在野macOS键盘记录器与间谍木马常将上述两类TCC弹窗包装为“快捷键增强”或“自动同步文档”，通过反复调用`IOHIDRequestAccess`或连环拉起Apple Events自动化弹窗迫使用户点选“好/允许”。

## 2. 端侧四阶段交互链

1. 伪装为“输入法增强/全局快捷键/截图贴图工具”的macOS恶意应用启动后，调用`IOHIDCheckAccess(kIOHIDRequestTypeListenEvent)`探测输入监控授权状态 → 2. 若未获授权，程序立即调用`IOHIDRequestAccess`拉起系统输入监控引导，并同步尝试发送Apple Events控制Finder或浏览器触发自动化同意弹窗 → 3. 恶意界面叠加话术“为支持快捷键呼出与自动保存，请在弹窗中点击‘允许’并在输入监控中勾选本应用” → 4. 用户一旦放行，恶意进程即同时具备全局键盘记录（窃取各类登录口令与助记词）与借Apple Events跨应用操控终端/浏览器的高危权限

## 3. 核心要点提炼

> `IOHIDRequestAccess(kIOHIDRequestTypeListenEvent/PostEvent)`与高频跨敏感App（Terminal/Safari/System Events）的Apple Events请求是macOS M1击键窃密与自动化劫持的核心行为锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态符号扫描中重点标记非专业输入/辅具应用导入`IOHIDRequestAccess`与`NSAppleEventsUsageDescription`操控`System Events`/`Terminal`的组合；HSDR需拦截应用首次启动即批量触发输入监控+跨应用Apple Events的连环审批诱导；3B Agent应对要求控制Terminal或浏览器的陌生工具弹窗直接高危阻断。

## 5. 一手验证来源

- [Advances in macOS Security - WWDC19 - Videos - Apple Developer](https://developer.apple.com/videos/play/wwdc2019/701/)
