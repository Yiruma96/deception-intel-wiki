---
title: "[事件] LeakerLocker潜伏商店高清壁纸与清理加速工具借常规功能骗授隐私权限锁屏敲诈浏览历史案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-07"
hop: "Hop-89A"
ui_self_check: "受害者从Google Play下载四点五高分好评的Booster & Cleaner Pro或高清壁纸应用并批准通话短信与通讯录权限后，主屏幕被全屏红字锁定并展示个人Chrome浏览记录与照片威胁群发通讯录。"
---

# [事件] LeakerLocker潜伏商店高清壁纸与清理加速工具借常规功能骗授隐私权限锁屏敲诈浏览历史案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play下载四点五高分好评的Booster & Cleaner Pro或高清壁纸应用并批准通话短信与通讯录权限后，主屏幕被全屏红字锁定并展示个人Chrome浏览记录与照片威胁群发通讯录。

## 1. 事件摘要与核心载体
McAfee披露潜伏在Google Play应用Wallpapers Blur HD与Booster & Cleaner Pro中的无加密隐私勒索木马LeakerLocker：攻击者刷出4.5星虚假好评并提供表面正常的系统清理加速界面，利用用户对优化工具索取广泛权限习以为常的心理骗取通讯录、通话、短信及Chrome历史读取权，随后调用AdActivity锁死主屏幕，威胁若不付赎金就将机主隐私照与网页浏览记录群发给所有联系人。

## 2. 端侧交互行为链（4 阶段）
1. 在Google Play上架刷满五星好评的高清壁纸与手机清理加速应用吸引下载 → 2. 首屏渲染逼真内存加速界面诱导用户一次性批准通讯录、短信读写与相机存储权限 → 3. 定时触发恶意Activity彻底锁死手机Home主屏并读取本地照片、短信与Chrome历史摘录 → 4. 在锁屏界面直接回显受害者私密信息样本恐吓若不支付信用卡赎金即向全通讯录公开群发

## 3. 权威披露原话与界面诱骗信号
> Carried on Google Play by Wallpapers Blur HD and Booster & Cleaner Pro, LeakerLocker displays typical booster functions so users grant access to calls, SMS, and contacts, then locks the home screen threatening to leak Chrome history and private photos to contacts unless paid.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截壁纸与清理类应用越权读取通讯录短信及浏览器历史并在后台通过AlarmManager拉起不可退出的全屏敲诈锁屏Activity。

## 5. 权威一手信源
- [LeakerLocker: Google Play Mobile Ransomware Extorts Users Over Private Data Without Encryption](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/leakerlocker-mobile-ransomware-acts-without-encryption/)
