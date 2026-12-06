---
title: "[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "乌克兰 / 北约东翼"
date: "2024-09"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军

## 0. §四.4 界面诱骗一句话自检

> 受害者在邮件附件解压目录或Word文档界面中，被冒充乌克兰安全局与战时动员通知的公文图标及标题诱导，双击恶意LNK/HTA快捷方式或打开远程模板文档触发远控载荷执行。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：乌克兰 / 北约东翼 ｜ **时间**：`2024-09`
- **核心摘要**：Gamaredon向乌克兰政务与军方发送伪装官方通知的压缩包与Word附件，以动员或安全局文件图标诱导双击LNK/HTA或打开远程模板文档，执行脚本部署Pterodo与GammaLoad远控窃密。

## 2. 端侧用户诱导行为链（四步法）

1. 投递冒充乌克兰政军机构紧急公文的钓鱼邮件与压缩包附件 → 2. 受害者解压后见伪装文档图标的LNK/HTA或远程模板Word附件 → 3. 双击打开后调用mshta或远程模板拉取恶意VBScript/PowerShell脚本 → 4. 静默部署Pterodo与GammaLoad后门窃取机密并感染内网文档

## 3. 一手通报与诱骗话术原话

> Security Service of Ukraine official notice attached — please extract and review the document immediately.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在邮件网关与终端阻断来自外部压缩包的LNK/HTA执行及Office外部远程模板加载，并默认显示文件完整扩展名。

## 5. 一手核验信源

1. [ESET: Cyberespionage the Gamaredon way](https://web-assets.esetstatic.com/wls/en/papers/white-papers/cyberespionage-gamaredon-way.pdf)
2. [ESET WeLiveSecurity: Gamaredon group grows its game](https://www.welivesecurity.com/2020/06/11/gamaredon-group-grows-its-game/)
3. [EclecticIQ: Three Cases of Cyber Attacks on the Security Service of Ukraine by Gamaredon](https://blog.eclecticiq.com/three-cases-of-cyber-attacks-on-the-security-service-of-ukraine-and-nato-allies-likely-by-russian-state-sponsored-gamaredon)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Gamaredon_Pterodo_202511_105KB_JunkLoop_RegRead_VBS_18b2956c|俄 FSB 关联 Gamaredon / Pterodo APT 2025-11 105KB 垃圾循环与注册表读取 payload.vbs 实样]]（`18b2956ceea0`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Gamaredon_2025Dec_GamaWiperLoaderVBS_695943de|[sample] APT_Gamaredon_2025Dec_GamaWiperLoaderVBS_695943de（2025-12-19 俄Gamaredon APT GamaWiper-Loader VBS实样：26.2KB定制HTTP请求头校验+碎片拼接多态加载器）]]（`sha256:695943de9ea4` · 本地实样已落盘）
