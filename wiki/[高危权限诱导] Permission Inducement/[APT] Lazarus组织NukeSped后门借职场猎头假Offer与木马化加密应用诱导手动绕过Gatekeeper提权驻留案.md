---
title: "[APT] Lazarus组织NukeSped后门借职场猎头假Offer与木马化加密应用诱导手动绕过Gatekeeper提权驻留案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-06"
hop: "Hop-88B"
ui_self_check: "区块链工程师收到职场社交平台高薪远程职位邀约下载面试评估或木马化加密应用，按指引手动绕过Gatekeeper并在终端或弹窗使用sudo授权后后台常驻无窗口osascript与远控进程。"
---

# [APT] Lazarus组织NukeSped后门借职场猎头假Offer与木马化加密应用诱导手动绕过Gatekeeper提权驻留案

## 0. §四.4 界面诱骗一句话自检
> 区块链工程师收到职场社交平台高薪远程职位邀约下载面试评估或木马化加密应用，按指引手动绕过Gatekeeper并在终端或弹窗使用sudo授权后后台常驻无窗口osascript与远控进程。

## 1. 事件摘要与核心载体
Iru等威胁团队汇总朝鲜Lazarus核心macOS后门框架NukeSped（C++与Python编写）的端侧社工投放链：攻击者在职场社交平台发送高薪区块链岗位假Offer或分发木马化加密货币客户端，诱导目标工程师手动绕过macOS Gatekeeper拦截或使用sudo提权从/tmp目录运行评估程序，随后写入LaunchAgents/LaunchDaemons常驻执行远程命令与全盘密钥搜刮。

## 2. 端侧交互行为链（4 阶段）
1. 在职场社交平台假冒猎头向Web3工程师发送高薪岗位测试题或木马化加密应用包 → 2. 以内部构建工具尚未公证为话术诱导求职者手动绕过Gatekeeper拦截并使用sudo提权运行 → 3. 在/tmp目录释放执行C++与Python模块化NukeSped后门并注册LaunchAgents自启动项 → 4. 无关联可见窗口常驻运行osascript与后门进程窃取浏览器钱包、SSH密钥及云端凭据

## 3. 权威披露原话与界面诱骗信号
> Historically distributed via social engineering such as fake job offers on professional networking sites and trojanized cryptocurrency applications, NukeSped relies on users bypassing macOS Gatekeeper or running binaries with sudo to establish persistent LaunchAgent remote access.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR重点审计从社交与邮件渠道落地的未公证二进制文件被手动解除Gatekeeper隔离属性并在/tmp目录触发sudo提权及注册LaunchAgents的高危序列。

## 5. 权威一手信源
- [NukeSped macOS Backdoor Social Engineering and Gatekeeper Bypass Technical Breakdown](https://www.iru.com/threats/nukesped)
