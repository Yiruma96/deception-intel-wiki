---
title: "[事件] USENIX Security 26研究揭示技术促成虐待中跟踪软件借Android与iOS换机迁移与云备份完整复生持久监控风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-127A"
ui_self_check: "即便受害者更换新手机试图摆脱被植入的Android/iOS跟踪监控软件，现代移动系统默认提供的设备间全量传输与云端自动备份恢复机制往往会将间谍应用配置与共享账号定位权限一并静默迁移至新机复生。"
---

# [事件] USENIX Security 26研究揭示技术促成虐待中跟踪软件借Android与iOS换机迁移与云备份完整复生持久监控风险

## 0. §四.4 界面诱骗一句话自检
> 即便受害者更换新手机试图摆脱被植入的Android/iOS跟踪监控软件，现代移动系统默认提供的设备间全量传输与云端自动备份恢复机制往往会将间谍应用配置与共享账号定位权限一并静默迁移至新机复生。

## 1. 事件摘要与核心载体
USENIX Security 2026预印本论文《Assessing LLM Response Quality in the Context of Technology-Facilitated Abuse》在系统分析技术促成虐待（TFA，涵盖亲密伴侣植入跟踪软件Stalkerware、共享账户定位监控与财务/账号锁死）的真实求助案例时，揭示了一项常被忽视的端侧持久化盲区：现代Android与iOS系统均深度支持设备到设备（Device-to-Device）全量迁移与云备份自动还原，当受害者尝试通过重置或换机摆脱跟踪软件时，不完整的备份恢复指引会导致恶意监控软件或共享账户权限随备份自动复活（研究在真实样本中33次观测到该类恢复盲区）。

## 2. 端侧交互行为链（4 阶段）
1. 施害方借物理接触或共享账号在受害者Android/iOS终端植入跟踪软件并授予位置、录屏与通知监控权限 → 2. 受害者察觉异常后尝试更换新手机或恢复出厂设置以清除监控软件 → 3. 在新机初始化阶段启用系统默认云备份或设备间全量数据迁移功能 → 4. 跟踪软件安装包或绑定监控账号随备份静默还原至新终端，形成跨设备持久化监控复生

## 3. 权威披露核心信号与界面诱骗机制
> USENIX Security 26指出Android/iOS全量换机迁移与云备份还原机制常导致跟踪软件与账户监控权限在新机静默复生，是端侧应急清除的关键盲区。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent在协助用户处置跟踪软件或异常权限感染时，需主动提示核查云备份同步项、设备管理员、共享定位账号及换机迁移清单，阻断跨机复生。

## 5. 权威一手信源
- [Assessing LLM Response Quality in the Context of Technology-Facilitated Abuse - USENIX Security '26](https://www.usenix.org/system/files/conference/usenixsecurity26/sec26_prepub_prakash.pdf)
