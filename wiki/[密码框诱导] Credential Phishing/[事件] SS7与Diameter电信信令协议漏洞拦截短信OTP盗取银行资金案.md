---
title: "[事件] SS7与Diameter电信信令协议漏洞拦截短信OTP盗取银行资金案"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024–2025"
region: "欧美及全球移动通信网络"
target_os: "运营商核心网信令层（SS7 / Diameter）"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] SS7与Diameter电信信令协议漏洞拦截短信OTP盗取银行资金案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：欧美及全球移动通信网络 ｜ **目标端侧**：运营商核心网信令层（SS7 / Diameter） ｜ **关联组织/家族**：滥用 Global Title 租用节点的信令劫持团伙

## 一、事件核心摘要

FCC（DA 24-308，2024-03）与 ENISA《2025 威胁态势报告》持续警示：全球漫游互联协议 SS7 及向下兼容运行的 4G/5G Diameter 缺乏底层强认证，攻击者通过租用或入侵第三方 Global Title 节点伪造漫游位置更新，在受害者手机完全无感知下静默重定向拦截银行短信 OTP。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 获取银行凭据并接入信令网：先经钓鱼或窃密木马拿到网银账密与手机号，再接入租用/被控信令节点。
- 2. 伪造漫游位置更新指令：向归属运营商核心网发送伪造 SS7/Diameter 位置更新劫持短信路由。
- 3. 静默截获银行转账 OTP：发起大额转账触发短信验证码，OTP 直接被重定向至攻击者节点。
- 4. 零感知完成资金盗转：利用截获验证码确认转账，受害者终端全程未收到任何短信。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 监管公告：FCC Public Notice DA 24-308；核心缺陷：Global Title Leasing 信任滥用。

## 四、一手权威报告逐字原话

> Over the last several years, numerous reports have called attention to security vulnerabilities present within SS7 networks and suggest that attackers target SS7 to obtain subscribers' location information. The Diameter protocol provides the same services as SS7 and as a result presents similar vulnerabilities.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 端侧防御启示：推动高价值金融与通讯账户彻底淘汰 SMS OTP，升级为 App 内抗钓鱼 FIDO2/Passkey。

## 六、一手权威信源

- [FCC Public Notice DA 24-308: Diameter and SS7 Security Protocols (PDF)](https://docs.fcc.gov/public/attachments/DA-24-308A1.pdf)
- [ENISA Threat Landscape 2025](https://lagen.nu/guidance/enisa/rapporter/enisa-threat-landscape-2025)
