---
title: "[事件] Apple Platform Security《iPhone cellular call relay》：同网蜂窝通话中继至Mac引发的语音验证码与风控回拨窃听风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-145B"
ui_self_check: "Apple官方iPhone蜂窝通话中继安全文档阐明同Wi-Fi与同Apple Account下iPhone蜂窝来去电可经APNs与点对点链路中继至Mac接听与外呼，揭示失陷Mac获麦克风/音频捕获与辅助功能权限后跨端窃听语音验证码与伪造通话的风险。"
---

# [事件] Apple Platform Security《iPhone cellular call relay》：同网蜂窝通话中继至Mac引发的语音验证码与风控回拨窃听风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方iPhone蜂窝通话中继安全文档阐明同Wi-Fi与同Apple Account下iPhone蜂窝来去电可经APNs与点对点链路中继至Mac接听与外呼，揭示失陷Mac获麦克风/音频捕获与辅助功能权限后跨端窃听语音验证码与伪造通话的风险。

## 1. 事件摘要与核心载体
Apple官方《iPhone cellular call relay security》详述了Mac与iPhone登录同一iCloud/FaceTime账号并处于同一Wi-Fi网络时的蜂窝通话中继机制：来电时所有关联Mac均经APNs收到加密推送并弹出接听界面，音频经点对点加密链路在iPhone与Mac间实时传输，同时Mac也可直接发起外呼中继至iPhone拨号。当macOS终端已被诱骗安装远控木马并授予麦克风、屏幕/系统音频录制及辅助功能（Accessibility）权限时，攻击者不仅可在Mac侧静默录制发往iPhone的银行语音OTP与人工核验通话，甚至存在借辅助功能操控Mac端FaceTime/通话界面静默接听或挂断风控回拨的跨端接管面。

## 2. 端侧交互行为链（4 阶段）
1. 受害者Mac与iPhone同网开启蜂窝通话中继，银行人工风控回拨与语音验证码来电同步推送至Mac桌面通知 → 2. 失陷Mac上的远控或间谍木马此前已通过假会议软件诱导获取系统音频/屏幕录制与Accessibility辅助功能权限 → 3. 来电触发瞬间，木马可通过系统音频录制窃听语音验证码，或利用辅助功能自动点击Mac端来电通知的“拒绝/静音”按钮干扰风控核验 → 4. 端侧防线需监控非通信类进程在系统来电通知弹窗出现瞬间触发音频捕获或辅助功能模拟点击通知中心的异常行为

## 3. 权威披露核心信号与界面诱骗机制
> iPhone蜂窝通话中继使同网Mac可收发手机蜂窝通话，失陷Mac若同时被诱获音频录制与辅助功能权限将面临跨端语音OTP窃听与来电干扰风险。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需联动监测系统音频录制/麦克风活跃与辅助功能点击通知中心来电横幅的异常组合，防范跨端风控回拨被静默拦截或录音。

## 5. 权威一手信源
- [iPhone cellular call relay security - Apple Support](https://support.apple.com/guide/security-pdf/iphone-cellular-call-relay-security-sec28a79bf17/web)
