---
title: "[事件] 假冒欧盟ETIAS与英国ETA电子旅行许可预申请钓鱼网套取生物身份与卡密案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "欧盟 / 英国"
date: "2026-10"
hop: "Hop-73A"
ui_self_check: "受害者在仿冒欧盟及英国官方版式的高仿电子旅行许可申请网页上，被提前办理免签入境授权与快速审批话术诱导，上传了护照及人脸照片并在支付页输入银行卡密支付百余欧元虚假费用。"
---

# [事件] 假冒欧盟ETIAS与英国ETA电子旅行许可预申请钓鱼网套取生物身份与卡密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒欧盟及英国官方版式的高仿电子旅行许可申请网页上，被提前办理免签入境授权与快速审批话术诱导，上传了护照及人脸照片并在支付页输入银行卡密支付百余欧元虚假费用。

## 1. 事件摘要与核心载体
欧盟边境局Frontex与比利时Safeonweb警示：不法分子批量抢注百余个高仿欧盟ETIAS与英国ETA版式的预申请钓鱼网站，诱导跨境旅客在虚假表单上传护照与人脸照片，并在支付界面输入银行卡密骗取高额虚假审理费。

## 2. 端侧交互行为链（4 阶段）
1. 利用跨境免签新政信息差抢注百余个近似官方名称的钓鱼站并投广告 → 2. 复刻欧盟与英国内政部政务网页版式谎称已开放预申请或加急通道 → 3. 诱导旅客在网页表单上传护照扫描件与人像照片等敏感生物身份数据 → 4. 在结账界面骗取信用卡完整信息并扣取高达百余欧元的虚假费用

## 3. 权威披露原话与界面诱骗信号
> We are aware of several sites that claim to already accept ETIAS applications. Travellers should be very cautious about those websites

## 4. 3B Agent 端侧防御与检测要点
端侧防护引擎需建立跨境电子旅行许可官方门户白名单与政策生效状态库，识别非官方站点采集护照人像及超额收费的表单组合并实时拦截提交。

## 5. 权威一手信源
- [Beware of risks posed by unofficial ETIAS websites - Frontex European Union](https://www.frontex.europa.eu/media-centre/news/news-release/beware-of-risks-posed-by-unofficial-etias-websites-eNZniu)
- [Travelling to the UK? Beware of fake websites for ETA application | Safeonweb](https://safeonweb.be/en/news/travelling-uk-beware-fake-websites-eta-application)
