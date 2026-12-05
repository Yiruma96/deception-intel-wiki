---
title: "[事件] 全屏假Windows Defender与Apple支持锁屏弹窗致电远控年损21.35亿美元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "美国/全球"
date: "2026-03"
ui_self_check: "受害者在仿 Microsoft/Apple 全屏锁死警告弹窗，被“病毒感染/紧急修复”话术诱导致电并开放远程控制。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 全屏假Windows Defender与Apple支持锁屏弹窗致电远控年损21.35亿美元

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Microsoft/Apple 全屏锁死警告弹窗，被“病毒感染/紧急修复”话术诱导致电并开放远程控制。

## 1. 事件摘要与核心载体
FBI IC3 2025 年报披露全年技术与客服支持诈骗接报 47,794 起、总损失高达 21.35 亿美元，典型入口即恶意广告弹出的全屏锁死安全警报弹窗，恐吓受害者致电假支持热线并安装远控软件。

## 2. 端侧交互行为链（4 阶段）
1. 误触恶意广告跳转恐吓网页 → 2. 浏览器强入全屏显示假病毒警告并锁死退出 → 3. 恐吓拨打屏幕上的假微软/苹果支持电话 → 4. 诱导安装远控工具操控网银转账。

## 3. 权威披露原话与界面诱骗信号
> Tech/Customer Support: 47,794 complaints, $2,134,675,818

## 4. 3B Agent 端侧防御与检测要点
浏览器遇到全屏锁定报警界面直接按 Ctrl+W / 任务管理器关闭，绝不拨打弹窗电话或开放远控。

## 5. 权威一手信源
- [FBI IC3: 2025 Internet Crime Report (PDF)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
