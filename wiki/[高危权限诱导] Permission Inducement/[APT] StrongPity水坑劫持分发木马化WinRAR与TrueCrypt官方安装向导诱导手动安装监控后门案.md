---
title: "[APT] StrongPity水坑劫持分发木马化WinRAR与TrueCrypt官方安装向导诱导手动安装监控后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "意大利 / 比利时 / 中东"
date: "2016-10"
hop: "Hop-70A"
ui_self_check: "受害者在被水坑重定向的加密与压缩软件下载站及本地WinRAR或TrueCrypt安装向导界面中，被下载安装正版文件加密工具的话术诱导，亲手点击下一步授予管理员权限完成向导安装，导致间谍后门随正常工具一并驻留。"
---

# [APT] StrongPity水坑劫持分发木马化WinRAR与TrueCrypt官方安装向导诱导手动安装监控后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者在被水坑重定向的加密与压缩软件下载站及本地WinRAR或TrueCrypt安装向导界面中，被下载安装正版文件加密工具的话术诱导，亲手点击下一步授予管理员权限完成向导安装，导致间谍后门随正常工具一并驻留。

## 1. 事件摘要与核心载体
卡巴斯基披露StrongPity（Promethium）针对欧洲与中东加密工具用户设置水坑站点并劫持下载链接，提供捆绑间谍模块的木马化WinRAR与TrueCrypt安装程序，受害者在本地跟随逼真安装向导点击授权安装后即被持续窃取加密通信与磁盘文件。

## 2. 端侧交互行为链（4 阶段）
1. 水坑劫持软件分发链接或搭建仿冒WinRAR与TrueCrypt下载门户 → 2. 寻找端到端文件加密方案的目标用户点击下载木马化安装程序 → 3. 用户在本地启动安装向导界面并批准UAC管理员权限完成软件安装 → 4. 前台正常使用压缩加密软件而后台持久化运行StrongPity模块窃密

## 3. 权威披露原话与界面诱骗信号
> Adding in their creative waterholing and poisoned installer tactics, we describe the StrongPity APT as not only determined and well-resourced, but fairly reckless

## 4. 3B Agent 端侧防御与检测要点
下载压缩与磁盘加密等基础安全软件时必须校验官方SHA-256哈希与原始开发商数字签名，阻断无有效原始签名的安装器提权写入系统目录。

## 5. 权威一手信源
- [On the StrongPity Waterhole Attacks Targeting Italian and Belgian Encryption Users - Kaspersky Securelist](https://securelist.com/on-the-strongpity-waterhole-attacks-targeting-italian-and-belgian-encryption-users/76147/)
