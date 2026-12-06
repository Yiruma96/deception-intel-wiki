---
title: "[事件] ClickLock Stealer跨33国免漏洞诱导赋予Terminal完全磁盘访问权限一次性洗劫8款浏览器与31款钱包扩展案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球33个国家（超50%受害者位于欧洲）"
date: "2026-07"
hop: "Hop-103B"
ui_self_check: "欧洲及全球33国Mac用户受伪验证页面诱导在Terminal粘贴执行脚本并按提示为Terminal开启完全磁盘访问（Full Disk Access）后，木马无需任何内核漏洞或管理员提权即可横扫8款浏览器、31款加密钱包扩展、7款密码管理器与8款桌面钱包。"
---

# [事件] ClickLock Stealer跨33国免漏洞诱导赋予Terminal完全磁盘访问权限一次性洗劫8款浏览器与31款钱包扩展案

## 0. §四.4 界面诱骗一句话自检
> 欧洲及全球33国Mac用户受伪验证页面诱导在Terminal粘贴执行脚本并按提示为Terminal开启完全磁盘访问（Full Disk Access）后，木马无需任何内核漏洞或管理员提权即可横扫8款浏览器、31款加密钱包扩展、7款密码管理器与8款桌面钱包。

## 1. 事件摘要与核心载体
零售与酒店业信息共享分析中心（RH-ISAC）结合Group-IB遥测通报2026年夏快速席卷33个国家（逾半数受害者集中在欧洲）的`ClickLock Stealer`大规模权限诱导窃密行动：该木马全程不依赖任何操作系统漏洞或root提权，完全依托终端命令诱导配合引导用户向`Terminal.app`或Shell解释器授予macOS **完全磁盘访问（Full Disk Access）** TCC特权；一旦解释器获得FDA通行证，窃密脚本即刻以极广覆盖面一次性洗劫本机**8款主流浏览器**、**31款加密货币钱包浏览器扩展**、**7款密码管理器扩展**、**8款独立桌面钱包客户端**、跨6条公链的区块链地址、macOS Keychain钥匙串及Shell历史命令。

## 2. 端侧交互行为链（4 阶段）
1. 针对欧洲等33国目标投放伪装安全核验页面，诱导Mac用户打开`Terminal.app`执行远程拉取脚本 → 2. 脚本触发或引导用户在系统设置隐私面板向`Terminal.app` / Shell解释器授予完全磁盘访问（Full Disk Access）权限 → 3. 免root特权借FDA权限跨目录直读8款浏览器凭据库、31款Web3钱包扩展、7款密码管理器插件与8款桌面端钱包本地状态 → 4. 同步导出macOS钥匙串、6条区块链资产地址及Shell运维历史记录打包回传攻击者服务器

## 3. 权威披露原话与界面诱骗信号
> RH-ISAC与Group-IB威胁情报通报指出，波及33国的ClickLock Stealer无需提权漏洞，而是诱导异常授予Terminal.app或Shell解释器Full Disk Access（TCC完全磁盘访问）特权，进而搜刮8款浏览器、31款加密钱包扩展、7款密码管理器及8款桌面钱包数据。

## 4. 3B Agent 端侧防御与检测要点
按照RH-ISAC端侧防御建议，在HSDR层基于`ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`实时监控针对`Terminal.app`、`iTerm2`或`zsh/bash`解释器突发的`kTCCServiceSystemPolicyAllFiles`授权变更，并在10秒内阻断其并发遍历数十款浏览器与钱包扩展目录的扫盘行为。

## 5. 权威一手信源
- [New ClickLock Stealer macOS Malware Across 33 Countries & Terminal Full Disk Access TCC Monitoring - RH-ISAC](https://rhisac.org/threat-intelligence/new-clicklock-stealer-macos-malware-spread-via-clickfix-campaign/)
