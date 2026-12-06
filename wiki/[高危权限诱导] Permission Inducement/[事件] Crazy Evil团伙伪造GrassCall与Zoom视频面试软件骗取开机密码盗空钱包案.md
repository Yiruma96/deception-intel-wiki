---
title: "[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-03"
hop: "Hop-82A"
ui_self_check: "受害者在伪装成远程岗位视频面试客户端弹出的高仿密码输入框界面，被开启会议音视频与系统组件需验证身份的话术欺骗，诱导输入本机登录密码并授予敏感目录访问权限。"
---

# [事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成远程岗位视频面试客户端弹出的高仿密码输入框界面，被开启会议音视频与系统组件需验证身份的话术欺骗，诱导输入本机登录密码并授予敏感目录访问权限。

## 1. 事件摘要与核心载体
Crazy Evil团伙虚构远程岗位诱导求职者下载伪装GrassCall或Zoom的磁盘映像，借集成PAM抖动校验的假密码框骗密洗劫钱包。

## 2. 端侧交互行为链（4 阶段）
1. 在招聘平台发布虚假岗位并由冒充高管引导下载专属视频会议客户端 → 2. 运行未公证磁盘映像安装器并自动清除隔离属性绕过系统门禁拦截 → 3. 弹出接入系统PAM认证接口的仿真密码窗并在输错时触发原生抖动重弹 → 4. 获取正确开机密码后解锁钥匙串并全量克隆浏览器会话与加密钱包

## 3. 权威披露原话与界面诱骗信号
> If the password is wrong, the dialog shakes and asks again. That loop is the point. The operators want a working password, not a typo.

## 4. 3B Agent 端侧防御与检测要点
拦截自行剥离下载隔离属性的会议类未公证程序，并审计非系统组件异常调用本地PAM接口循环验密行为。

## 5. 权威一手信源
- [Fake Zoom and Slack downloads are spreading the new Sonoma stealer - Moonlock](https://moonlock.com/zoom-slack-downloads-spreading-sonoma-stealer)
- [Unmasking GrassCall Campaign: The Hackers Behind Job Recruitment Cyber Scams - Seqrite](https://www.seqrite.com/blog/unmasking-grasscall-campaign-the-hackers-behind-job-recruitment-cyber-scams/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082|[sample] macOS_FakeMeetenApp_2024Nov_MeetingTrapDMG_2f516082（2024-11-21 虚构视频面试软件MeetenAppSetup.dmg：6.52MB无公证DMG关联134.209.242.56诱骗高管与Web3人员安装窃密）]]（`sha256:2f516082a8b5` · 本地实样已落盘）
- [[samples/[sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93|[sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿Web3隐私视频会议BraveTalk.dmg：3.75MB无公证DMG借加密商务通话诱骗绕过Gatekeeper窃密）]]（`sha256:8380cf936959` · 本地实样已落盘）
