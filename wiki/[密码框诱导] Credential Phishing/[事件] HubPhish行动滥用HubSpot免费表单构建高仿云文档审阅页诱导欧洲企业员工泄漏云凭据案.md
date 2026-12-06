---
title: "[事件] HubPhish行动滥用HubSpot免费表单构建高仿云文档审阅页诱导欧洲企业员工泄漏云凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "欧洲"
date: "2024-12"
hop: "Hop-79B"
ui_self_check: "欧洲制造业企业员工在点击邮件附件进入的HubSpot免费表单窗口中被在微软安全云上查阅文档的按钮话术诱导跳转至仿冒登录页并提交企业云账户密码。"
---

# [事件] HubPhish行动滥用HubSpot免费表单构建高仿云文档审阅页诱导欧洲企业员工泄漏云凭据案

## 0. §四.4 界面诱骗一句话自检
> 欧洲制造业企业员工在点击邮件附件进入的HubSpot免费表单窗口中被在微软安全云上查阅文档的按钮话术诱导跳转至仿冒登录页并提交企业云账户密码。

## 1. 事件摘要与核心载体
攻击者在HubPhish行动中利用HubSpot免费表单构建器创建17个伪装成安全云文档查阅入口的合法托管表单，借高信誉域名绕过邮件网关扫描，将两万名欧洲企业目标重定向至定制化仿冒网页邮箱登录页窃取云凭据。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装电子签名的文档通知引导点击合法HubSpot免费表单链接 → 2. 在表单界面展示前往微软安全云查阅文档的诱导确认按钮 → 3. 二级重定向至包含受害企业名称的定制化仿冒网页邮箱登录页 → 4. 窃取企业云账户凭据并绑定攻击者受控认证设备维持持久化访问

## 3. 权威披露原话与界面诱骗信号
> fake forms created using the HubSpot Free Form Builder service

## 4. 3B Agent 端侧防御与检测要点
深度解析高信誉营销表单平台的二级外跳目标地址与页面视觉语义，结合异常自治系统登录监测与条件访问策略阻断云账户接管。

## 5. 权威一手信源
- [Palo Alto Networks Unit 42 - Effective Phishing Campaign Targeting European Companies](https://unit42.paloaltonetworks.com/european-phishing-campaign/)
- [Check Point Research - Threat Intelligence Report on HubSpot Free Form Builder Abuse](https://research.checkpoint.com/2024/23rd-december-threat-intelligence-report/)
