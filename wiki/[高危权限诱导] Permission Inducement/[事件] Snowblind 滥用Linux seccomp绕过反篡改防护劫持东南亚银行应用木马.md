---
title: "[事件] Snowblind 滥用Linux seccomp绕过反篡改防护劫持东南亚银行应用木马"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2024-06"
region: "东南亚"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [事件] Snowblind 滥用Linux seccomp绕过反篡改防护劫持东南亚银行应用木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024-06 ｜ **主要波及地区**：东南亚 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Snowblind 重打包银行木马团伙

## 一、事件核心摘要

Promon 2024 年 6 月披露全球首例逆向滥用 Linux 内核安全计算模式（`seccomp`）的 Android 银行木马 Snowblind：通过重打包东南亚合法银行应用并在原生层拦截系统调用，彻底绕过强混淆、完整性校验与重打包检测，进而削弱 2FA 与生物识别防护窃取资金。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 重打包合法银行 App 投递：将恶意代码注入目标银行官方 APK 并经社工渠道诱导侧载安装。
- 2. 滥用 `seccomp` 绕过反篡改：利用 Linux `seccomp` 过滤机制拦截安全 SDK 对文件系统与内存的校验系统调用，使其误判应用未被篡改。
- 3. 降级 2FA 与生物识别：在合法银行应用运行期暗中削弱或绕过双因素与生物特征验证。
- 4. 窃取凭据与劫持转账：直接收割登录凭据与 PII，在受害者会话内发起未授权资金划转。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 标志性对抗技术：滥用 Linux `seccomp` 拦截系统调用绕过 RASP/反篡改检测。

## 四、一手权威报告逐字原话

> Snowblind uses the attack vector to easily bypass strong anti-tampering mechanisms like repackage detection even if strong obfuscation and integrity checks are in place.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非官方签名渠道安装的银行同名包，并在系统层监控异常 `seccomp` 过滤规则注入与 SIGSYS 信号劫持。

## 六、一手权威信源

- [Snowblind Android Malware Threat Report - Promon](https://promon.io/app-threat-reports/snowblind)
