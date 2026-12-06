---
title: "[事件] 葡萄牙司法警察通报二手交易诱导MB WAY绑定外号与确认扣款盗刷案"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-68A"
region: "葡萄牙"
date: "2022-12"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 葡萄牙司法警察通报二手交易诱导MB WAY绑定外号与确认扣款盗刷案

## 0. §四.4 界面诱骗一句话自检

> 二手卖家在手机端MB WAY应用与银行关联设置界面，被假买家谎称需输入指定安全手机号或点击接受收款请求才能到账的话术诱导绑定攻击者号码或批准扣款及提现码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：葡萄牙 ｜ **时间**：`2022-12`
- **核心摘要**：葡萄牙司法警察与CNCS通报针对二手卖家的MB WAY欺诈，假买家以收款激活为由诱导卖家在手机端将账户关联攻击者手机号、批准索款弹窗或生成提现码盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者紧盯二手交易平台卖家并提出使用本土即时支付MB WAY立即付全款 → 2. 针对不熟悉流程的卖家谎称收款需输入系统指定验证号或确认入账弹窗 → 3. 诱导卖家在MB WAY或网银界面绑定攻击者手机号或点击批准Pedir Dinheiro索款请求 → 4. 攻击者直接接管卖家关联银行账户权限或利用生成的无卡提现码迅速取空资金

## 3. 一手通报与诱骗话术原话

> Com estes procedimentos lograram o acesso a largas centenas de contas bancárias, efetuando movimentos de retirada dos fundos de valor ainda não totalmente apurado.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧在通话状态下检测到用户在支付App内修改绑定手机号、生成ATM无卡取款码或确认反向索款弹窗时，应强制阻断并提示资金转出风险。

## 5. 一手核验信源

1. [MBWay – Detidos quatro suspeitos dos crimes de burla qualificada, burla informática e nas comunicações - Polícia Judiciária](https://www.policiajudiciaria.pt/mbwaydetidosquatrosuspeitos/)
2. [Relatório Riscos e Conflitos 2023 - Centro Nacional de Cibersegurança (CNCS)](https://www.cncs.gov.pt/docs/rel-riscosconflitos2023-obcibercncs.pdf)
