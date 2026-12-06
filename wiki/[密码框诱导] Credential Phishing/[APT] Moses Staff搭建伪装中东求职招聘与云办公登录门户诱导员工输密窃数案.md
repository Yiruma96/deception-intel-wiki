---
title: "[APT] Moses Staff搭建伪装中东求职招聘与云办公登录门户诱导员工输密窃数案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "以色列与中东"
date: "2021-11"
hop: "Hop-78B"
ui_self_check: "政企员工在伪装成本土人才招聘网站与企业云办公服务的登录门户界面中，受求职或服务验证话术诱导输入工作账号密码，导致企业内网凭据失窃与敏感档案外泄。"
---

# [APT] Moses Staff搭建伪装中东求职招聘与云办公登录门户诱导员工输密窃数案

## 0. §四.4 界面诱骗一句话自检
> 政企员工在伪装成本土人才招聘网站与企业云办公服务的登录门户界面中，受求职或服务验证话术诱导输入工作账号密码，导致企业内网凭据失窃与敏感档案外泄。

## 1. 事件摘要与核心载体
攻击组织批量注册仿冒本土求职招聘及云办公服务品牌的钓鱼域名，引导目标企业员工在克隆门户输入工作账号密码，进而结合所获凭据渗透内网窃取敏感数据并锁屏。

## 2. 端侧交互行为链（4 阶段）
1. 批量注册仿冒本土人才招聘与企业云办公服务的钓鱼域名 → 2. 投递求职与业务通知引导员工打开克隆单点登录门户 → 3. 诱骗员工在钓鱼表单输入企业域账号与邮箱密码 → 4. 利用窃取凭据横向窃取内网核心数据并投放政治宣言锁屏

## 3. 权威披露原话与界面诱骗信号
> Their naming conventions track closely with CharmingKitten's habitual use of career-themed, service-oriented, or vaguely technical branding, perfect for phishing lures, credential-harvesting portals

## 4. 3B Agent 端侧防御与检测要点
端侧智能体拦截新建招聘主题域名上的克隆企业办公登录表单提交，防止工作凭据跨站复用泄露。

## 5. 权威一手信源
- [Uncovering MosesStaff techniques: Ideology over Money - Check Point Research](https://research.checkpoint.com/2021/mosesstaff-targeting-israeli-companies/)
- [Moses Staff Infrastructure and Phishing Portals - DomainTools Investigations](https://dti.domaintools.com/research/the-apt35-dump-episode-4-leaking-the-backstage-pass-to-an-iranian-intelligence-operation)
