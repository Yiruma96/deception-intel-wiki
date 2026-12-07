---
title: "[事件] OBTS v6 F-Secure披露macOS com.apple.quarantine隔离属性深层路径截断绕过Gatekeeper检查机制"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-10"
hop: "Hop-124B"
ui_self_check: "由于Gatekeeper核心依赖文件扩展属性com.apple.quarantine判定外部下载来源，攻击者构造超深目录层级归档可导致底层路径处理截断丢失隔离属性，使内部恶意载荷脱离Quarantine标记直接绕过Gatekeeper弹窗。"
---

# [事件] OBTS v6 F-Secure披露macOS com.apple.quarantine隔离属性深层路径截断绕过Gatekeeper检查机制

## 0. §四.4 界面诱骗一句话自检
> 由于Gatekeeper核心依赖文件扩展属性com.apple.quarantine判定外部下载来源，攻击者构造超深目录层级归档可导致底层路径处理截断丢失隔离属性，使内部恶意载荷脱离Quarantine标记直接绕过Gatekeeper弹窗。

## 1. 事件摘要与核心载体
F-Secure macOS端点防护研发团队（Rasmus Sten & Arthur Valiev）在Objective by the Sea v6披露macOS扩展属性com.apple.quarantine与Gatekeeper联动边界中的深层路径截断绕过机制：正常情况下浏览器或邮件客户端下载外部文件时会为文件及文件夹打上包含时间戳、来源应用名与Bundle ID的com.apple.quarantine扩展属性，以此激活Gatekeeper签名与公证拦截；研究发现在特定超深路径构造（逼近PATH_MAX边界）下，系统递归打标过程可能在深层末端遗漏com.apple.quarantine属性，进而让攻击者借机剥离或规避隔离标记以无告警穿透Gatekeeper防线。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者精心构造包含超深嵌套目录层级的恶意归档文件并通过网页或邮件投递至macOS终端 → 2. 受害者下载解压时，系统递归写入com.apple.quarantine扩展属性在深层路径边界处发生截断遗漏 → 3. 位于深层末端的恶意载荷因缺失com.apple.quarantine标记而不再触发Gatekeeper强制校验 → 4. 载荷零警告启动并规避依赖隔离属性触发的常规端侧安全审查

## 3. 权威披露核心信号与界面诱骗机制
> 由于Gatekeeper高度依赖com.apple.quarantine扩展属性识别外部来源，超深嵌套路径导致递归打标截断遗漏隔离属性即可令恶意载荷免弹窗绕过Gatekeeper。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR在监控下载目录解压出的深层嵌套路径及执行文件时，应结合父压缩包来源上下文独立补验代码签名与Apple公证状态，不单以com.apple.quarantine存在与否作为唯一判据。

## 5. 权威一手信源
- [macOS Gatekeeper & Quarantine Extended Attributes Bypass Research - OBTS v6 (F-Secure)](https://objectivebythesea.org/v6/talks/OBTS_v6_aRasmus_aValiev.pdf)
