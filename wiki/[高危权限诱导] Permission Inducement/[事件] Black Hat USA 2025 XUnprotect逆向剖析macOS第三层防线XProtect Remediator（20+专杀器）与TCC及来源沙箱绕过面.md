---
title: "[事件] Black Hat USA 2025 XUnprotect逆向剖析macOS第三层防线XProtect Remediator（20+专杀器）与TCC及来源沙箱绕过面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-08"
hop: "Hop-125B"
ui_self_check: "当恶意载荷借供应链或社工绕过Gatekeeper与公证落地执行后，macOS依赖第三层防线XProtect Remediator定期清杀；Black Hat USA 2025逆向揭示其20余款家族扫描器与Provenance Sandbox机制及对应TCC绕过盲区。"
---

# [事件] Black Hat USA 2025 XUnprotect逆向剖析macOS第三层防线XProtect Remediator（20+专杀器）与TCC及来源沙箱绕过面

## 0. §四.4 界面诱骗一句话自检
> 当恶意载荷借供应链或社工绕过Gatekeeper与公证落地执行后，macOS依赖第三层防线XProtect Remediator定期清杀；Black Hat USA 2025逆向揭示其20余款家族扫描器与Provenance Sandbox机制及对应TCC绕过盲区。

## 1. 事件摘要与核心载体
Black Hat USA 2025专题研究《XUnprotect: Reverse Engineering macOS XProtect Remediator》全面逆向了Apple自macOS Monterey起替代MRT的第三层事后清除防线XProtect Remediator（XPR）：该组件每月静默更新1至2次、内置逾20个针对特定恶意家族（如Adload等）的专用扫描器，并依托Provenance Sandbox追溯待清除文件的来源链；研究不仅还原了各扫描器的检测逻辑与清除机制，还披露了攻击者如何针对TCC与Provenance Sandbox设计规避策略，在穿透第一层（App Store/Gatekeeper）与第二层（Notarization/XProtect）后进一步逃逸事后清杀。

## 2. 端侧交互行为链（4 阶段）
1. macOS恶意软件借社工假安装器、ClickFix或供应链绕过第一层与第二层Gatekeeper/公证拦截落地执行 → 2. 系统后台定期调度XProtect Remediator（20+家族专杀扫描器）并经Provenance Sandbox溯源查杀 → 3. 高阶恶意样本利用Provenance Sandbox与TCC交互缺陷隐匿文件来源或规避既有家族静态规则 → 4. 端侧防线需在XPR周期性事后扫描之外补齐实时行为拦截以消除驻留空窗期

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat USA 2025逆向XProtect Remediator 20余款家族扫描器与Provenance Sandbox，揭示高阶macOS恶意样本绕过TCC与来源溯源逃避事后清杀的对抗边界。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需弥补XProtect Remediator事后定时扫描的滞后窗口，对绕过Gatekeeper落地后立即改写文件扩展属性、规避来源追踪并访问敏感TCC目录的进程实施实时阻断。

## 5. 权威一手信源
- [XUnprotect: Reverse Engineering macOS XProtect Remediator - Black Hat USA 2025](https://i.blackhat.com/BH-USA-25/Presentations/USA-25-Koh-XUnprotect-Reverse-Engineering-macOS-XProtect-Remediator-V2.pdf)
