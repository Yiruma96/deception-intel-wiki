---
title: "[事件] Agent Smith伪装修图与小游戏诱装两千五百万台设备隐藏为Google更新器原位替换WhatsApp案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与南亚及全球"
date: "2019-07"
hop: "Hop-89B"
ui_self_check: "受害者从第三方应用商店下载免费修图工具或小游戏正常使用时，投放器在后台释放伪装成Google Updater的无图标核心模块，静默将手机内已装正版WhatsApp与浏览器原位替换为植入恶意广告SDK的篡改版。"
---

# [事件] Agent Smith伪装修图与小游戏诱装两千五百万台设备隐藏为Google更新器原位替换WhatsApp案

## 0. §四.4 界面诱骗一句话自检
> 受害者从第三方应用商店下载免费修图工具或小游戏正常使用时，投放器在后台释放伪装成Google Updater的无图标核心模块，静默将手机内已装正版WhatsApp与浏览器原位替换为植入恶意广告SDK的篡改版。

## 1. 事件摘要与核心载体
Check Point披露感染全球约2500万台安卓设备的Agent Smith新型本机即时重打包战役：用户从第三方市场（如9Apps）下载伪装成照片美化、色情播放或休闲游戏的诱饵应用后，程序解密释放伪装成Google Updater的核心安装包并隐藏桌面图标，随后扫描本机已装热门应用（如WhatsApp、Opera、Flipkart），利用签名校验与更新机制缺陷在设备端原位将其替换为注入欺诈广告甚至窃密模块的重打包版本。

## 2. 端侧交互行为链（4 阶段）
1. 在第三方热门应用市场投放伪装修图相机与休闲小游戏的诱饵应用吸引海量侧载 → 2. 诱饵应用提供正常前端功能掩护后台静默释放伪装Google Updater名称的无图标核心包 → 3. 提取本机已安装的WhatsApp与主流浏览器APK在设备本地动态注入恶意广告模块并重封包 → 4. 利用安装器校验漏洞静默覆盖更新正版应用使机主每次打开常用软件均触发欺诈变现

## 3. 权威披露原话与界面诱骗信号
> Disguised in photo utilities and games on third-party stores, Agent Smith quietly infected 25 million Android devices, dropping a hidden Google Updater core that automatically replaces installed apps like WhatsApp on-device with malicious versions.

## 4. 3B Agent 端侧防御与检测要点
通过SG严格校验应用覆盖升级前后的V2/V3全文件块数字签名一致性，并由HSDR拦截第三方休闲工具在本地解包重注入其他已安装应用的JIT寄生篡改。

## 5. 权威一手信源
- [Agent Smith: A New Species of Mobile Malware Infecting 25 Million Android Devices](https://research.checkpoint.com/2019/agent-smith-a-new-species-of-mobile-malware/)
