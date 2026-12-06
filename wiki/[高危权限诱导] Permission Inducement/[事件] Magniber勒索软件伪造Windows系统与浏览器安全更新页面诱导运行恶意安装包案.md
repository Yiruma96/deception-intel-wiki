---
title: "[事件] Magniber勒索软件伪造Windows系统与浏览器安全更新页面诱导运行恶意安装包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-79B"
ui_self_check: "个人用户在伪造的系统与浏览器安全提示网页上被关键安全升级补丁话术诱导手动下载并运行恶意安装包导致终端文件被加密勒索。"
---

# [事件] Magniber勒索软件伪造Windows系统与浏览器安全更新页面诱导运行恶意安装包案

## 0. §四.4 界面诱骗一句话自检
> 个人用户在伪造的系统与浏览器安全提示网页上被关键安全升级补丁话术诱导手动下载并运行恶意安装包导致终端文件被加密勒索。

## 1. 事件摘要与核心载体
攻击者通过恶意广告与仿冒域名弹出Windows关键安全更新或浏览器升级警告页面，诱导个人用户下载运行伪装的系统升级安装包或脚本文件，绕过用户账户控制删除卷影副本并加密本地文档勒索赎金。

## 2. 端侧交互行为链（4 阶段）
1. 恶意广告与仿冒站点弹出系统或浏览器紧急更新提示 → 2. 诱导用户点击下载伪装安全补丁的安装包或压缩脚本 → 3. 用户手动双击运行安装程序触发内存加载与提权绕过 → 4. 清除系统备份卷影并批量加密个人文件弹出勒索信

## 3. 权威披露原话与界面诱骗信号
> targeted home users by masquerading as software updates

## 4. 3B Agent 端侧防御与检测要点
结合浏览器网页视觉仿冒更新弹窗识别与未知来源安装包执行拦截机制，阻断非官方更新通道触发的异常提权及卷影删除行为。

## 5. 权威一手信源
- [HP Wolf Security - Magniber Ransomware Targets Users with Fake Software Updates](https://threatresearch.ext.hp.com/magniber-ransomware-switches-to-javascript-targeting-home-users-with-fake-software-updates/)
- [AhnLab ASEC - Magniber Disguised as Normal Windows Installer Being Redistributed](https://asec.ahnlab.com/en/32226/)
