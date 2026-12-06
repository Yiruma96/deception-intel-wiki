---
title: "[APT] UAC-0006投递伪装账单与付款指令压缩包诱导企业会计双击运行SmokeLoader盗转网银案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "乌克兰"
date: "2023-10"
hop: "Hop-76B"
ui_self_check: "企业财务会计在查收伪装商业对账单与付款指令邮件并打开压缩附件界面时，被核对税务发票与合同款项的业务话术诱导，双击伪装成财务文档的脚本与可执行加载器导致网银资金被盗转。"
---

# [APT] UAC-0006投递伪装账单与付款指令压缩包诱导企业会计双击运行SmokeLoader盗转网银案

## 0. §四.4 界面诱骗一句话自检
> 企业财务会计在查收伪装商业对账单与付款指令邮件并打开压缩附件界面时，被核对税务发票与合同款项的业务话术诱导，双击伪装成财务文档的脚本与可执行加载器导致网银资金被盗转。

## 1. 事件摘要与核心载体
乌克兰官方应急机构与安全团队联合披露长期针对企业会计终端的定向钓鱼行动，攻击者利用被劫持邮箱投递账单核对归档包，诱使财务人员双击运行加载器并植入网银远控模块发起非法跨境或对公转账。

## 2. 端侧交互行为链（4 阶段）
1. 利用失陷商业邮箱向企业财务部门精准发送对账单与付款核查邮件 → 2. 诱导会计下载解压内含脚本或伪装电子表格图标的归档包 → 3. 双击打开诱饵文件触发加载器驻留财务专用终端 → 4. 监控客户端网银与电子签名密钥操作并在后台篡改或发起大额盗转

## 3. 权威披露原话与界面诱骗信号
> UAC-0006 uses Smoke Loader to download other malware, and the group uses this additional malware in attempts to steal funds from Ukrainian enterprises.

## 4. 3B Agent 端侧防御与检测要点
端侧行为识别应在财务岗位终端阻断从邮件归档目录直接拉起脚本解释器或未知加载器的执行链，保护网银电子密钥会话。

## 5. 权威一手信源
- [CERT-UA#7740: Масове розсилання електронних листів тематики рахунків та оплат (UAC-0006) - CERT-UA](https://cert.gov.ua/article/6032734)
- [Uncovering SmokeLoader Phishing Campaigns Targeting Ukraine - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/unit-42-scpc-ssscip-uncover-smoke-loader-phishing/)
