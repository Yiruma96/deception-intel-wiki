---
title: "[事件] DroidBot恶意软件即服务木马伪装欧洲银行安全盾诱导开启无障碍与屏幕投影建立隐藏控屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与土耳其"
date: "2024-12"
hop: "Hop-83B"
ui_self_check: "受害者在安装运行伪装欧洲银行安全盾或谷歌系统服务的初始化界面时，被启用账户防欺诈安全防护与实时环境检测的首屏引导话术欺骗，手动授予了无障碍服务与屏幕投影截屏高危权限。"
---

# [事件] DroidBot恶意软件即服务木马伪装欧洲银行安全盾诱导开启无障碍与屏幕投影建立隐藏控屏案

## 0. §四.4 界面诱骗一句话自检
> 受害者在安装运行伪装欧洲银行安全盾或谷歌系统服务的初始化界面时，被启用账户防欺诈安全防护与实时环境检测的首屏引导话术欺骗，手动授予了无障碍服务与屏幕投影截屏高危权限。

## 1. 事件摘要与核心载体
商业化木马DroidBot伪装欧洲银行安全盾与系统服务，诱导开启无障碍服务与屏幕投影捕获权限，构建隐藏双向控屏通道对七十余家银行与加密平台实施盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 社会工程学诱饵分发伪装银行安全应用与谷歌服务的安卓安装包 → 2. 安装初始阶段弹出安全引导框诱导受害者开启无障碍服务与截屏权限 → 3. 周期性捕获屏幕画面经消息队列协议外传并通过加密通道接收远控指令 → 4. 结合虚假登录覆盖层与无障碍模拟触控在受害者设备上直接发起实时盗刷

## 3. 权威披露原话与界面诱骗信号
> Like most modern Android banking malware, DroidBot relies heavily on abusing Accessibility Services to carry out its malicious functions.

## 4. 3B Agent 端侧防御与检测要点
检测智能体需实时关联屏幕高频截屏投影与无障碍模拟触控事件，识别自动化会话异常并阻断隐藏远程控屏通道。

## 5. 权威一手信源
- [DroidBot: Insights from a new Turkish MaaS fraud operation - Cleafy Labs](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
