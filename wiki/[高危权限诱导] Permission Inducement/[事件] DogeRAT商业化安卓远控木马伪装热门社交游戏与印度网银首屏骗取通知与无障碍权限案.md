---
title: "[事件] DogeRAT商业化安卓远控木马伪装热门社交游戏与印度网银首屏骗取通知与无障碍权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与全球"
date: "2023-05"
hop: "Hop-83B"
ui_self_check: "受害者在打开伪装成高级版影音游戏、社交客户端或印度网银应用的启动首屏界面时，被内嵌真实目标网页视图及激活完整会员或安全交易功能需授权的系统权限连环请求诱导，授予了通知监听、悬浮窗叠加、无障碍与短信录音高危权限。"
---

# [事件] DogeRAT商业化安卓远控木马伪装热门社交游戏与印度网银首屏骗取通知与无障碍权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开伪装成高级版影音游戏、社交客户端或印度网银应用的启动首屏界面时，被内嵌真实目标网页视图及激活完整会员或安全交易功能需授权的系统权限连环请求诱导，授予了通知监听、悬浮窗叠加、无障碍与短信录音高危权限。

## 1. 事件摘要与核心载体
商业化远控木马DogeRAT伪装热门社交娱乐与印度网银应用，首屏展示仿真网页视图并诱导授予通知监听、悬浮窗与无障碍权限，窃取验证短信与支付记录。

## 2. 端侧交互行为链（4 阶段）
1. 社交平台钓鱼链接分发伪装热门会员工具与网银的安卓安装包 → 2. 首次启动在首屏连续弹窗诱导授予通知监听、短信读取与无障碍权限 → 3. 应用内嵌展示目标机构真实网页视图掩护后台远控驻留 → 4. 依托聊天机器人指令通道实时窃取动态验证码、剪贴板与支付凭据

## 3. 权威披露原话与界面诱骗信号
> Upon its initial launch, the Trojan acquires multiple permissions, including and not limited to access to call logs, audio recording, and reading of SMS messages, media, photos, etc.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应结合应用签名校验首屏密集索取通知监听、短信读取与悬浮窗权限的异常组合，阻断木马远控通信。

## 5. 权威一手信源
- [DogeRAT: The Android Malware Campaign Targeting Users Across Multiple Industries - CloudSEK](https://www.cloudsek.com/blog/dogerat-the-android-malware-campaign-targeting-users-across-multiple-industries)
