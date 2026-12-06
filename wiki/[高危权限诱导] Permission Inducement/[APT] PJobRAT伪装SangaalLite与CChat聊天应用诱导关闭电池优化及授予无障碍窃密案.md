---
title: "[APT] PJobRAT伪装SangaalLite与CChat聊天应用诱导关闭电池优化及授予无障碍窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中国台湾与南亚"
date: "2025-03"
hop: "Hop-96A"
ui_self_check: "受害者访问独立WordPress下载页侧载名为SangaalLite或CChat的轻量即时通讯App，注册登录看到真实可用的好友聊天界面后按弹窗提示关闭省电限制并开启无障碍与短信文件权限，导致屏幕内容与私密文档被持续搬空。"
---

# [APT] PJobRAT伪装SangaalLite与CChat聊天应用诱导关闭电池优化及授予无障碍窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问独立WordPress下载页侧载名为SangaalLite或CChat的轻量即时通讯App，注册登录看到真实可用的好友聊天界面后按弹窗提示关闭省电限制并开启无障碍与短信文件权限，导致屏幕内容与私密文档被持续搬空。

## 1. 事件摘要与核心载体
Sophos X-Ops披露沉寂多年后重出江湖并持续运作逾22个月的Android定向远控战役PJobRAT：攻击者架设多个模板化WordPress站点，定向分发仿冒Signal轻量版命名的SangaalLite及冒用旧版商店同名应用的CChat聊天APK；为降低目标戒心，应用基于Firebase提供了真实可用的账号注册与即时消息收发界面，同时在启动与交互流程中诱导受害者关闭系统电池优化（REQUEST_IGNORE_BATTERY_OPTIMIZATIONS）并授予无障碍辅助服务、短信、通讯录、通话记录与外部存储读写权限，后台利用JobScheduler持久化轮询窃取WhatsApp消息与机身文档。

## 2. 端侧交互行为链（4 阶段）
1. 定向投放独立WordPress下载链接，诱导目标侧载伪装加密社交软件的SangaalLite或CChat安装包 → 2. 渲染依托Firebase运行的真实账号注册登录与即时聊天UI掩护，消除受害者对白板木马的怀疑 → 3. 弹窗引导豁免电池后台省电限制，并连环索取无障碍服务、短信、通讯录与全盘文档读取权限 → 4. 借系统JobScheduler定时唤醒长连接，持续截获短信、检索外置存储敏感文档并经HTTP上传至C2

## 3. 权威披露原话与界面诱骗信号
> Sophos X-Ops追踪报告披露，新一轮针对台湾等地用户的PJobRAT战役伪装成具备真实聊天功能的SangaalLite与CChat应用从WordPress站点分发，诱导受害者豁免电池优化并批准短信、通讯录及文件访问等敏感权限以长期潜伏窃密。

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对非应用商店渠道侧载、调用Firebase简易模板却同步申请无障碍、短信与忽略电池优化的陌生IM包建立组合风险评分，由端侧3B Agent提示定向间谍伪装风险。

## 5. 权威一手信源
- [PJobRAT Makes a Comeback, Takes Another Crack at Chat Apps (SangaalLite & CChat) - Sophos X-Ops](https://www.sophos.com/en-us/blog/pjobrat-makes-a-comeback-takes-another-crack-at-chat-apps)
