---
title: "[事件] OBTS v3（CrowdStrike）《Finding Waldo in the Apple Unified Log》确立macOS tccd、screensharingd、sudo与假密码框应急溯源谓词基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-139B"
ui_self_check: "CrowdStrike在OBTS v3围绕“未知应用弹出假系统密码框”真实响应场景，给出基于Apple Unified Log精准追踪tccd权限违规、screensharingd远控认证、sudo提权与loginwindow钥匙串解锁的标准谓词清单。"
---

# [事件] OBTS v3（CrowdStrike）《Finding Waldo in the Apple Unified Log》确立macOS tccd、screensharingd、sudo与假密码框应急溯源谓词基线

## 0. §四.4 界面诱骗一句话自检
> CrowdStrike在OBTS v3围绕“未知应用弹出假系统密码框”真实响应场景，给出基于Apple Unified Log精准追踪tccd权限违规、screensharingd远控认证、sudo提权与loginwindow钥匙串解锁的标准谓词清单。

## 1. 事件摘要与核心载体
CrowdStrike应急响应团队在Objective by the Sea v3发表演讲《Finding Waldo in the Apple Unified Log》，以“Mac变慢且未知应用弹窗要求用户输入系统密码”的典型诱骗事件为实战背景，提炼出一套高价值的Apple Unified Log（统一日志）端侧检测与溯源谓词：包括process == "tccd"捕获TCC隐私权限审批与越权访问异常、process == "screensharingd" || "ScreensharingAgent"追踪远程屏幕共享认证、process == "sudo"记录提权命令行、process == "loginwindow" && sender == "Security"捕获keychain.db钥匙串解锁事件，以及com.apple.securityd会话生命周期与kextd加载审计。

## 2. 端侧交互行为链（4 阶段）
1. 未知恶意应用在macOS终端运行并弹出高仿系统密码框诱导受害者输入登录口令 → 2. 载荷随后尝试调用sudo提权、解锁keychain.db钥匙串、访问受TCC保护隐私目录或拉起screensharingd远程控屏 → 3. 端侧响应人员与HSDR依据OBTS v3统一日志谓词精准过滤tccd、sudo、screensharingd与loginwindow/Security事件 → 4. 快速还原从假密码框诱导到提权窃密的完整时间线并阻断失陷扩散

## 3. 权威披露核心信号与界面诱骗机制
> CrowdStrike在OBTS v3针对未知应用假密码框场景给出了覆盖tccd、screensharingd、sudo与loginwindow钥匙串解锁的Apple Unified Log标准溯源谓词。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应内建对tccd权限违规、screensharingd非预期认证、sudo异常提权及loginwindow非交互钥匙串解锁的统一日志实时关联告警。

## 5. 权威一手信源
- [Finding Waldo in the Apple Unified Log - OBTS v3 (CrowdStrike)](https://objectivebythesea.org/v3/talks/OBTS_v3_jMusunuri_eMartin.pdf)
