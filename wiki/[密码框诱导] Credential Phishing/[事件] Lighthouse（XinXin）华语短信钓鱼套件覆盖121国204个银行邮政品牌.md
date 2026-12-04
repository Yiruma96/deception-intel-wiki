---
title: "[事件] Lighthouse（XinXin）华语短信钓鱼套件覆盖121国204个银行邮政品牌"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2025-03 – 2025"
region: "全球 121+ 国家（澳、亚太及欧美）"
target_os: "iOS / Android / 移动浏览器"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] Lighthouse（XinXin）华语短信钓鱼套件覆盖121国204个银行邮政品牌

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2025-03 – 2025 ｜ **主要波及地区**：全球 121+ 国家（澳、亚太及欧美） ｜ **目标端侧**：iOS / Android / 移动浏览器 ｜ **关联组织/家族**：Smishing Triad 联邦（Wang Duo Yu / XinXin Group）

## 一、事件核心摘要

Silent Push 与 Netcraft（2025）披露华语钓鱼套件 `Lighthouse`（与 `XinXin`、`Lucid` 同属 Smishing Triad 联邦）：全周期动用超 90,000 个域名、仿冒 50 国 204 个品牌，仅部分节点 20 天即录得超 100 万次访问（日均 5 万次），并配备 300+ 前台人员实时同步截码套现。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 虚拟化设备集群 RCS/iMessage 群发：批量操控虚拟化苹果/安卓节点向全球手机发送本地化诱饵。
- 2. 地理与 UA 斗篷过滤扫描：非目标地区或 PC 访问被重定向至伪装鞋店/女装店页面逃避封禁。
- 3. 204 品牌本地化表单窃密：展示像素级仿冒的银行、PayPal 或邮政缴费页实时窃取账密与卡号。
- 4. 300 人前台同步截码套现：凭据秒传后台由跨国套现团队实时对接 OTP 完成盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 域名规模：>90,000 个（每 8 天活跃 ~25,000 个）；20 天访问量 >100 万次；仿冒 204 个品牌。

## 四、一手权威报告逐字原话

> Silent Push analysts have acquired Smishing Triad server log data and determined that portions of the group's infrastructure generated over one million page visits within a period of only 20 days, averaging 50,000 per day.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 对具备移动端 UA 强制校验且仿冒银行/邮政表单的短命新域实施高置信拦截。

## 六、一手权威信源

- [Smishing Triad: Chinese eCrime Group Targets 121+ Countries, Intros New Banking Phishing Kit (Lighthouse) - Silent Push](https://www.silentpush.com/blog/smishing-triad/)
- [Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands - Netcraft](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
