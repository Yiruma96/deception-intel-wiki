---
title: "[事件] MetaStealer假冒商务甲方发送加密设计需求磁盘映像内藏PDF图标应用诱导企业Mac用户打开窃取钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球企业与设计工作室"
date: "2023-09"
hop: "Hop-91B"
ui_self_check: "商务与设计人员收到自称客户发来的带密码ZIP压缩包，解压挂载名为“广告任务书/保密协议”的DMG映像后看到一枚PDF图标文件，双击并响应密码提示后整机钥匙串、浏览器密码与Telegram会话被打包偷走。"
---

# [事件] MetaStealer假冒商务甲方发送加密设计需求磁盘映像内藏PDF图标应用诱导企业Mac用户打开窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 商务与设计人员收到自称客户发来的带密码ZIP压缩包，解压挂载名为“广告任务书/保密协议”的DMG映像后看到一枚PDF图标文件，双击并响应密码提示后整机钥匙串、浏览器密码与Telegram会话被打包偷走。

## 1. 事件摘要与核心载体
SentinelOne披露专门针对企业与创意行业macOS用户的Go语言混淆窃密家族MetaStealer：攻击者伪装成商务合作甲方主动联系目标，发送加密ZIP包裹的恶意磁盘映像（如Advertising terms of reference.dmg、保密协议合同或伪Adobe AI安装包）；受害者挂载DMG后看到伪装成PDF文档图标的精简.app应用包，一旦双击运行并在弹窗中输入系统密码，混淆Go二进制立即提取macOS Keychain钥匙串、浏览器保存密码、本地商业文档及Telegram数据外传。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者伪装商务客户通过社交或邮件向Mac企业员工发送带解压口令的业务需求书ZIP归档 → 2. 用户输入口令解压并挂载内部冠以项目任务书或保密协议名称的DMG磁盘映像 → 3. 映像内最小化macOS应用包伪装成PDF图标诱骗双击并通过密码弹窗获取访问凭据 → 4. 运行高强度混淆Go窃密体打包窃取macOS钥匙串数据库、已存密码及Telegram商业会话

## 3. 权威披露原话与界面诱骗信号
> Posing as fake clients sending password-protected ZIPs containing disk images like 'Advertising terms of reference (MacOS presentation).dmg', MetaStealer reveals a minimal macOS app bundle disguised as a PDF to lure business users into executing a Go-based Keychain and credential stealer.

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对挂载的DMG卷内缺失真实PDF头、实为.app可执行包却绑定PDF/DOC图标的商业诱饵文件在访达打开前实施强阻断告警。

## 5. 权威一手信源
- [macOS MetaStealer: New Family of Obfuscated Go Infostealers Spread in Targeted Client Lures - SentinelOne](https://www.sentinelone.com/blog/macos-metastealer-new-family-of-obfuscated-go-infostealers-spread-in-targeted-attacks/)
- [MetaStealer Malware Targeting Enterprise macOS Users via Fake Brief DMGs](https://www.helpnetsecurity.com/2023/09/13/macos-malware-enterprise-users/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e|[sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（2025-12-08 商务紧急报告伪装DMG实样Urgent_report_final.dmg：2.83MB借文档命名封装可执行磁盘映像实施办公鱼叉）]]（`sha256:667e278ef52f` · 本地实样已落盘）
