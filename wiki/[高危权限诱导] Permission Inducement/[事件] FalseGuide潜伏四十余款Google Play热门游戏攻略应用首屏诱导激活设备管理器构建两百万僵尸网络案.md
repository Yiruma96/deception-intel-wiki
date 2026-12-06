---
title: "[事件] FalseGuide潜伏四十余款Google Play热门游戏攻略应用首屏诱导激活设备管理器构建两百万僵尸网络案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-04"
hop: "Hop-89A"
ui_self_check: "玩家从Google Play下载宝可梦或FIFA等热门游戏图文攻略应用时，安装启动首屏异常弹出系统激活设备管理器确认框，点击批准后无法常规卸载并沦为云推送受控僵尸节点。"
---

# [事件] FalseGuide潜伏四十余款Google Play热门游戏攻略应用首屏诱导激活设备管理器构建两百万僵尸网络案

## 0. §四.4 界面诱骗一句话自检
> 玩家从Google Play下载宝可梦或FIFA等热门游戏图文攻略应用时，安装启动首屏异常弹出系统激活设备管理器确认框，点击批准后无法常规卸载并沦为云推送受控僵尸节点。

## 1. 事件摘要与核心载体
Check Point披露潜伏在Google Play逾45款热门游戏攻略指南应用中长达五个月的FalseGuide僵尸网络战役（累计感染近200万名用户）：攻击者利用游戏玩家急于查阅通关秘籍的心理，在纯静态图文攻略应用启动首屏异常请求激活BIND_DEVICE_ADMIN设备管理员权限阻止用户删除应用，随后订阅同名Firebase云消息主题按需下发欺诈弹窗与攻击模块。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意模块隐藏在四十余款热门电子游戏攻略指南应用中批量上架Google Play → 2. 游戏玩家下载启动攻略应用时首屏弹出与阅读图文完全无关的激活设备管理器请求 → 3. 利用设备管理员特权锁死应用卸载按钮使普通玩家无法在桌面直接删除该攻略工具 → 4. 注册Firebase云消息（FCM）主题静默接收黑客广播指令拉取二阶段广告与分布式攻击模块

## 3. 权威披露原话与界面诱骗信号
> Hidden in more than 40 game guide apps on Google Play infecting nearly 2 million users, FalseGuide requests an unusual Device Admin permission on installation to avoid being deleted by the user and registers to Firebase Cloud Messaging to build a silent botnet.

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对电子书、壁纸及游戏攻略类静态内容应用无合理业务场景请求BIND_DEVICE_ADMIN设备管理员权限的行为直接给出高危阻断提示。

## 5. 权威一手信源
- [FalseGuide Misleads Nearly 2 Million Users on Google Play with Device Admin Botnet](https://blog.checkpoint.com/research/falaseguide-misleads-users-googleplay/)
