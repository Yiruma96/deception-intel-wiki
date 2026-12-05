---
title: "[APT] Bahamut组织WhatsApp投递伪装SafeChat聊天应用诱开无障碍窃密"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-52B"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "南亚/中东"
date: "2023-08"
ui_self_check: "受害者在WhatsApp鱼叉私信诱导侧载的SafeChat应用注册与权限向导界面中，被“更安全的加密聊天平台需开启辅助服务完成初始化”话术诱导，授予无障碍权限进而被自动放行全套通讯与定位监控权限。"
tags:
  - "Hop-52B"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Bahamut组织WhatsApp投递伪装SafeChat聊天应用诱开无障碍窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在WhatsApp鱼叉私信诱导侧载的SafeChat应用注册与权限向导界面中，被“更安全的加密聊天平台需开启辅助服务完成初始化”话术诱导，授予无障碍权限进而被自动放行全套通讯与定位监控权限。

## 1. 事件摘要与核心载体
CYFIRMA 与多家安全机构披露雇佣黑客 APT 组织 Bahamut 针对南亚与中东目标的 SafeChat（Coverlm 变种）行动：通过 WhatsApp 诱骗安装具备逼真注册流程的假聊天应用 SafeChat，引导开启无障碍服务后自动点击批准通讯录、通话记录、精准 GPS 定位并窃取 Telegram、Signal 与 WhatsApp 聊天内容。

## 2. 端侧交互行为链（4 阶段）
1. 通过 WhatsApp 定向发送消息诱导目标安装所谓高安全聊天应用 SafeChat → 2. 展示逼真的用户注册向导界面作为掩护并弹窗请求开启无障碍服务 → 3. 利用已获无障碍权限自动点击系统弹窗放行短信、通话记录、存储与精准定位权限 → 4. 实时读取主流加密聊天应用界面消息并回传 C2。

## 3. 权威披露原话与界面诱骗信号
> Safe Chat app has a deceptive interface that resembles a real chat application and guides the victim through a seemingly legitimate user registration process.

## 4. 3B Agent 端侧防御与检测要点
3B Agent 识别新侧载未知签名聊天应用在注册阶段请求无障碍权限并在数秒内连续自动点击系统运行时权限框的自提权特征，立即冻结权限并告警。

## 5. 权威一手信源
- [Heimdal Security: Bahamut SafeChat Android Spyware Analysis](https://heimdalsecurity.com/blog/fake-android-app-used-to-exfiltrate-signal-and-whatsapp-user-data/)
- [The Hacker News: Bahamut SafeChat CoverIm Campaign](https://thehackernews.com/2023/08/european-bank-customers-targeted-in.html)
