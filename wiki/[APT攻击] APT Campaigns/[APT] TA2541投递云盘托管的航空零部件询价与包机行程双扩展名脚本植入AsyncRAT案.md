---
title: "[APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "北美 / 欧洲 / 中东"
date: "2022-02"
hop: "Hop-72B"
ui_self_check: "航空、国防与运输企业业务人员在点击询价邮件内的云端硬盘分享链接进入下载界面后，被伪装成飞机零部件询价单或包机乘客行程表的双扩展名VBS脚本欺骗并双击打开。"
---

# [APT] TA2541投递云盘托管的航空零部件询价与包机行程双扩展名脚本植入AsyncRAT案

## 0. §四.4 界面诱骗一句话自检
> 航空、国防与运输企业业务人员在点击询价邮件内的云端硬盘分享链接进入下载界面后，被伪装成飞机零部件询价单或包机乘客行程表的双扩展名VBS脚本欺骗并双击打开。

## 1. 事件摘要与核心载体
Proofpoint披露长期活跃威胁簇TA2541专攻全球航空、航天、防务与包机运输企业，发送高拟真飞机配件询价或包机业务邮件，利用Google Drive与OneDrive链接诱骗员工下载伪装成PDF单据的双扩展名混淆VBS脚本，双击触发AsyncRAT驻留。

## 2. 端侧交互行为链（4 阶段）
1. 向航空与运输企业发送高度贴合业务的飞机配件询价或包机行程邮件 → 2. 诱导员工点击受信公有云盘链接进入网页界面下载伪装单据文件 → 3. 受害者误认双扩展名VBS文件为业务PDF在本地双击打开 → 4. 脚本调起PowerShell拉取远程混淆载荷写入启动项持久化运行AsyncRAT

## 3. 权威披露原话与界面诱骗信号
> Proofpoint observed this group using Google Drive URLs in emails that lead to an obfuscated Visual Basic Script (VBS) file.

## 4. 3B Agent 端侧防御与检测要点
在企业终端将脚本默认关联剥离宿主执行器，端侧智能体高亮警示来自公有云盘外链的双扩展名伪装业务单据。

## 5. 权威一手信源
- [TA2541: Threats to Aviation, Aerospace, & Travel | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/charting-ta2541s-flight)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202309_TA558_ANIMAL_WSF_PRNGSwapPermutationCipher_35544068|Windows 2023-09 拉美酒旅攻击团伙 TA558 伪随机置换加密脚本 ANIMAL.wsf（4.38 KB 线性同余置换算法 gSp 重排整段恶意 JScript 实样）]]（`2023-09-21` | `Windows` | `355440683f3a`）
