---
title: "[事件] 澳新地区零售与电商威胁报告揭示AMOS窃密Mac受害量单月由600台暴增近1.1万台沦为企业云与内网失陷跳板案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚与新西兰（ANZ零售、电商与企业办公终端）"
date: "2026-11"
hop: "Hop-106B"
ui_self_check: "澳大利亚与新西兰大量办公与个人Mac用户在2026年初密集遭遇伪装软件广告与验证弹窗诱导输入开机密码或粘贴命令，短短两个月内当地感染AMOS窃密器的Mac数量从约600台激增逾18倍逼近11,000台，流出的企业Web会话与VPN凭据直接沦为勒索团伙横向打穿零售ERP与POS系统的敲门砖。"
---

# [事件] 澳新地区零售与电商威胁报告揭示AMOS窃密Mac受害量单月由600台暴增近1.1万台沦为企业云与内网失陷跳板案

## 0. §四.4 界面诱骗一句话自检
> 澳大利亚与新西兰大量办公与个人Mac用户在2026年初密集遭遇伪装软件广告与验证弹窗诱导输入开机密码或粘贴命令，短短两个月内当地感染AMOS窃密器的Mac数量从约600台激增逾18倍逼近11,000台，流出的企业Web会话与VPN凭据直接沦为勒索团伙横向打穿零售ERP与POS系统的敲门砖。

## 1. 事件摘要与核心载体
CYFIRMA结合澳大利亚信号局（ASD ACSC）与新西兰国家网络安全中心（NZ NCSC）2026年度网络威胁报告发布的《澳新零售与电商网络威胁态势》披露了一组极具警示意义的区域性macOS端侧诱骗爆发数据：**在2026年1月至2月短短一个月间，澳新地区（ANZ）感染`Atomic macOS Stealer (AMOS)`的受害设备数从约600台断崖式暴增至近11,000台（激增逾18倍）**，地下暗网12个月内出现128条专门兜售澳新企业Stealer日志与已失陷Web访问权的交易帖；应急响应案例库（Triskele Labs）进一步印证，在当地44起重大勒索入侵案中，高达**15起（占比34%）直接利用了从Stealer日志等渠道窃取的合法VPN与企业单点登录凭据**长驱直入瘫痪门店POS与ERP调度系统。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者面向澳大利亚与新西兰高购买力市场集中投放本地化搜索恶意广告与伪验证终端粘贴诱饵 → 2. 短短一个月内诱骗近`11,000`名Mac用户运行`AMOS`载荷并在假系统弹窗交出密码，窃取全量浏览器Cookie、钥匙串与企业VPN凭据 → 3. 将提取出的澳新零售商与IT供应商员工合法会话及VPN登录态在地下频道按专场打包挂牌出售（128条定向情报帖） → 4. 初始访问经纪人（IAB）与`Qilin`、`The Gentlemen`等勒索组织直接使用被盗VPN凭据免漏洞登入企业内网加密核心业务库

## 3. 权威披露原话与界面诱骗信号
> CYFIRMA 2026澳新威胁态势报告披露，澳新地区macOS窃密木马（AMOS）受害终端在2026年1至2月间由约600台激增至近11,000台，地下市场涌现百余条定向售卖当地企业Stealer日志与Web访问权的交易，并直接支撑了超三成利用合法VPN凭据入侵的勒索案件。

## 4. 3B Agent 端侧防御与检测要点
打通个人/BYOD Mac端侧反诱骗与企业网关身份防线：端侧3B Agent阻断`AMOS`密码框与钥匙串批量导出，企业侧对所有来自macOS终端的VPN与云管理后台登录强制绑定FIDO2硬件防钓鱼通行密钥（Passkeys）与设备健康证明（Device Posture Check），废止纯口令/Cookie复用。

## 5. 权威一手信源
- [Australia & New Zealand Cyber Threat Landscape 2026: ANZ macOS AMOS Victims Surge from 600 to Nearly 11,000 Enabling Enterprise VPN Breaches - CYFIRMA](https://www.cyfirma.com/research/australia-new-zealand-retail-and-e-commerce-cyber-threat-landscape-2026/)
