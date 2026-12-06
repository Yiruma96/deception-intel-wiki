---
title: "[事件] 假CAPTCHA诱导终端粘贴后台静默挂载DMG磁盘映像并弹出假系统设置密码框投递AMOS复合链路剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与全球"
date: "2026-06"
hop: "Hop-112B"
ui_self_check: "网页弹出伪造人机验证CAPTCHA框要求复制命令粘贴进Mac终端完成核验，命令执行后竟在用户毫无察觉的后台静默下载并挂载.dmg磁盘映像启动AMOS，随即弹出伪造系统设置弹窗直接骗取开机密码。"
---

# [事件] 假CAPTCHA诱导终端粘贴后台静默挂载DMG磁盘映像并弹出假系统设置密码框投递AMOS复合链路剖析案

## 0. §四.4 界面诱骗一句话自检
> 网页弹出伪造人机验证CAPTCHA框要求复制命令粘贴进Mac终端完成核验，命令执行后竟在用户毫无察觉的后台静默下载并挂载.dmg磁盘映像启动AMOS，随即弹出伪造系统设置弹窗直接骗取开机密码。

## 1. 事件摘要与核心载体
USEN GATE 02 安全实验室援引 BleepingComputer（2026 年 6 月披露）详析了一起将“ClickFix 终端粘贴”与“传统 DMG 磁盘映像”深度融合的 macOS 复合攻击链。此前攻击者往往在“诱导下载挂载 DMG”与“诱导终端粘贴脚本”之间二选一；而在该新型变种中，受害者被假冒人机验证（Fake CAPTCHA）或故障修复提示诱导打开 `Terminal` 粘贴执行命令后，脚本并不直接运行明文窃密代码，而是**在后台静默拉取并调用命令行挂载（`hdiutil attach`）恶意 `.dmg` 磁盘映像**，在无需用户手动双击卷宗与对抗图形界面 Gatekeeper 警告的前提下直接拉起映像内的 `Atomic macOS Stealer (AMOS)` 主程序，紧接着弹出高仿系统设置（System Settings）风格的密码输入框骗取登录密码，一次性洗劫浏览器账号与加密资产钱包。

## 2. 端侧交互行为链（4 阶段）
1. **L0 伪造人机验证CAPTCHA诱导打开终端**：网页渲染高仿人机核验框，以“身份确认/修复显示错误”为由指导 Mac 用户打开 Terminal 粘贴运行指令。
2. **L1 终端命令绕过浏览器隔离后台静默挂载DMG**：脚本在后台无声下载恶意 `.dmg` 并通过命令行静默挂载卷宗，省去用户手动挂载与处理图形拦截弹窗的环节。
3. **L2 自动拉起AMOS并弹出假系统设置密码框**：直接执行挂载卷宗内的窃密二进制，随即在桌面弹出伪造“系统设置”密码输入窗要求输入开机密码。
4. **L4 盗取浏览器凭据、加密钱包与BYOD企业越权**：利用密码解锁提取全量浏览器登录态、加密钱包资产并危及企业 BYOD Mac 办公账号。

## 3. 权威披露原话与界面诱骗信号
> 安全通报指出，攻击者将假 CAPTCHA 终端粘贴与后台静默挂载 DMG 磁盘映像相结合，既避开了图形界面下载的 Gatekeeper 拦截，又借助伪造系统设置密码框直接套取开机口令启动 AMOS 窃密。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在端点行为规则中重点标记由 `Terminal`/`zsh` 派生的 `curl` 下载 `.dmg` 后紧接 `hdiutil attach -nobrowse`（静默无界面挂载）并立即执行卷宗内二进制的复合链。
- **page-tagger（页面打标）**：将任何在网页“人机验证”环节要求用户启动 macOS 终端粘贴执行命令的页面直接判定为高置信度窃密陷阱。
- **HSDR + 3B Agent**：针对个人自带办公设备（BYOD Mac）严格管控 `hdiutil` 静默挂载临时目录 `.dmg` 并随后触发密码输入框的行为，第一时间阻断进程并提示向企业安全部门报告。

## 5. 权威一手信源
- [New macOS Fake CAPTCHA ClickFix Attack Silently Mounts DMGs to Push AMOS & Fake System Settings Password Prompt - USEN GATE 02 / BleepingComputer](https://www.gate02.ne.jp/lab/cyber-affairs/fake-captcha-macos-infostealer-20260625/)
