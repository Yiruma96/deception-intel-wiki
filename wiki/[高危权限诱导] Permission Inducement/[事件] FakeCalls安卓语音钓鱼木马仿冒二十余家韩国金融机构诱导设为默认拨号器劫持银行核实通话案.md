---
title: "[事件] FakeCalls安卓语音钓鱼木马仿冒二十余家韩国金融机构诱导设为默认拨号器劫持银行核实通话案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与亚太"
date: "2024-11"
hop: "Hop-91A"
ui_self_check: "受害者安装伪装银行客服或贷款助手的安卓应用并点击同意设为默认电话（Default Dialer）应用后，主动拨打官方银行客服热线时号码被静默篡改转接至诈骗坐席或播放预录语音。"
---

# [事件] FakeCalls安卓语音钓鱼木马仿冒二十余家韩国金融机构诱导设为默认拨号器劫持银行核实通话案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装银行客服或贷款助手的安卓应用并点击同意设为默认电话（Default Dialer）应用后，主动拨打官方银行客服热线时号码被静默篡改转接至诈骗坐席或播放预录语音。

## 1. 事件摘要与核心载体
Check Point与卡巴斯基持续追踪的韩国定向语音钓鱼木马FakeCalls（又名Letscall）仿冒逾20家主流银行与消费金融应用：启动后诱导用户批准将其设为系统默认拨号器（ROLE_DIALER / InCallService），从而全面接管所有呼入呼出电话——当受害者拨打真实银行防诈热线核实时，木马实时篡改拨号目标转接黑产话务员并伪造官方通话界面实施双向语音诈骗。

## 2. 端侧交互行为链（4 阶段）
1. 短信或电话引导受害者侧载高仿韩国主流银行与贷款机构的安卓客户端 → 2. 首屏弹窗诱导用户点击确认将该应用切换为系统默认电话（Default Dialer）并授予录音权限 → 3. 接管InCallService监控所有通话请求并在用户拨打官方银行客服号码时静默篡改呼叫路由 → 4. 屏幕渲染真实银行官方客服号码界面同时接通诈骗分子或播放预录客服语音套取转账凭证

## 3. 权威披露原话与界面诱骗信号
> What makes FakeCall more dangerous is that it instructs the user to set the app as the default dialer, enabling it to intercept calls and modify a dialed number—such as those to a bank—to a rogue number under attacker control.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严禁金融贷款、优惠券及非通信工具申请ROLE_DIALER默认电话角色与InCallService，实时拦截通话路由号码与UI回显号码不一致的篡改行为。

## 5. 权威一手信源
- [New FakeCall Malware Variant Hijacks Android Devices for Fraudulent Banking Calls](https://thehackernews.com/2024/11/new-fakecall-malware-variant-hijacks.html)
- [Check Point Security Report: FakeCalls Android Trojan Mimicking 20+ Financial Apps](https://dutchcloudcommunity.nl/wp-content/uploads/2024/08/Check-Point-Security-Report-2024.pdf)
