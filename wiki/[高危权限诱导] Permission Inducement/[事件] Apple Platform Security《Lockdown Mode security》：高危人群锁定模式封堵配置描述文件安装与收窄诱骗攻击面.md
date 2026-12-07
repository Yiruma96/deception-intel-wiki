---
title: "[事件] Apple Platform Security《Lockdown Mode security》：高危人群锁定模式封堵配置描述文件安装与收窄诱骗攻击面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-05"
hop: "Hop-143B"
ui_self_check: "Apple官方锁定模式安全文档阐明面向高价值目标启用Lockdown Mode后，系统主动大幅收缩网页、消息与系统服务攻击面并阻断新配置描述文件安装，为对抗高阶间谍软件与恶意描述文件诱导提供极限基线。"
---

# [事件] Apple Platform Security《Lockdown Mode security》：高危人群锁定模式封堵配置描述文件安装与收窄诱骗攻击面

## 0. §四.4 界面诱骗一句话自检
> Apple官方锁定模式安全文档阐明面向高价值目标启用Lockdown Mode后，系统主动大幅收缩网页、消息与系统服务攻击面并阻断新配置描述文件安装，为对抗高阶间谍软件与恶意描述文件诱导提供极限基线。

## 1. 事件摘要与核心载体
Apple官方《Lockdown Mode security for Apple devices》定义了针对雇佣兵间谍软件等极高阶威胁的极限端侧防护模式：开启Lockdown Mode后，系统主动改变多项应用、网页与系统功能行为以极限压减可利用攻击面，包括限制复杂Web技术（如JIT编译）、拦截陌生来电/FaceTime与消息附件预览，并禁止在锁定模式激活期间安装新的配置描述文件或注册新MDM服务。该官方基线为端侧安全检测体系提供了面向高敏人群的防御对照——任何话术若试图诱导用户“为解决兼容性先关闭锁定模式（Lockdown Mode）再安装配置/软件”，即构成极高置信度的定向攻击预警。

## 2. 端侧交互行为链（4 阶段）
1. 高价值目标用户（记者、高管、安全研究员）已在Mac/iPhone启用Apple Lockdown Mode以抵御定向间谍软件 → 2. 定向攻击者投递的网页漏洞、陌生消息附件或恶意.mobileconfig描述文件遭到Lockdown Mode系统级硬拦截 → 3. 攻击者转而使用社工话术（如假会议软件/假文档查看器报错）诱导目标手动前往系统设置关闭Lockdown Mode并重启设备 → 4. 端侧3B Agent与HSDR应对引导用户关闭Lockdown Mode的图文/对话及随后的高危下载安装行为发出最高级别告警

## 3. 权威披露核心信号与界面诱骗机制
> Apple Lockdown Mode通过收窄网页与消息攻击面并阻断新配置描述文件安装抵御定向间谍软件，任何诱导关闭锁定模式的话术均为极高危信号。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR需将“诱导关闭Lockdown Mode/SIP/Gatekeeper”列为最高优先级社会工程学阻断规则，并结合后续描述文件或DMG落地行为联动溯源。

## 5. 权威一手信源
- [Lockdown Mode security for Apple devices - Apple Support](https://support.apple.com/guide/security/lockdown-mode-security-sec2437264f0/web)
