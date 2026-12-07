---
title: "[事件] Apple官方ExtensibleSingleSignOn（PlatformSSO与通配域名劫持）描述文件载荷规范：企业单点登录劫持与静默注册诱导边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-149B"
ui_self_check: "Apple开发者官方文档ExtensibleSingleSignOn详述Credential/Redirect两种SSO载荷、前导点号通配子域名匹配规则及macOS 13+/14+ PlatformSSO静默注册令牌（RegistrationToken），揭示恶意.mobileconfig劫持企业身份认证重定向的载荷特征。"
---

# [事件] Apple官方ExtensibleSingleSignOn（PlatformSSO与通配域名劫持）描述文件载荷规范：企业单点登录劫持与静默注册诱导边界

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档ExtensibleSingleSignOn详述Credential/Redirect两种SSO载荷、前导点号通配子域名匹配规则及macOS 13+/14+ PlatformSSO静默注册令牌（RegistrationToken），揭示恶意.mobileconfig劫持企业身份认证重定向的载荷特征。

## 1. 事件摘要与核心载体
Apple Developer官方《ExtensibleSingleSignOn》设备管理规范详细定义了macOS与iOS配置扩展单点登录（含macOS 14+ PlatformSSO）的.mobileconfig载荷结构：支持Credential与Redirect两种模式、以“.”开头的通配符主机名可匹配目标域名的全部子域、并支持通过TeamIdentifier绑定特定SSO应用扩展及使用RegistrationToken完成与身份提供商（IdP）的静默注册。若攻击者诱骗企业Mac员工安装伪造的“企业SSO一键配置”恶意描述文件，即可借Redirect型载荷与通配域名规则将员工访问企业云盘/邮箱的认证请求劫持至攻击者控制的恶意IdP或扩展进程。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者针对企业Mac用户发起假IT运维钓鱼，分发伪装为“修复企业单点登录/升级Platform SSO”的恶意.mobileconfig描述文件 → 2. 描述文件内嵌ExtensibleSingleSignOn载荷，利用前导点号通配域名（如.company.com）或Redirect URLs指向攻击者恶意身份验证端点 → 3. 员工在系统设置输入密码批准安装后，后续访问企业SaaS与内网服务的SSO认证请求即被静默重定向至钓鱼端点收割凭证与令牌 → 4. 端侧SG应对非官方MDM下发、手动安装的含ExtensibleSingleSignOn载荷描述文件进行域名归属与TeamIdentifier强校验并阻断

## 3. 权威披露核心信号与界面诱骗机制
> Apple ExtensibleSingleSignOn载荷支持前导点号通配子域匹配与Redirect重定向，恶意手动安装该描述文件可劫持整机企业SSO认证流。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应禁止个人手动安装携带ExtensibleSingleSignOn或PlatformSSO载荷的未受管.mobileconfig文件，仅允许已验证企业MDM通道下发。

## 5. 权威一手信源
- [ExtensibleSingleSignOn | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/extensiblesinglesignon)
