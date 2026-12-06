---
title: "[APT] CloudAtlas投递伪装外交学院期刊与政府决议公文诱导双击触发远程模板后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯 / 白俄罗斯 / 中亚及东欧"
date: "2022-12"
hop: "Hop-72B"
ui_self_check: "俄语区政府部委与外交人员在邮件界面看到伪装成外交学院实务期刊或能源立法决议的定制办公文档附件，主动双击打开阅读公文时在后台触发经IP白名单校验的远程恶意RTF模板加载。"
---

# [APT] CloudAtlas投递伪装外交学院期刊与政府决议公文诱导双击触发远程模板后门案

## 0. §四.4 界面诱骗一句话自检
> 俄语区政府部委与外交人员在邮件界面看到伪装成外交学院实务期刊或能源立法决议的定制办公文档附件，主动双击打开阅读公文时在后台触发经IP白名单校验的远程恶意RTF模板加载。

## 1. 事件摘要与核心载体
Check Point与卡巴斯基披露CloudAtlas针对俄白及中亚政务宗教实体，先发探测邮件获取目标出口IP加白，再投递伪装外交期刊或政府决议的Office文档，官员双击审阅时静默拉取远程模板植入PowerShower与VBCloud后门。

## 2. 端侧交互行为链（4 阶段）
1. 先期发送含远程图片探针的邮件采集目标机构出口IP并配置服务器白名单 → 2. 投递伪装外交学院期刊或能源决议公文的定制Office诱饵附件 → 3. 部委人员双击打开阅读正常公文时后台静默向攻击者服务器拉取恶意模板 → 4. 执行混淆脚本部署PowerShower与滥用公有云网盘通信的VBCloud后门

## 3. 权威披露原话与界面诱骗信号
> The email attachment is usually a Microsoft Office document which retrieves a malicious remote template from the attackers' servers.

## 4. 3B Agent 端侧防御与检测要点
政企办公终端应禁用旧版公式组件并利用端侧网络过滤阻断Office进程在打开本地文档瞬间向外部未知服务器拉取远程模板。

## 5. 权威一手信源
- [Cloud Atlas targets entities in Russia and Belarus - Check Point Research](https://research.checkpoint.com/2022/cloud-atlas-targets-entities-in-russia-and-belarus-amid-the-ongoing-war-in-ukraine/)
- [Cloud Atlas using a new backdoor, VBCloud, to steal data | Kaspersky Securelist](https://securelist.com/cloud-atlas-attacks-with-new-backdoor-vbcloud/115103/)
