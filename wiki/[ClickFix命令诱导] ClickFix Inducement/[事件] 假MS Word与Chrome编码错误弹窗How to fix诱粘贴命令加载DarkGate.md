---
title: "[事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球/300+机构"
date: "2024-10"
ui_self_check: "受害者在假 Word/Chrome 报错弹窗，被“修复显示错误”话术诱导粘贴 PowerShell，致 DarkGate/Latrodectus 感染。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 Word/Chrome 报错弹窗，被“修复显示错误”话术诱导粘贴 PowerShell，致 DarkGate/Latrodectus 感染。

## 1. 事件摘要与核心载体
Proofpoint 披露 ClickFix 早中期波及至少 300 家机构的经典模板：打开 HTML 附件或被黑网页后弹出高仿 Word/Chrome 字符编码错误框，点击 "How to fix" 复制命令至 Run 窗口粘贴执行。

## 2. 端侧交互行为链（4 阶段）
1. 打开 HTML 邮件附件或受损网页 → 2. 弹出高仿 Word/Chrome 编码错误弹窗 → 3. 点击 "How to fix" 复制修复脚本并按提示打开运行框 → 4. 粘贴执行拉取 DarkGate 远控木马。

## 3. 权威披露原话与界面诱骗信号
> Solution / How to fix

## 4. 3B Agent 端侧防御与检测要点
浏览器或文档编码异常绝不需要在系统运行框执行外部脚本，端侧对 `How to fix` 类剪贴板诱骗弹窗进行视觉与文本双识别。

## 5. 权威一手信源
- [Proofpoint: ClickFix Social Engineering Technique Floods Landscape](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] ClickFix_SVG_ChromeAwSnap_2775c1d2]] — 2025-11-13 捕获的 2,153 字节精巧 ClickFix SVG 附件 `Court-Order.svg`，利用 `<svg><foreignObject>` 在浏览器内精准伪造 Google Chrome 经典崩溃页 `Aw, Snap!`，谎称“缺少图形驱动导致法院文件崩溃”，分步教学诱导受害者按 `Windows key + R` 并键入 `cmd` 执行远控载荷。
