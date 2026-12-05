---
title: "[APT] GravityRAT伪装BingeChat加密聊天应用诱授权限窃取通讯备份"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "印度/南亚"
date: "2023-06"
ui_self_check: "受害者在专属注册制网站下载的BingeChat与Chatico加密聊天App启动与登录界面中，被“保障免费消息与文件共享功能正常运行需开启必要权限”的系统授权弹窗诱导，一并授予通话记录及外部存储读写权限。"
tags:
  - "Hop-52A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] GravityRAT伪装BingeChat加密聊天应用诱授权限窃取通讯备份

## 0. §四.4 界面诱骗一句话自检
> 受害者在专属注册制网站下载的BingeChat与Chatico加密聊天App启动与登录界面中，被“保障免费消息与文件共享功能正常运行需开启必要权限”的系统授权弹窗诱导，一并授予通话记录及外部存储读写权限。

## 1. 事件摘要与核心载体
ESET 披露 SpaceCobra 组织针对印度等目标的定向间谍行动：架设注册制专属网站（bingechat.net）散播基于开源 OMEMO IM 重打包的 BingeChat 与 Chatico 应用，借真实聊天登录界面掩护诱导授予通话记录、通讯录与存储权限，静默外传 WhatsApp 备份文件。

## 2. 端侧交互行为链（4 阶段）
1. 定向诱骗目标访问限时注册专属网站点击 DOWNLOAD APP 侧载安装包 → 2. 启动真实 OMEMO 聊天登录界面并在注册前集中弹出权限框诱导全部允许 → 3. 借即时通讯外观掩护诱导批准通话记录、短信与外部存储读写权限 → 4. 在用户注册登录前静默扫描外部存储打包外传 WhatsApp 加密备份与媒体文件。

## 3. 权威披露原话与界面诱骗信号
> The trojanized BingeChat app is available for download from a website that presents it as a free messaging and file sharing service.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体校验即时通讯应用签名来源，对未完成账号登录即在后台全盘扫描导出 WhatsApp `.crypt14` 备份目录与通话记录的行为触发高危阻断。

## 5. 权威一手信源
- [ESET Research: Android GravityRAT Goes After WhatsApp Backups](https://www.welivesecurity.com/2023/06/15/android-gravityrat-goes-after-whatsapp-backups/)
