---
title: "[APT] Callisto假冒国际关系学者投递云盘加密评阅文档跳转高仿登录框窃取密码与MFA案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "欧洲与北美"
date: "2022-08"
hop: "Hop-70A"
ui_self_check: "受害者在云盘文档显示模糊加密提示页及跳转打开的高仿机构工作邮箱与Google账户登录界面，被知名国际关系学者邀约审阅未公开文章的话术诱导输入邮箱密码及动态验证码，致使工作账户失守。"
---

# [APT] Callisto假冒国际关系学者投递云盘加密评阅文档跳转高仿登录框窃取密码与MFA案

## 0. §四.4 界面诱骗一句话自检
> 受害者在云盘文档显示模糊加密提示页及跳转打开的高仿机构工作邮箱与Google账户登录界面，被知名国际关系学者邀约审阅未公开文章的话术诱导输入邮箱密码及动态验证码，致使工作账户失守。

## 1. 事件摘要与核心载体
APT组织Callisto（Seaborgium / TAG-53）冒充知名外交与国际关系专家经多轮邮件建信后发送云盘评阅草稿链接，页面显示预览失败需登录查看提示，诱导智库学者在高仿机构邮箱或Google登录框输入密码与一次性MFA验证码。

## 2. 端侧交互行为链（4 阶段）
1. 伪装知名智库学者通过多轮学术交流建立信任并发送云盘文稿链接 → 2. 终端打开诱饵文档展示模糊画面与预览失败需登录验证提示 → 3. 跳转高仿工作邮箱或Google单点登录框诱导填写密码与动态口令 → 4. 钓鱼后端实时窃取凭据与会话状态并持久监控往来涉外信件

## 3. 权威披露原话与界面诱骗信号
> the victim is presented with what appears to be a failed preview message, enticing the target to click the link to be directed to the credential-stealing infrastructure.

## 4. 3B Agent 端侧防御与检测要点
为涉外智库与政策研究人员配置抗中间人钓鱼的FIDO2安全密钥，端侧浏览器对非官方身份提供商域名的主邮箱密码输入行为弹出阻断告警。

## 5. 权威一手信源
- [Disrupting SEABORGIUM's ongoing phishing operations | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/08/15/disrupting-seaborgiums-ongoing-phishing-operations/)
- [Exposing TAG-53's Credential Harvesting Infrastructure | Recorded Future](https://www.recordedfuture.com/research/exposing-tag-53-credential-harvesting-infrastructure-for-russia-aligned-espionage-operations)
