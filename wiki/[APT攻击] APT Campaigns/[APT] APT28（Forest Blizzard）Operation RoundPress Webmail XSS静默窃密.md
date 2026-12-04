---
title: "[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2023–2025"
region: "东欧、欧洲、非洲与南美政府及国防机构"
target_os: "Webmail（Roundcube / Horde / MDaemon / Zimbra）"
actor_type: "APT"
incubation_mechanism: "零点击与1-Click漏洞利用链"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与1-Click漏洞利用链） ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：东欧、欧洲、非洲与南美政府及国防机构 ｜ **目标端侧**：Webmail（Roundcube / Horde / MDaemon / Zimbra） ｜ **关联组织/家族**：APT28 / Forest Blizzard / Sednit（俄 GRU）

## 一、事件核心摘要

ESET 披露俄 GRU 关联组织 APT28 发起的 Operation RoundPress 行动：向使用自建 Webmail（Roundcube、Horde、MDaemon、Zimbra）的政府与国防人员投递新闻/政务主题 HTML 鱼叉邮件，受害者仅需打开阅读正文即触发 XSS 漏洞静默注入 SpyPress 恶意 JS 窃取邮箱与绕过 2FA。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 定制时政鱼叉投递：向自建 Webmail 的高价值政军目标发送新闻或政务主题 HTML 邮件。
- 2. 仅阅读正文无需下载：目标在浏览器 Webmail 中正常打开查看邮件，无需点击附件或外链。
- 3. XSS 注入 SpyPress 脚本：利用 Webmail XSS 漏洞在页面上下文中静默执行 SpyPress JavaScript。
- 4. 窃取凭据与绕过 2FA：窃取邮件正文、联系人与凭据，在 MDaemon 下甚至配置 2FA 绕过规则。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 受影响 Webmail：Roundcube、Horde、MDaemon、Zimbra；JS 载荷家族：SpyPress。

## 四、一手权威报告逐字原话

> In Operation RoundPress, the compromise vector is a spearphishing email leveraging an XSS vulnerability to inject malicious JavaScript code into the victim's webmail page.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 监控 Webmail 域内异常脚本外发邮箱正文、联系人或修改 2FA/转发规则请求。

## 六、一手权威信源

- [Operation RoundPress targeting high-value webmail servers - ESET](https://www.eset.com/blog/en/research/operation-roundpress/)
