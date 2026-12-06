---
title: "[APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-62A"
region: "乌克兰政府机构、企业与财务人员"
date: "2024-10"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马

## 0. §四.4 界面诱骗一句话自检

> 政务与财务人员在冒充乌克兰官方与电信财务催缴的钓鱼邮件引导下，按内附密码文本解压加密RAR并手动双击伪装财务单据的可执行文件，植入Remcos RAT。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：乌克兰政府机构、企业与财务人员 ｜ **时间**：`2024-10`
- **核心摘要**：UAC-0050频繁冒充乌克兰安全局、法院及电信财务部门发送催缴或传票主题钓鱼邮件，借加密RAR压缩包与附带访问密码的文本文件绕过检测，诱骗政务与会计人员手动运行Remcos RAT窃密并盗转资金。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充政务机关或电信账单发送紧急催缴与传票钓鱼邮件 → 2. 受害者下载RAR附件并按内附密码文本解压二层压缩包 → 3. 手动双击伪装财务单据的可执行文件触发感染 → 4. 植入Remcos RAT窃取机密数据并篡改网银转账

## 3. 一手通报与诱骗话术原话

> Adversaries aim to lure victims into opening emails with the demand letter subject and containing a RAR archive attachment.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对邮件附带的加密压缩包解压出的可执行文件实施严格白名单校验，并在财务及政务终端禁用未授权远程控制软件运行。

## 5. 一手核验信源

1. [CERT-UA: UAC-0050 Triad: Cyberespionage, Financial Crimes, and Information-Psychological Operations](https://cert.gov.ua/article/6281009)
2. [SOC Prime (citing CERT-UA): UAC-0050 Group Targets Ukrainian Government Entities Using Remcos](https://socprime.com/blog/remcos-malware-detection-uac-0050-group-targets-ukrainian-government-entities-in-phishing-attacks-using-remote-access-software/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_UKR_Drohobych_Gov_Dokument_SVG_SpearPhish_202508_369da0a0|乌克兰市政定向鱼叉 Dokument_05.25_293493.svg（2025-08 针对德罗霍贝奇市政府 foreignObject 假加载进度条投递实样）]]（`369da0a0122b`，`Web`，永久落盘验证）
- [[samples/[sample] APT_UkraineCHM_2026Oct_LoanContractHelpFile_9a47db5e|[sample] APT_UkraineCHM_2026Oct_LoanContractHelpFile_9a47db5e（2026-10-12 乌克兰定向武器化编译帮助文档Zayava-pro-vyznachennya-obsyagu.chm：442KB ITSF容器伪装借款合同范本诱骗双击）]]（`sha256:9a47db5e7fed` · 本地实样已落盘）
