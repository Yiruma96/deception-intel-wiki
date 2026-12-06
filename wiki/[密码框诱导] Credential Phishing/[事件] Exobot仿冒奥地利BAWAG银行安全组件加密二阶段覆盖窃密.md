---
title: "[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密"
category: 密码框诱导
tags: [密码框诱导, Exobot, BAWAG, 奥地利银行木马, Native解密二阶段]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密

## 1. 事件与攻击范式概述
Exobot 银行木马家族针对德语区银行用户伪装成奥地利 `BAWAG PSK Security` 官方安全认证组件，借 Native 解密 `res/raw` 二阶段载荷配合 20 余个随机混淆组件名逃避静态审查，以极简胁迫语 `"Service must be enabled."` 诱开全窗口读取无障碍服务并覆盖网银凭据页。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_PUXIS_TrojanSignalRaiffeisen_97f855ed|[sample] Android_PUXIS_TrojanSignalRaiffeisen_97f855ed（PUXIS木马化Signal开源包伪装奥地利Raiffeisen银行SmsSecurity：空壳无障碍劫持USSD与伪System弹窗）]]（`sha256:97f855edffd0` · 本地APK与审计目录已落盘）
- [[[sample] Exobot_BAWAGPSKSecurity_b4dadf35]] — 真机 UTG 实测 Exobot 德语区银行木马，冒充奥地利 `BAWAG PSK Security` 安全组件，以空泛命令式口吻 `'Service must be enabled.'` 作无障碍说明，借 Native 层解密 `res/raw` 二阶段载荷并以 20 余个随机字符串组件掩盖真实入口。
