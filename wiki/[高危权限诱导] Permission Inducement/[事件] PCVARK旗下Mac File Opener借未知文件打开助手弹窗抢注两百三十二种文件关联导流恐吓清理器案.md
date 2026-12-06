---
title: "[事件] PCVARK旗下Mac File Opener借未知文件打开助手弹窗抢注两百三十二种文件关联导流恐吓清理器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-08"
hop: "Hop-88A"
ui_self_check: "受害者查询冷门后缀文件打开方法时下载安装Mac File Opener，导致232种文件类型默认打开方式被批量接管，每次双击未知文件即弹窗恐吓推荐安装流氓清理全家桶。"
---

# [事件] PCVARK旗下Mac File Opener借未知文件打开助手弹窗抢注两百三十二种文件关联导流恐吓清理器案

## 0. §四.4 界面诱骗一句话自检
> 受害者查询冷门后缀文件打开方法时下载安装Mac File Opener，导致232种文件类型默认打开方式被批量接管，每次双击未知文件即弹窗恐吓推荐安装流氓清理全家桶。

## 1. 事件摘要与核心载体
Malwarebytes披露PCVARK团伙针对macOS用户的流氓软件矩阵：诱导搜索罕见文件格式打开方式的用户下载安装Mac File Opener，该应用在Info.plist中一次性声明接管多达232种文档与压缩扩展名（CFBundleDocumentTypes），使受害者后续双击各类文件时均弹出其自制窗口，诱导一键下载安装MacAutoFixer与Advanced Mac Cleaner等恐吓式付费清理软件。

## 2. 端侧交互行为链（4 阶段）
1. SEO搜索结果页面以“一键打开任意未知格式文件”话术诱导Mac用户下载Mac File Opener → 2. 安装启动后通过Info.plist向macOS LaunchServices批量注册接管232种文件后缀关联 → 3. 用户日常双击打开压缩包或未知文档时被劫持弹出Mac File Opener自绘推荐窗口 → 4. 界面伪造系统异常与缺失组件提示诱导连续下载安装同团伙恐吓式清理工具矩阵付费

## 3. 权威披露原话与界面诱骗信号
> Mac File Opener defines a list of 232 different file types in CFBundleDocumentTypes so that opening files launches the app to push PCVARK potentially unwanted programs and fake system optimizers.

## 4. 3B Agent 端侧防御与检测要点
通过SG检测新安装非专业办公软件在CFBundleDocumentTypes中异常声明接管数百种异构文件后缀并弹窗捆绑拉取流氓清理软件的行为。

## 5. 权威一手信源
- [PCVARK plays dirty: Mac File Opener hijacks 232 file types on macOS](https://www.malwarebytes.com/blog/news/2016/08/pcvark-plays-dirty)
