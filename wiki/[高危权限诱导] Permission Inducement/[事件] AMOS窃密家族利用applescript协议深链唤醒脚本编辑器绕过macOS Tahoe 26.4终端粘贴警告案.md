---
title: "[事件] AMOS窃密家族利用applescript协议深链唤醒脚本编辑器绕过macOS Tahoe 26.4终端粘贴警告案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-95B"
ui_self_check: "在升级至引入终端高危粘贴警告的macOS Tahoe 26.4系统上，虚假工具箱或验证网页不再让用户去Terminal粘贴命令，而是点击网页按钮直接通过applescript://深链拉起系统“脚本编辑器”诱导点击运行按钮完成窃密。"
---

# [事件] AMOS窃密家族利用applescript协议深链唤醒脚本编辑器绕过macOS Tahoe 26.4终端粘贴警告案

## 0. §四.4 界面诱骗一句话自检
> 在升级至引入终端高危粘贴警告的macOS Tahoe 26.4系统上，虚假工具箱或验证网页不再让用户去Terminal粘贴命令，而是点击网页按钮直接通过applescript://深链拉起系统“脚本编辑器”诱导点击运行按钮完成窃密。

## 1. 事件摘要与核心载体
Point Wild 2026年Q3 macOS恶意软件趋势报告揭示AMOS（Atomic macOS Stealer）家族针对苹果最新防御机制的即时UI诱骗变招：随着macOS Tahoe 26.4对用户在Terminal终端粘贴外部命令新增显式风险拦截警告，AMOS团伙在假冒“macOS工具箱”、破解软件与Homebrew钓鱼页中改用`applescript://com.apple.scripteditor?action=new&script=...`自定义URI协议——受害者点击网页修复按钮即自动唤醒系统内置Script Editor（脚本编辑器）并预填好恶意脚本，仅需按网页提示点击编辑器顶部的三角形“运行（Run）”图标即可绕过终端粘贴警告，弹出伪密码框窃空钥匙串与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面检测访客运行新版macOS Tahoe系统，放弃易触发粘贴告警的传统Terminal复制指令框 → 2. 诱导用户点击网页“一键修复/验证”按钮触发applescript://协议深链弹窗请求打开脚本编辑器 → 3. 系统原生Script Editor被自动唤醒并在代码窗预填入获取密码与下载载荷的AppleScript脚本 → 4. 网页浮层箭头引导用户点击脚本编辑器工具栏“运行”按钮，零终端警告拉起隐藏密码框洗劫钥匙串与16+钱包

## 3. 权威披露原话与界面诱骗信号
> 2026年Q3 macOS威胁趋势报告披露，占据样本提交榜首的AMOS谱系在假macOS工具箱与Homebrew诱饵中启用Script Editor的applescript://协议链接，诱导用户直接在脚本编辑器点击运行从而绕过macOS Tahoe 26.4新增的终端粘贴警告。

## 4. 3B Agent 端侧防御与检测要点
在浏览器与端侧HSDR + page-tagger层默认拦截网页跨源拉起`applescript://com.apple.scripteditor`注入`do shell script / display dialog with hidden answer`预填代码的URI深链行为。

## 5. 权威一手信源
- [Mac Malware Trend Report Q3 2026: AMOS Script Editor applescript:// Bypass of macOS Tahoe 26.4 Paste Warning](https://www.pointwild.com/threat-intelligence/mac-malware-trend-report/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MSTeamsUpdate_UTF16LE_127Line_Viewport_Pushdown_Script_d9e50d12|macOS MSTeamsUpdate.scpt（2025-11 UTF-16LE 与 127 行空白视口推挤脚本编辑器欺骗实样）]]（`d9e50d12d6ea`，`macOS`，永久落盘验证）
