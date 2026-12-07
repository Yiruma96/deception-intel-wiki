---
title: "[事件] NDSS RILDEFENDER在Android无线接口层（RIL）构建内联防线拦截6类短信劫持攻击与11枚当代短信恶意软件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-02"
hop: "Hop-125A"
ui_self_check: "针对安卓恶意软件绕过应用层权限检查或借默认短信权限静默窃取OTP、群发增值扣费短信的威胁，NDSS提出集成于无线接口层（RIL）的RILDEFENDER内联防御，实测覆盖6类短信攻击与11款当代短信木马。"
---

# [事件] NDSS RILDEFENDER在Android无线接口层（RIL）构建内联防线拦截6类短信劫持攻击与11枚当代短信恶意软件案

## 0. §四.4 界面诱骗一句话自检
> 针对安卓恶意软件绕过应用层权限检查或借默认短信权限静默窃取OTP、群发增值扣费短信的威胁，NDSS提出集成于无线接口层（RIL）的RILDEFENDER内联防御，实测覆盖6类短信攻击与11款当代短信木马。

## 1. 事件摘要与核心载体
NDSS Symposium发表Android底层通信安全研究《Thwarting Smartphone SMS Attacks at the Radio Interface Layer》：针对传统应用层短信权限控制易被社工诱授默认短信角色（ROLE_SMS）、隐蔽广播拦截或木马代发短信绕过的局限，提出首个直接集成于Android无线接口层（RIL）的内联防护框架RILDEFENDER；研究团队在3款真机与5个AOSP Android版本上完成实装，并通过19个复现短信攻击场景与11枚当代在野短信恶意软件样本实测，证实其可在底层有效阻断涵盖静默扣费、OTP截获与短信扩散在内的6大类短信攻击。

## 2. 端侧交互行为链（4 阶段）
1. 短信木马与银行木马通过侧载诱骗获取READ_SMS/SEND_SMS或默认短信应用角色（ROLE_SMS） → 2. 尝试在应用层静默拦截银行OTP短信、发送高价增值扣费短信或向通讯录群发钓鱼链接 → 3. 集成于Android无线接口层（RIL）的RILDEFENDER对异常底层短信收发指令实施内联策略审查 → 4. 在应用层权限已被社工突破的极端场景下仍可于RIL底层拦截6类短信滥用行为

## 3. 权威披露核心信号与界面诱骗机制
> RILDEFENDER将短信安全防线下沉至Android无线接口层（RIL），经19个复现攻击与11款当代短信木马实测，可内联抵御6大类短信劫持与盗扣威胁。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR可在通信框架/RIL审计层对非交互触发的后台批量短信外发及高敏OTP短信跨进程外传实施独立于应用层默认短信角色的二次阻断。

## 5. 权威一手信源
- [Thwarting Smartphone SMS Attacks at the Radio Interface Layer - NDSS Symposium](https://www.ndss-symposium.org/ndss-paper/thwarting-smartphone-sms-attacks-at-the-radio-interface-layer/)
