---
title: "[事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-82A"
ui_self_check: "受害者在被深链自动拉起的系统设置隐私与安全性完全磁盘访问权限面板及旁侧分步指引弹窗界面，被开发组件初始化需存储访问权的话术误导，手动解锁并拨动开关授予完全磁盘访问权限。"
---

# [事件] GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案

## 0. §四.4 界面诱骗一句话自检
> 受害者在被深链自动拉起的系统设置隐私与安全性完全磁盘访问权限面板及旁侧分步指引弹窗界面，被开发组件初始化需存储访问权的话术误导，手动解锁并拨动开关授予完全磁盘访问权限。

## 1. 事件摘要与核心载体
GhostClaw与MacSync伪装开发工具弹出分步指引框，调用系统设置深链直达完全磁盘访问面板诱导手动拨动开关，静默窃取浏览器与备忘录数据。

## 2. 端侧交互行为链（4 阶段）
1. 伪装开源开发工具或安装教程诱导用户在终端执行引导脚本 → 2. 弹出仿系统安全偏好设置的分步图文指引框要求授予存储访问权 → 3. 调用系统设置深链协议自动打开隐私面板中的完全磁盘访问权限页 → 4. 待用户手动拨动开关并重开终端后静默打包Safari数据与钥匙串

## 3. 权威披露原话与界面诱骗信号
> If Full Disk Access (FDA) is not already granted, the script presents an additional AppleScript dialog that guides the user through enabling it.

## 4. 3B Agent 端侧防御与检测要点
监控脚本进程调用open拉起系统设置隐私深链并伴随篡改终端启动配置文件等待权限生效的行为序列。

## 5. 权威一手信源
- [GhostClaw/GhostLoader Malware: GitHub Repositories & AI Workflow Attacks - Jamf Threat Labs](https://www.jamf.com/blog/ghostclaw-ghostloader-malware-github-repositories-ai-workflows/)
- [Fake Claude Install Guide Leads to MacSync Stealer and RAT - Huntress](https://www.huntress.com/blog/macsync-stealer-rat-reverse-engineering)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80|[sample] macOS_MacSync_2026Sep_SingleBtnFDADialogLedgerTrojan_40392d80（2026-09-25 MacSync AppleScript实样：单按钮无取消Full Disk Access弹窗强迫+18类浏览器钱包窃密+Ledger/Trezor客户端投毒替换）]]（`sha256:40392d8068a3` · 本地实样已落盘）
