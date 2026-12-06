---
title: "[事件] OXLoader假冒品牌版权侵权投诉PDF引导下载篡改OBS Studio组件压缩包侧加载木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-69B"
ui_self_check: "受害者在阅读伪造的未经授权复制品牌知识产权投诉PDF文档界面时，被点击查看侵权证据材料的话术诱导下载压缩包并双击运行捆绑OBS Studio等正版签名的程序，通过DLL劫持解密执行OXLoader加载器。"
---

# [事件] OXLoader假冒品牌版权侵权投诉PDF引导下载篡改OBS Studio组件压缩包侧加载木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在阅读伪造的未经授权复制品牌知识产权投诉PDF文档界面时，被点击查看侵权证据材料的话术诱导下载压缩包并双击运行捆绑OBS Studio等正版签名的程序，通过DLL劫持解密执行OXLoader加载器。

## 1. 事件摘要与核心载体
Malwarebytes披露2026年11月OXLoader战役，攻击者发送附带版权侵权指控PDF的钓鱼邮件，诱导收件人点击下载取证ZIP压缩包并运行内含OBS Studio、Steam或PDF阅读器合法主程序的目录，利用篡改Qt或SDL动态库侧加载解密恶意载荷。

## 2. 端侧交互行为链（4 阶段）
1. 发送声称未经授权复制品牌知识产权的投诉邮件与PDF诱饵文档 → 2. PDF界面提示点击链接下载侵权证据清单ZIP压缩包 → 3. 受害者解压后双击运行捆绑OBS Studio等合法主程序的可执行文件 → 4. 借Qt与SDL动态库DLL劫持在内存解密执行OXLoader投递窃密木马

## 3. 权威披露原话与界面诱骗信号
> a user might receive an email with an attached PDF prompting them to download and run a ZIP file, claiming there had been unauthorized copying of brand intellectual property.

## 4. 3B Agent 端侧防御与检测要点
对邮件PDF外链下载的ZIP归档目录实施白利用（DLL侧加载）检测，核验OBS Studio等签名程序同目录下动态链接库的原始数字签名。

## 5. 权威一手信源
- [OXLoader abuses DLL hijacking to distribute different malware families - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/11/oxloader-abuses-dll-hijacking-to-distribute-different-malware-families)
