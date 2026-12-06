---
title: "[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58A"
region: "巴西"
date: "2019-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成内存清理与安全优化工具的应用界面中，被诱导开启无障碍等高危权限，导致后续操作巴西网银时的账号密码与银行卡信息被录屏和击键窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：巴西 ｜ **时间**：`2019-04`
- **核心摘要**：BasBanke借社交广告推广伪装成清理优化工具的恶意应用，诱骗巴西用户安装并诱导开启无障碍等高危权限，通过录屏、击键记录与覆盖窃取网银账密及银行卡数据。

## 2. 端侧用户诱导行为链（四步法）

1. 通过Facebook广告与WhatsApp推广伪装成清理工具或二维码扫描器的应用 → 2. 引导用户从商店或外部链接安装并呈现虚假安全优化界面 → 3. 诱骗授予高危辅助与拦截权限以监控目标金融应用 → 4. 利用击键记录、录屏与短信拦截窃取网银凭据及银行卡信息

## 3. 一手通报与诱骗话术原话

> BasBanke is a new Android malware family targeting Brazilian users. It is a banking Trojan built to steal financial data such as credentials and credit/debit card numbers, but not limited to this functionality.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

警惕社交媒体广告推销的所谓手机清理或安全加速工具，端侧应对工具类应用越权申请无障碍、录屏与短信权限发出强拦截提示。

## 5. 一手核验信源

1. [BasBanke: Trend-setting Brazilian banking Trojan - Kaspersky Securelist](https://securelist.com/basbanke-trend-setting-brazilian-banking-trojan/90365/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] BasBanke_igr.manobom.inla_0821c5c2.md`](./samples/%5Bsample%5D%20BasBanke_igr.manobom.inla_0821c5c2.md) — 全明文 B4A 源码 + 真机 UTG 双证（`canRetrieveWindowContent=False` 仍借窗口监听+悬浮窗窃巴西网银 + TTS 语音播报 + 伪 `Google Informa:` Toast + 1 秒重跳 + 假「省电 32%」遮罩）
- [BasBanke (`coy.newring.fcb` / `0e983d5c`) — 伪Facebook访客查看器+假Google Informa Toast与1秒Timer拒权循环实测逆向](samples/[sample]%20BasBanke_FacebookVisitor_coy.newring.fcb_0e983d5c.md)
- [BasBanke (`camilo.whienal.coyzim` / `4ed7fdf5`) — 假Outback餐券折扣+TTS语音播报与Google Informa Toast循环诱开无障碍实测逆向](samples/[sample]%20BasBanke_OutbackTicket_camilo.whienal_4ed7fdf5.md)
