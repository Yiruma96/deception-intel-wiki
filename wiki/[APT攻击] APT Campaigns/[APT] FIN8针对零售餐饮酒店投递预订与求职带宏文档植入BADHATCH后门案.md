---
title: "[APT] FIN8针对零售餐饮酒店投递预订与求职带宏文档植入BADHATCH后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "北美及欧洲"
date: "2021-05"
hop: "Hop-80B"
ui_self_check: "受害者在门店办公邮箱与Word文档界面中，被伪装客户餐饮预订、税务核查或求职简历的话术诱导，打开文档并点击启用宏按钮，触发无文件脚本执行并植入窃取支付卡数据的后门。"
---

# [APT] FIN8针对零售餐饮酒店投递预订与求职带宏文档植入BADHATCH后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者在门店办公邮箱与Word文档界面中，被伪装客户餐饮预订、税务核查或求职简历的话术诱导，打开文档并点击启用宏按钮，触发无文件脚本执行并植入窃取支付卡数据的后门。

## 1. 事件摘要与核心载体
FIN8针对酒店餐饮零售业发送伪装客户预订、税务核查或简历的带宏Word文档，诱导门店经理点击启用宏，无文件植入BADHATCH后门窃取支付卡数据。

## 2. 端侧交互行为链（4 阶段）
1. 定向发送贴合门店业务的预订或求职主题带宏Word附件 → 2. 门店经理打开文档并按界面提示点击启用宏按钮 → 3. 宏代码拉取加密脚本并在内存中执行无文件加载 → 4. 植入BADHATCH后门横向控制收银系统窃取银行卡数据

## 3. 权威披露原话与界面诱骗信号
> based on previous attacks by this group, it is understood that FIN8 most likely used social engineering techniques and spear-phishing campaigns for the initial compromise

## 4. 3B Agent 端侧防御与检测要点
隔离门店办公网与收银终端网络，并在端侧阻断外部办公文档宏调起命令行及内存脚本注入行为。

## 5. 权威一手信源
- [Fin8 Group is Back in Business with Improved BADHATCH Kit - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/fin8-group-is-back-in-business-with-improved-badhatch-kit)
- [Deep Dive Into A FIN8 Attack – A forensic investigation - Bitdefender](https://www.bitdefender.com/en-au/blog/businessinsights/deep-dive-into-a-fin8-attack-a-forensic-investigation)
