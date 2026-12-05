---
title: "[APT] TA427滥用宽松DMARC冒充智库学者多轮外事问答建信后诱登假云文档窃密"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "美韩及全球半岛外交政策智库"
date: "2025-02"
ui_self_check: "受害学者在与冒充知名智库同行的攻击者完成多封无害外事政策问答邮件往来放下戒心后，于后续收到的受密码保护假云文档登录或ClickFix验证界面输入邮箱凭据。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] TA427滥用宽松DMARC冒充智库学者多轮外事问答建信后诱登假云文档窃密

## 0. §四.4 界面诱骗一句话自检
> 受害学者在与冒充知名智库同行的攻击者完成多封无害外事政策问答邮件往来放下戒心后，于后续收到的受密码保护假云文档登录或ClickFix验证界面输入邮箱凭据。

## 1. 事件摘要与核心载体
Proofpoint 披露朝鲜关联组织 TA427（Emerald Sleet / Kimsuky）极其耐心的社会工程建信术：滥用知名智库宽松的 DMARC 邮件策略或近似域名冒充资深研究员，围绕核裁军与半岛政策开展长达数周的无害观点征询并用信标摸底，待目标彻底信任后才在回复链中投递伪造云盘密码框或验证页精准收割邮箱访问权。

## 2. 端侧交互行为链（4 阶段）
1. 利用宽松 DMARC 策略或同形域名冒充知名外交智库专家发送学术咨询信 → 2. 围绕半岛局势开展多轮完全无害无链接的邮件往来建立深度同行信任 → 3. 利用隐蔽图像信标确认目标阅读终端环境后在既有线程附带政策草稿链接 → 4. 诱导学者在高仿云文档审阅登录页输入机构邮箱账密完成窃密。

## 3. 权威披露原话与界面诱骗信号
> Malware or credential harvesting are never directly sent to the targets without an exchange of multiple messages.

## 4. 3B Agent 端侧防御与检测要点
机构邮箱强制部署 `p=reject` DMARC 策略，端侧不因历史邮件往来次数降低外部链接登录框的域名归属与抗钓鱼 Passkey 校验标准。

## 5. 权威一手信源
- [Proofpoint: TA427 Social Engineering and DMARC Abuse](https://www.proofpoint.com/us/blog/threat-insight/social-engineering-dmarc-abuse-ta427s-art-information-gathering)
