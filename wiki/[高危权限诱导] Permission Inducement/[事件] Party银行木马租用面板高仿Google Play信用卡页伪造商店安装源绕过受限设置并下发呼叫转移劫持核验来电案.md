---
title: "[事件] Party银行木马租用面板高仿Google Play信用卡页伪造商店安装源绕过受限设置并下发呼叫转移劫持核验来电案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度（波及6家银行与发卡机构）"
date: "2026-11"
hop: "Hop-101A"
ui_self_check: "受害者访问像素级仿冒Google Play的银行信用卡页面实时输入信息并下载安装4.4MB投放器后，木马伪造Play商店安装来源绕过Android 13+受限设置、关闭Play Protect，释放短信窃取模块并静默拨打**21*呼叫转移码截获银行风控核实电话。"
---

# [事件] Party银行木马租用面板高仿Google Play信用卡页伪造商店安装源绕过受限设置并下发呼叫转移劫持核验来电案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问像素级仿冒Google Play的银行信用卡页面实时输入信息并下载安装4.4MB投放器后，木马伪造Play商店安装来源绕过Android 13+受限设置、关闭Play Protect，释放短信窃取模块并静默拨打**21*呼叫转移码截获银行风控核实电话。

## 1. 事件摘要与核心载体
CloudSEK XVigil团队揭露托管50个租户（含34个付费授权）的Android银行木马即服务平台Party Panel：攻击者针对印度6家主要银行与信用卡机构生成高仿『<BANK> CREDIT CARD - Apps on Google Play』网页，不仅将受害者在网页上的每一次按键实时流式回传后台，还诱导下载4.4 MB的Dropper APK；该投放器通过伪造Google Play安装来源绕过Android 13+受限设置拦截并诱导关闭Google Play Protect应用校验，随后释放隐藏短信木马上传全部短信与相册身份证件，并静默执行`**21*<号码>#`无条件呼叫转移指令将银行反欺诈人工核验来电直接转接至诈骗分子。

## 2. 端侧交互行为链（4 阶段）
1. 诱导受害者访问高仿Google Play商店排版的银行信用卡申请或管理网页（页面按键实时回传面板） → 2. 诱导下载安装4.4 MB投放器APK，借伪造商店安装会话绕过Android 13+受限设置并关闭Play Protect扫描 → 3. 释放二阶段隐藏窃密载荷索取短信、存储与电话权限，经Firebase与13个Telegram机器人实时回传OTP及证件照 → 4. 静默下发`**21*<攻击者号码>#`无条件呼叫转移指令，接管发卡行拨出的高危交易人工语音核实电话

## 3. 权威披露原话与界面诱骗信号
> CloudSEK技术报告指出，Party面板分发的银行木马利用高仿Google Play页面实时回传输入并下发4.4 MB投放器，通过伪造商店安装绕过Android 13+受限设置与关闭Play Protect，进而转发银行OTP短信并利用**21*指令劫持核验来电。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger识别非play.google.com域名渲染Google Play安装按钮并绑定实时按键回传脚本的仿冒商店页，结合SG + HSDR阻断侧载Dropper关闭Play Protect及静默发起`**21*`呼叫转移USSD拨号。

## 5. 权威一手信源
- [Inside the Party Panel: How Fraudsters Rent Android Banking Trojans to Target Indian Bank Customers - CloudSEK](https://www.cloudsek.com/blog/inside-party-panel-android-banking-trojan-targeting-indian-banks)
- [Weekly Threat Intelligence Advisory: Trojan-as-a-Service Party Panel Bypasses Play Protect - Tata Communications](https://www.tatacommunications.com/hubfs/library/threat-advisory/documents/threat-intelligence-advisory-1-december-2026.pdf)
