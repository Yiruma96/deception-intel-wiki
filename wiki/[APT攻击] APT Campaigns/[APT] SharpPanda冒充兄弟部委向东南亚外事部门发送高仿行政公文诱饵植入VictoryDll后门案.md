---
title: "[APT] SharpPanda冒充兄弟部委向东南亚外事部门发送高仿行政公文诱饵植入VictoryDll后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "东南亚"
date: "2021-06"
hop: "Hop-72B"
ui_self_check: "东南亚政府与外事部门工作人员在收到仿冒关联部委发件人的公务邮件后，被高度逼真的官方行政公文Word附件吸引并双击打开审阅，触发专属目录远程恶意模板拉取与VictoryDll内存后门加载。"
---

# [APT] SharpPanda冒充兄弟部委向东南亚外事部门发送高仿行政公文诱饵植入VictoryDll后门案

## 0. §四.4 界面诱骗一句话自检
> 东南亚政府与外事部门工作人员在收到仿冒关联部委发件人的公务邮件后，被高度逼真的官方行政公文Word附件吸引并双击打开审阅，触发专属目录远程恶意模板拉取与VictoryDll内存后门加载。

## 1. 事件摘要与核心载体
Check Point披露SharpPanda针对东南亚政府与外事机构开展精细鱼叉钓鱼，冒充兄弟政府部门投递复刻官方版式的Word公文诱饵，公务员双击打开阅读时后台按受害者专属路径拉取远程RTF模板并在工作时段内存加载VictoryDll后门。

## 2. 端侧交互行为链（4 阶段）
1. 伪造东南亚政府关联部委发件人向目标外事公务员投递公务鱼叉邮件 → 2. 诱导工作人员双击打开外观逼真的官方行政公文Word附件审阅 → 3. 后台按专属监控目录向C2服务器拉取远程富文本模板并创建计划任务 → 4. 仅在工作时间段下发多层加密加载器于内存驻留VictoryDll窃密后门

## 3. 权威披露原话与界面诱骗信号
> The attachments to these emails are weaponized copies of legitimate looking official documents and use the remote template technique to pull the next stage from the attacker's server.

## 4. 3B Agent 端侧防御与检测要点
政务邮件网关严格校验政府域防伪记录，端侧阻断Word进程打开公文时向外网拉取远程模板及创建伪装计划任务。

## 5. 权威一手信源
- [SharpPanda: Chinese APT Group Targets Southeast Asian Government With Previously Unknown Backdoor - Check Point Research](https://research.checkpoint.com/2021/chinese-apt-group-targets-southeast-asian-government-with-previously-unknown-backdoor/)
