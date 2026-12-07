---
title: "[事件] 欧洲支付委员会（EPC）支付威胁趋势报告归档Android RAT与Vultur屏控木马借远程访问绕过强客户认证（SCA）盗刷链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲"
date: "2024-07"
hop: "Hop-131A"
ui_self_check: "欧洲支付委员会（EPC）官方支付威胁报告指出，以Vultur为代表的Android远程访问木马（RAT）通过诱骗获取屏控与无障碍能力，如同物理接管受害者手机直接穿透银行强客户认证（SCA/2FA）。"
---

# [事件] 欧洲支付委员会（EPC）支付威胁趋势报告归档Android RAT与Vultur屏控木马借远程访问绕过强客户认证（SCA）盗刷链

## 0. §四.4 界面诱骗一句话自检
> 欧洲支付委员会（EPC）官方支付威胁报告指出，以Vultur为代表的Android远程访问木马（RAT）通过诱骗获取屏控与无障碍能力，如同物理接管受害者手机直接穿透银行强客户认证（SCA/2FA）。

## 1. 事件摘要与核心载体
欧洲支付委员会（European Payments Council，EPC）发布《Payments Threats and Fraud Trends Report》（EPC181-23 v1.1），将远程访问木马（RATs）列为威胁欧洲移动支付与网银生态的核心手法：报告结合Vultur等针对数千台Android设备的金融木马实证，指出攻击者一旦诱使受害者安装伪装安全或金融辅助应用并激活远程控屏/无障碍权限，即可获得等同于物理手持设备的无限制操控能力，直接绕过短信OTP与生物特征强客户认证（SCA）发起授权内欺诈转账。

## 2. 端侧交互行为链（4 阶段）
1. 欺诈团伙在欧洲移动支付场景诱导受害者下载伪装反诈验证或银行辅助工具的Android RAT（如Vultur变种） → 2. 分步诱骗用户开启无障碍服务与屏幕共享/录屏权限 → 3. 攻击者远程接管受害者设备获得等同物理接触的实时交互控制权 → 4. 在受害者本机已通过生物/SCA强认证的网银会话中直接发起静默转账完成盗刷

## 3. 权威披露核心信号与界面诱骗机制
> 欧洲支付委员会（EPC）报告警示Android RAT与Vultur类屏控木马使攻击者获得等同物理操作设备的权限，直接穿透强客户认证（SCA）完成盗刷。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与金融App应将非用户主动发起的屏幕共享、远程VNC控制与活跃无障碍服务纳入支付前强风控拦截条件，高风险态直接阻断转账提交。

## 5. 权威一手信源
- [Payments Threats and Fraud Trends Report (EPC181-23 v1.1) - European Payments Council](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-07/EPC181-23%20v1.1%202023%20Payments%20Threats%20and%20Fraud%20Trends%20Report.pdf)
