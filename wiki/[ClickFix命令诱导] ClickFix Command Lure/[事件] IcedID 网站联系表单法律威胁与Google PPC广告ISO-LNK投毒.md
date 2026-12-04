---
title: "[事件] IcedID 网站联系表单法律威胁与Google PPC广告ISO-LNK投毒"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2021–2024"
region: "北美与欧洲企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] IcedID 网站联系表单法律威胁与Google PPC广告ISO-LNK投毒

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：北美与欧洲企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：IcedID（BokBot）运营团伙

## 一、事件核心摘要

微软与趋势科技披露 IcedID 采用两类高隐蔽社工入口：一是在企业官网“Contact Us”表单提交“版权侵权/法律诉讼”恐吓留言附 Google Sites 链接；二是滥用 Google PPC 竞价广告伪造常用软件官网投递 ISO+LNK 载荷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 官网表单/搜索广告精准触达：以“图片侵权即将起诉”触发法务/行政点击，或在 Google 搜索置顶伪造软件下载页。
- 2. 托管于可信云平台：链接指向 Google Sites 或高仿站点，诱导下载含密码保护的 ZIP 或 ISO 镜像。
- 3. ISO 挂载绕过 MOTW：用户双击挂载 ISO 并点击伪装成文档的 `.lnk` 快捷方式执行隐藏 DLL。
- 4. 内存驻留与内网渗透：加载 IcedID 银行木马/加载器，窃取财务凭据并为勒索软件开路。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 入口特征：企业 Contact Form 法律恐吓 + Google PPC 仿冒下载广告 → ISO/LNK。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 对 Google Ads 跳转的新域名软件下载页与 `.iso`/`.lnk` 挂载执行链实施高危拦截。

## 五、一手权威信源

- [Investigating a unique form of email delivery for IcedID malware - Microsoft](https://www.microsoft.com/en-us/security/blog/2021/04/09/investigating-a-unique-form-of-email-delivery-for-icedid-malware/)
- [IcedID Botnet Distributors Abuse Google PPC to Distribute Malware - Trend Micro](https://www.trendmicro.com/en/research/22/l/icedid-botnet-distributors-abuse-google-ppc-to-distribute-malware.html)
