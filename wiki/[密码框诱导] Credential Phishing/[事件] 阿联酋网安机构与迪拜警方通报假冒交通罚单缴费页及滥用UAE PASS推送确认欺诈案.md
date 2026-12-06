---
title: "[事件] 阿联酋网安机构与迪拜警方通报假冒交通罚单缴费页及滥用UAE PASS推送确认欺诈案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "阿联酋"
date: "2026-11"
hop: "Hop-71A"
ui_self_check: "受害者在克隆迪拜警方交通违章缴费门户及手机端UAE PASS国家数字身份推送审批界面中，被逾期不缴罚单将扣车吊销驾照或数字身份即将停用需确认更新的话术施压，填写银行卡密并在应用弹窗中批准攻击者发起的登录请求。"
---

# [事件] 阿联酋网安机构与迪拜警方通报假冒交通罚单缴费页及滥用UAE PASS推送确认欺诈案

## 0. §四.4 界面诱骗一句话自检
> 受害者在克隆迪拜警方交通违章缴费门户及手机端UAE PASS国家数字身份推送审批界面中，被逾期不缴罚单将扣车吊销驾照或数字身份即将停用需确认更新的话术施压，填写银行卡密并在应用弹窗中批准攻击者发起的登录请求。

## 1. 事件摘要与核心载体
阿联酋网安机构与迪拜警方通报政务身份欺诈：攻击者伪造迪拜警方交通罚单网页套取银行卡密，同时配合假公职人员电话发起异地登录请求，诱导居民在手机UAE PASS应用弹窗中点击批准认证进而接管网银与电信账户。

## 2. 端侧交互行为链（4 阶段）
1. 假冒迪拜警方发送未缴交通罚单短信或账户停用通知并配合电话施压 → 2. 受害者进入克隆政务门户填写阿联酋身份证号、手机号及银行卡信息 → 3. 攻击者利用身份信息在后台发起手机银行接管或eSIM换卡认证 → 4. 受害者在UAE PASS收到实时推送弹窗并被话术诱导点击批准授权导致被盗

## 3. 权威披露原话与界面诱骗信号
> Your UAE PASS account will be suspended – click here to reactivate it.

## 4. 3B Agent 端侧防御与检测要点
在UAE PASS收到登录或电子签名推送时必须核实是否为本人主动发起，通话状态下收到数字身份审批弹窗应由端侧安全组件强提示拦截。

## 5. 权威一手信源
- [Gulf News: Dubai Police caution residents against fake calls seeking UAE Pass details](https://gulfnews.com/uae/crime/dubai-police-caution-residents-against-fake-calls-seeking-uae-pass-details-1.500460239)
- [Infosecurity Magazine: Sophisticated Scam Targets UAE Residents with Fake Police Fines](https://www.infosecurity-magazine.com/news/scam-uae-residents-fake-police/)
