---
title: "[事件] Black Hat Asia 14系统拆解Android无浏览器点按劫持、划屏劫持与无拨号权限诱骗拨号界面重构攻击"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2014-03"
hop: "Hop-128A"
ui_self_check: "无需依赖浏览器即可在Android原生界面发起点按劫持（Tapjacking）、划屏劫持（Strokejacking）与拖放诱导，使零拨号权限应用借视觉重构诱骗用户完成拨号、发送短信或高危设置确认。"
---

# [事件] Black Hat Asia 14系统拆解Android无浏览器点按劫持、划屏劫持与无拨号权限诱骗拨号界面重构攻击

## 0. §四.4 界面诱骗一句话自检
> 无需依赖浏览器即可在Android原生界面发起点按劫持（Tapjacking）、划屏劫持（Strokejacking）与拖放诱导，使零拨号权限应用借视觉重构诱骗用户完成拨号、发送短信或高危设置确认。

## 1. 事件摘要与核心载体
Black Hat Asia 14演讲《UI Redressing Attacks on Android Devices Revisited》（Marcus Niemietz）系统梳理UI Redressing从Web点击劫持向Android原生无浏览器（Browserless）攻击的演进路径：聚焦“零CALL_PHONE权限的应用如何诱导用户完成拨号”等经典场景，分类拆解Tapjacking、Strokejacking、Drag-and-Drop与事件复用等界面重构原语，实证仅凭覆盖层错位与视觉伪装即可在用户毫无察觉下将其正常触控导流至底层真实拨号或高危系统授权按钮，构成后续Android全系悬浮窗防遮挡机制演进的源头案例。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用以游戏或常规工具形态诱导用户安装，且刻意不申请CALL_PHONE或敏感短信权限以降低戒心 → 2. 在底层拉起系统真实拨号或高危授权界面，同时在顶层绘制伪装游戏按钮或趣味交互图层 → 3. 利用Tapjacking/Strokejacking视觉重构诱导用户在指定位置连续点击或滑动 → 4. 触控事件穿透或错位命中底层真实确认按钮，在零高危权限声明下完成拨号或敏感操作授权

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat Asia 14系统论证Android原生无浏览器UI Redressing可通过Tapjacking与Strokejacking令零拨号权限应用诱骗用户触发敏感拨号与系统确认。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR需将高频触控诱饵图层（伪装小游戏/抽奖按钮）叠加在系统拨号与权限确认窗之上的窗口Z轴异常列为高危点击劫持信号并阻断透传。

## 5. 权威一手信源
- [UI Redressing Attacks on Android Devices Revisited - Black Hat Asia 14](https://blackhat.com/docs/asia-14/materials/Niemietz/Asia-14-Niemietz-UI-Redressing-Attacks-On-Android-Devices-Revisited.pdf)
