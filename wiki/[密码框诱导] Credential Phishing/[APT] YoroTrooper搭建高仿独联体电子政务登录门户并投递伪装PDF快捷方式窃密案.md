---
title: "[APT] YoroTrooper搭建高仿独联体电子政务登录门户并投递伪装PDF快捷方式窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "独联体（阿塞拜疆 / 塔吉克斯坦 / 吉尔吉斯斯坦）"
date: "2023-10"
hop: "Hop-72B"
ui_self_check: "独联体能源与外事机构人员在仿冒部委与国企网页邮箱的高仿登录框界面被安全核验话术诱导输入账号密码，或在归档窗口双击附带真实公文掩护的LNK快捷方式触发远控脚本。"
---

# [APT] YoroTrooper搭建高仿独联体电子政务登录门户并投递伪装PDF快捷方式窃密案

## 0. §四.4 界面诱骗一句话自检
> 独联体能源与外事机构人员在仿冒部委与国企网页邮箱的高仿登录框界面被安全核验话术诱导输入账号密码，或在归档窗口双击附带真实公文掩护的LNK快捷方式触发远控脚本。

## 1. 事件摘要与核心载体
Cisco Talos披露YoroTrooper针对独联体国家外事、能源及欧盟卫生机构开展双轨诱骗：既搭建复刻部委Webmail的高仿登录门户收割口令，又投递含真实PDF掩护公文与伪装图标LNK快捷方式的压缩包诱导双击植入Python与PowerShell窃密木马。

## 2. 端侧交互行为链（4 阶段）
1. 发送仿冒独联体部委通知的钓鱼邮件附带政务门户链接或公文压缩包 → 2. 终端浏览器呈现高仿政务Webmail登录框或归档展示伪装PDF的LNK文件 → 3. 诱导官员提交邮箱口令或双击快捷方式阅读弹出的真实掩护公文 → 4. 窃取政务账户凭据并在后台静默执行脚本窃取Telegram会话与机密文件

## 3. 权威披露原话与界面诱骗信号
> YoroTrooper regularly sends spearphishing messages to victims that direct to attacker-controlled pages designed to harvest the target's credentials.

## 4. 3B Agent 端侧防御与检测要点
政务机构应推行抗钓鱼硬件密钥认证，端侧智能体实时比对Webmail登录表单真实域名并阻断归档内LNK文件调用脚本解释器。

## 5. 权威一手信源
- [Talos uncovers espionage campaigns targeting CIS countries, embassies and EU health care agency - Cisco Talos](https://blog.talosintelligence.com/yorotrooper-espionage-campaign-cis-turkey-europe/)
- [Kazakhstan-associated YoroTrooper disguises origin of attacks as Azerbaijan - Cisco Talos](https://blog.talosintelligence.com/attributing-yorotrooper/)
