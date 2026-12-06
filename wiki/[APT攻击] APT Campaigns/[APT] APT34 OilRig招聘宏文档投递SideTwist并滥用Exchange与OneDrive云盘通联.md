---
title: "[APT] APT34 OilRig招聘宏文档投递SideTwist并滥用Exchange与OneDrive云盘通联"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-46A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "中东/政府电信医疗"
date: "2024-04"
tactics: ["Initial Access", "Command and Control"]
tags:
  - "Hop-46A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT34 OilRig招聘宏文档投递SideTwist并滥用Exchange与OneDrive云盘通联

## 1. 事件摘要与核心载体
Check Point 与 ESET 披露伊朗 MOIS 关联组织 APT34（OilRig）长期瞄准中东政府、电信与医疗机构，通过 LinkedIn 与 Word 招聘宏文档投递 SideTwist 后门，并开发多款滥用攻击者可控 Exchange EWS 邮箱与 OneDrive 共享云盘作为 C2 信道的下载器（OilBooster/SC5k）混入正常办公流量。

## 2. 端侧交互行为链（4 阶段）
1. 通过 LinkedIn 或鱼叉邮件投递招聘主题 Word 宏文档或钓鱼脚本 → 2. 诱导启用宏落地 SideTwist 或云服务下载器（OilBooster） → 3. 借助合法 Exchange EWS 邮箱或 OneDrive 共享账号收发指令规避边界防火墙 → 4. 窃取域凭据并分批外传涉密数据。

## 3. 权威披露原话与诱骗信号
> In all cases, the downloaders use a shared (email or cloud storage) OilRig-operated account to exchange messages with the OilRig operators

## 4. 3B Agent 端侧防御与检测要点
默认禁用互联网来源 Office 宏，并在企业网络层限制终端连接非本企业租户的外部 OneDrive 与 Exchange EWS 端点。

## 5. 权威一手信源
- [ESET Research: OilRig Cloud-Service-Powered Downloaders](https://www.welivesecurity.com/en/eset-research/oilrig-persistent-attacks-cloud-service-powered-downloaders/)
- [Check Point Research: APT34 SideTwist Arsenal](https://research.checkpoint.com/2021/irans-apt34-returns-with-an-updated-arsenal/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT34_OilRig_FireEyeVBS_UseDefaultCredentials_ProxyBypass_704360d7|伊朗 OilRig（APT34）侦察落地脚本 fireeye.vbs（UseDefaultCredentials 穿透企业代理 + googleupdate[.]download 实样）]]（`704360d765f6`，`Windows`，永久落盘验证）
