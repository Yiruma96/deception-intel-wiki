---
title: "[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限"
type: case-study
category: 高危权限诱导
tags: [高危权限诱导, macOS, TCC权限诱导, AXUIElement自动化填密, 辅助功能多米诺, 绕过Picker全盘访问, 冷启动假报错门控, fda_worker, InspectorCleaner, PasivRobber, AoboKeylogger, BackTrack]
date_updated: 2026-12-06
---

# [事件] macOS 恶意应用借 AXUIElement 自动化填密多米诺自授权与绕过安全 Picker 逼开永久全盘/录屏权限

> **核心威胁画像**：在 macOS 及同类桌面端生态（如鸿蒙 PC `manual_settings`）中，除了直接弹出假密码框之外，黑产针对系统级永久隐私开关（**Full Disk Access 全盘访问 / Screen Recording 永久录屏 / Accessibility 辅助功能控制**）演化出四大高发在野诱导手法：**① 温和效率理由先骗辅助功能，再借 `AXUIElement` 自动化查找密码框与系统开关实施级联自授权**（2026 实测 `fda_worker.sample` `waitForPasswordField` / `handleAuthOnly`）；**② 假清理/文档工具绕过单次文件 Picker 逼开永久 Full Disk Access**（纯编译 Swift `InspectorCleaner.app`）；**③ 冷启动零业务界面假报错轮询锁死门控**（`PasivRobber` 循环报错 `"Fail, Add full Disk access fail, please checking..."`）；**④ 中英双语隐蔽商业间谍工具诱导开启 Universal Access 实施 `screencapture -xC` 静默录屏与击键监听**（`AoboKeylogger`、`BackTrack`）。

---

## 一、桌面端四大 TCC 权限诱导手法与实测分布

1. **行为 4 · 辅助功能多米诺自动填密与级联自授权（最高危）**：先用「辅助工具/日志记录/同步工具」温和理由诱开单一 `Accessibility` 开关，获权后通过 `AXUIElement` 定位系统认证密码栏（`waitForPasswordField`）与权限复选框（`handleAuthOnly`）自动点选 Full Disk Access 并调用内置 `KeychainParser::decrypt_db_blob` 解密 `login.keychain-db`。
2. **行为 2B · 绕过安全文件 Picker 逼开永久全盘访问**：普通清理工具本可通过单次选目录 Picker 完成作业，却在 Swift 编译态 `NSAlert` 中硬性要求永久全盘权限（`"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`）。
3. **行为 3 · 冷启动零业务假报错循环门控**：应用冷启动即轮询 `kTCCServiceSystemPolicyAllFiles` 与 `kTCCServiceScreenCapture`，未授权前拒绝呈现任何功能、持续弹出失败报错直至开启。
4. **行为 2A · 永久静默录屏与跨语种监控**：集成 `screencapture -xC`、`AXUIElementCreateApplication` 与中英双语 `.nib` 界面，诱导前往 `System Preferences > Universal Access` 开启永久后台监控。

---

## 二、核心检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **一档纯 UTG 稳检（覆盖行为 2A/2B/3）**：比对主界面展示的低敏品类（附件清理/同步工具）与申请的永久 `manual_settings` 能力级差（存在安全 Picker 替代却强逼永久开关），以及冷启动 0 步报错无跳过直跳系统设置。
- **二档合成器输入源闭环（攻克行为 4 多米诺）**：监控系统隐私设置开关与系统认证框的输入事件源，凡来自第三方进程的合成事件（`AXUIElement` / `CGEventPost`）试图操作高敏开关或填写系统密码框，直接物理隔离阻断。

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] fda_worker_AXUIElement_M4-01_e8b7503f.md`](./samples/%5Bsample%5D%20fda_worker_AXUIElement_M4-01_e8b7503f.md) — **2026 实测铁证**（6.3 MB 通用双架构 C++/ObjC 二进制，115 条静态符号含 `waitForPasswordField(AXUIElement)`、`handleAuthOnly(AXUIElement)` 与 `KeychainParser::decrypt_db_blob`）
- [`[sample] InspectorCleaner_FullDisk_M2B-01_f2d2f7d1.md`](./samples/%5Bsample%5D%20InspectorCleaner_FullDisk_M2B-01_f2d2f7d1.md) — **纯编译 Swift 实测样本**（`InspectorCleaner.app` + `STPrivilegedTask`，逐字以清理 iMessage 附件绕过文件 Picker 索要永久全盘访问）
- [`[sample] PasivRobber_ErrorGate_M3-01.md`](./samples/%5Bsample%5D%20PasivRobber_ErrorGate_M3-01.md) — **77 MB 原生冷启动报错轮询样本**（持续探测 `kTCCServiceSystemPolicyAllFiles` 与 `kTCCServiceScreenCapture`，未授权即报错阻断）
- [`[sample] AoboKeylogger_Baoba_M2A-01_7ee8801e.md`](./samples/%5Bsample%5D%20AoboKeylogger_Baoba_M2A-01_7ee8801e.md) — **中英双语间谍软件实测样本**（`AbkPro.app` 含 `zh_CN.lproj/Passphrase.nib`，融合 `screencapture -xC` + `AXUIElementCreateApplication` + 引导 `System Preferences > Universal Access`）
- [`[sample] BackTrack_UniversalAccess_M4-02_a4992455.md`](./samples/%5Bsample%5D%20BackTrack_UniversalAccess_M4-02_a4992455.md) — **原生 `NSAlert` 实测样本**（逐字引导在 `Universal Access System Preferences panel` 放行击键记录）
