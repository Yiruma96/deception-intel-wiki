---
title: "[事件] 16Shop 全球8语种Apple ID与PayPal消费金融移动端钓鱼商城"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2017–2023（国际执法捣毁，破解版残留）"
region: "全球 43 国（日、美、德、法、英为主，70,000+ 受害者）"
target_os: "iOS / Android / Web"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] 16Shop 全球8语种Apple ID与PayPal消费金融移动端钓鱼商城

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2017–2023（国际执法捣毁，破解版残留） ｜ **主要波及地区**：全球 43 国（日、美、德、法、英为主，70,000+ 受害者） ｜ **目标端侧**：iOS / Android / Web ｜ **关联组织/家族**：16Shop 地下商城（3 名嫌疑人被捕）

## 一、事件核心摘要

Group-IB、Trend Micro 协助国际刑警组织（INTERPOL）捣毁的消费金融 PhaaS 商城 16Shop，累计衍生超 150,000 个钓鱼域名，波及 43 国逾 70,000 名受害者，支持按 IP 地理自动切换 8 种语言仿冒 Apple ID、Amazon、PayPal 与 Cash App。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 账户异常/订单邮件投递：群发附带 PDF 或短链的 Apple ID 锁定或 Amazon 异常订单钓鱼邮件。
- 2. 地理自适应多语种渲染：落地页按访问者 IP 自动切换对应国家语言的高仿移动端登录页。
- 3. 多步表单全量采集：依次诱导输入账号密码、家庭住址等 PII 以及完整信用卡支付资料。
- 4. 静态凭据与支付卡变现：该套件属传统凭据/卡号收集型（非 AiTM 会话劫持），采集数据直接用于盗刷与转卖。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 规模：43 国 70,000+ 受害者、150,000+ 钓鱼域名；定价：$60–$150/套件。

## 四、一手权威报告逐字原话

> The underground shop sold hacking tools that were used to compromise more than 70,000 users in 43 countries.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别非官方域的 Apple ID / Amazon / PayPal 多步账号+信用卡采集流。

## 六、一手权威信源

- [Phishing Store Shutdown (16shop) - Group-IB](https://www.group-ib.com/top-investigations/phishing-store-shutdown/)
- [Revisiting 16shop Phishing Kit - Trend Micro](https://www.trendmicro.com/ja_jp/research/23/i/revisiting-16shop-phishing-kit-trend-interpol-partnership.html)
