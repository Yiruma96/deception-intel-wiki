# [事件] Trend Micro MDR剖析AMOS窃密木马借破解应用DMG与终端粘贴绕过Gatekeeper行动（2025-09）：窃取钥匙串、VPN配置与Telegram全链路

- **追踪批次**：`Hop-160B`
- **涉及地区**：全球
- **披露/更新时间**：2025-09
- **§0 准入自检**：Trend Micro MDR 2025-09-04实战分析拆解Atomic macOS Stealer（AMOS）双轨社工投放：通过假破解软件.dmg安装包与引导终端复制粘贴命令绕过Gatekeeper，在临时目录下载执行AppleScript文件update窃取钥匙串、浏览器、Telegram聊天、VPN配置、Apple Notes与常见目录文件（M2+M3+M4）。

## 1. 机制与诱骗面综述

依据Trend Micro Research 2025年9月4日发布的《An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps》实战报告：攻击者围绕“免费破解版正版软件”主题构建双轨诱骗——一方面提供伪装为破解应用的恶意`.dmg`安装器，另一方面在下载页点击“Download for MacOS”后弹出终端命令复制粘贴指引以绕过Gatekeeper隔离校验。受害者执行安装脚本后，恶意载荷向临时目录下载名为`update`的AppleScript文件并借`osascript`静默拉起窃密流程，除常规浏览器密码、钥匙串与加密钱包外，还重点打包窃取企业敏感资产（VPN配置文件、Telegram本地会话、Apple Notes备忘录与常用文档目录），并配合高速轮换域名规避静态URL封禁。

## 2. 端侧四阶段交互链

1. 受害者搜索免费破解版macOS商业软件，进入伪装下载页点击“Download for MacOS”下载恶意`.dmg`或见到“终端激活命令”指引 → 2. 受害者在诱导下向macOS Terminal粘贴并执行激活命令（或手动放行假破解DMG），直接绕过Gatekeeper对未签名/未公证软件的拦截 → 3. 安装脚本向临时目录拉取AppleScript载荷`update`并运行，随即弹出仿系统密码框套取开机密码解密钥匙串 → 4. AMOS批量打包浏览器凭据、钥匙串、加密钱包、VPN配置、Telegram会话与Apple Notes并经轮换C2域名外传

## 3. 核心要点提炼

> 假破解软件DMG与“Download for MacOS → 终端粘贴激活命令”双轨并进并定向收割VPN配置与Apple Notes，已使AMOS从个人窃密演变为企业内网二次入侵跳板。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应阻断终端粘贴脚本向`/tmp`等临时目录落地并执行AppleScript（如`update`）进而批量读取钥匙串、VPN配置与Apple Notes的典型AMOS行为链；page-tagger与3B Agent应对任何“破解软件下载页弹出终端复制粘贴命令”的场景实施红色阻断。

## 5. 一手验证来源

- [An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps - Trend Micro](https://www.trendmicro.com/ko_kr/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
