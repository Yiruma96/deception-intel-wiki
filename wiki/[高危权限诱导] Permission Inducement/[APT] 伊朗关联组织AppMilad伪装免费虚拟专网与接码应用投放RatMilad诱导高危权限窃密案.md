---
title: "[APT] 伊朗关联组织AppMilad伪装免费虚拟专网与接码应用投放RatMilad诱导高危权限窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "伊朗与中东"
date: "2022-10"
hop: "Hop-83A"
ui_self_check: "受害者在伪装成免费虚拟专网及社交账号虚拟号码验证工具的启动界面，被解锁受限社交平台验证服务的话术诱导，批量批准了通讯录、短信、通话记录、麦克风录音及后台服务等敏感权限。"
---

# [APT] 伊朗关联组织AppMilad伪装免费虚拟专网与接码应用投放RatMilad诱导高危权限窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成免费虚拟专网及社交账号虚拟号码验证工具的启动界面，被解锁受限社交平台验证服务的话术诱导，批量批准了通讯录、短信、通话记录、麦克风录音及后台服务等敏感权限。

## 1. 事件摘要与核心载体
伊朗关联组织传播伪装免费虚拟专网与接码工具的安卓应用，诱导中东目标批量批准隐私权限并侧载RatMilad远控，持续窃取社交账户列表与企业文件。

## 2. 端侧交互行为链（4 阶段）
1. 独立产品页与社交链接诱导侧载虚拟专网及接码安卓应用 → 2. 启动界面以验证社交账号为由诱导授予短信、录音与文件读写等高危权限 → 3. 后台释放RatMilad远控载荷并利用权限配置接口扩展无障碍控制能力 → 4. 持续窃取剪贴板、社交账户列表、环境录音与本地文件

## 3. 权威披露原话与界面诱骗信号
> The first iteration of RatMilad mimicked a VPN application that promised phone number spoofing capabilities called TextMe. Attempting to run the app prompted victims to grant various permissions to the rogue app, including access to the contact list, GPS location data, file management, call logs and sound recordings.

## 4. 3B Agent 端侧防御与检测要点
拦截侧载虚拟专网及接码类应用在启动阶段集中索取录音、短信、通讯录及动态赋权接口的越界行为。

## 5. 权威一手信源
- [Bitdefender: Researchers Identify New Android Spyware That Can Steal Data and Record Audio](https://www.bitdefender.com/en-us/blog/hotforsecurity/researchers-identify-new-android-spyware-that-can-steal-data-and-record-audio)
- [Zimperium zLabs: We Smell A RatMilad Android Spyware](https://zimperium.com/blog/we-smell-a-ratmilad-mobile-spyware)
