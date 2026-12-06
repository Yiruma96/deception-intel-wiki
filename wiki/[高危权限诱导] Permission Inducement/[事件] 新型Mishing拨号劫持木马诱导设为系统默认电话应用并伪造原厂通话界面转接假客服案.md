---
title: "[事件] 新型Mishing拨号劫持木马诱导设为系统默认电话应用并伪造原厂通话界面转接假客服案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与东亚"
date: "2024-10"
hop: "Hop-81B"
ui_self_check: "受害者在安卓系统设为默认电话应用的模态确认弹窗中，被低息贷款审核专享安全拨号保护的话术欺骗点击确认，将系统默认拨号器角色移交给语音钓鱼木马。"
---

# [事件] 新型Mishing拨号劫持木马诱导设为系统默认电话应用并伪造原厂通话界面转接假客服案

## 0. §四.4 界面诱骗一句话自检
> 受害者在安卓系统设为默认电话应用的模态确认弹窗中，被低息贷款审核专享安全拨号保护的话术欺骗点击确认，将系统默认拨号器角色移交给语音钓鱼木马。

## 1. 事件摘要与核心载体
Zimperium披露新型语音钓鱼木马升级拨号劫持能力，启动时弹出系统设为默认电话应用确认框，接管去电将受害者拨往银行热线的通话静默转接骗子并伪造原厂界面。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者假冒金融机构发送优惠贷款链接诱导受害者侧载伪装银行伴侣的语音钓鱼木马应用 → 2. 木马启动时调用系统接口弹出设为默认电话应用确认框诱导受害者点击同意交出拨号控制权 → 3. 受害者主动拨打银行官方客服热线核实贷款真伪时木马在底层静默篡改呼叫路由接通诈骗窝点 → 4. 屏幕同步渲染高仿原厂通话界面显示真实银行官方号码欺骗受害者在语音引导下交出转账凭证

## 3. 权威披露原话与界面诱骗信号
> Victims are tricked into calling fraudulent phone numbers controlled by the attacker and mimicking the normal user experience on the device.

## 4. 3B Agent 端侧防御与检测要点
严格管控非官方通讯应用申请默认拨号器角色，实时比对去电真实路由号码与界面渲染号码以识别通话劫持伪装。

## 5. 权威一手信源
- [Mishing in Motion: Uncovering the Evolving Functionality of FakeCall Malware - Zimperium](https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware)
