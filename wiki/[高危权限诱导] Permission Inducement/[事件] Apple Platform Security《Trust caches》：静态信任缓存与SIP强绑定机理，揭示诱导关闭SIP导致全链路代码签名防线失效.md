---
title: "[事件] Apple Platform Security《Trust caches》：静态信任缓存与SIP强绑定机理，揭示诱导关闭SIP导致全链路代码签名防线失效"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-147B"
ui_self_check: "Apple官方信任缓存文档阐明安全启动链中的静态Trust Cache记录签名系统卷内全部Mach-O二进制代码目录哈希，且明确依赖SIP保持激活才能强制执行，进一步印证社工诱导关闭SIP对macOS信任根的毁灭性后果。"
---

# [事件] Apple Platform Security《Trust caches》：静态信任缓存与SIP强绑定机理，揭示诱导关闭SIP导致全链路代码签名防线失效

## 0. §四.4 界面诱骗一句话自检
> Apple官方信任缓存文档阐明安全启动链中的静态Trust Cache记录签名系统卷内全部Mach-O二进制代码目录哈希，且明确依赖SIP保持激活才能强制执行，进一步印证社工诱导关闭SIP对macOS信任根的毁灭性后果。

## 1. 事件摘要与核心载体
Apple官方《Trust caches》揭示了macOS安全启动链中极为关键的一环：静态信任缓存（Static Trust Cache）保存了签名系统卷（SSV）内所有合法Mach-O可执行文件的codesign代码目录哈希并经排序供内核高速校验，确保系统核心二进制无法被伪造替换；而文档特别指出，强制执行Trust Cache的前提是系统完整性保护（SIP）必须保持启用状态。这意味着一旦攻击者通过盗版补丁或驱动安装教程成功诱骗受害者在恢复模式关闭SIP，不仅文件写保护失效，连带底层静态信任缓存对未签名/篡改系统二进制的硬性拦截亦同步瓦解。

## 2. 端侧交互行为链（4 阶段）
1. macOS默认安全启动链借静态Trust Cache与SSV在内核层强制核验系统Mach-O代码目录哈希，阻断未签名篡改二进制运行 → 2. 攻击者在盗版工具或外挂说明中隐瞒后果，以“解除系统限制/允许加载补丁”为由诱导用户在recoveryOS关闭SIP → 3. SIP关闭后，静态Trust Cache强制执行机制随之中断，恶意程序得以注入或替换高权限二进制并规避常规完整性核验 → 4. 端侧防线需将SIP与Trust Cache状态联合纳入设备健康基线，一旦发现异常关闭即刻阻断敏感企业与金融访问

## 3. 权威披露核心信号与界面诱骗机制
> Apple静态Trust Cache记录签名系统卷全部Mach-O代码目录哈希且明确依赖SIP启用强制执行，诱导关闭SIP将同步击穿信任缓存防线。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与零信任准入应实时校验SIP与Trust Cache启用状态，对处于关闭态的Mac触发高危安全降级告警并禁止自动登录企业高敏资源。

## 5. 权威一手信源
- [Trust caches - Apple Support](https://support.apple.com/guide/security-pdf/trust-caches-sec7d38fbf97/web)
