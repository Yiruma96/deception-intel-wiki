---
title: "[事件] 西班牙与欧洲Hijo en Apuros假冒子女换号WhatsApp急要钱诈骗超两百万欧"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "西班牙/欧洲"
date: "2025-04"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 西班牙与欧洲Hijo en Apuros假冒子女换号WhatsApp急要钱诈骗超两百万欧

## 1. 事件摘要与核心载体
西班牙 INCIBE-CERT 与国民警卫队披露，2025 年 4 月在阿利坎特捣毁大型“求助子女（Hijo en Apuros）”呼叫中心窝点（抓获 73 人、涉案超 200 万欧元，马德里曾现单案 140 万欧元）：群发“手机坏了换新号”短信导流 WhatsApp，借亲情施压诱导父母向钱骡户即时汇款。

## 2. 端侧交互行为链（4 阶段）
1. 广撒网群发“妈妈/爸爸我手机坏了这是我的新号”短信引流至 WhatsApp → 2. 借助亲情焦虑阻止语音通话，谎称手机摄像头损坏或身处急事 → 3. 编造急需支付账单、买新手机或应急欠款催促立即即时转账 → 4. 资金入账钱骡账户后数分钟内被拆分转移。

## 3. 权威披露原话与诱骗信号
> 官方未披露直引聊天逐字原话（核心开场剧本为“手机损坏更换新号急需转账”）。

## 4. 3B Agent 端侧防御与检测要点
收到陌生号码自称子女换号急要钱，务必先拨打子女原号码或通过视频/语音核实身份后再谈转账。

## 5. 权威一手信源
- [INCIBE-CERT: Alicante 'Hijo en Apuros' Call Center Dismantled](https://www.incibe.es/incibe-cert/publicaciones/bitacora-de-seguridad/desmantelado-un-call-center-en-alicante-estafa)
- [DigitalPerito (citing Guardia Civil): Hijo en Apuros Analysis](https://digitalperito.es/blog/estafa-hijo-apuros-whatsapp-espana-2026-como-actuar/)
