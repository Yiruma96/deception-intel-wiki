---
title: "[事件] Brandefense 2026年11月披露HookBot（CSIRT KNF追踪）在野ODF银行木马借无障碍与黑屏VNC通过dispatchGesture远程盗刷链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲（德国与波兰）及全球"
date: "2026-11"
hop: "Hop-131A"
ui_self_check: "派生自Ermac/Hook的HookBot木马（波兰金融监管机构CSIRT KNF定性为端上欺诈ODF木马）借无障碍记录锁屏PIN、助记词与OTP，并在黑屏覆盖层后以VNC结合dispatchGesture直接在受害者已登录网银会话内远程操作转账。"
---

# [事件] Brandefense 2026年11月披露HookBot（CSIRT KNF追踪）在野ODF银行木马借无障碍与黑屏VNC通过dispatchGesture远程盗刷链

## 0. §四.4 界面诱骗一句话自检
> 派生自Ermac/Hook的HookBot木马（波兰金融监管机构CSIRT KNF定性为端上欺诈ODF木马）借无障碍记录锁屏PIN、助记词与OTP，并在黑屏覆盖层后以VNC结合dispatchGesture直接在受害者已登录网银会话内远程操作转账。

## 1. 事件摘要与核心载体
Brandefense ODIN Research于2026年11月21日发布威胁报告《HookBot Panels, Multi-Port RATs and Telegram Kits》，追踪2025至2026年11月在欧洲（含德国与波兰金融监管部门CSIRT KNF监测）活跃的HookBot Android银行木马基础设施：作为Ermac与Hook源码演进分支，HookBot以典型端上欺诈（On-Device Fraud，ODF）模式运作——先诱导用户授予无障碍服务权限以捕获锁屏PIN、加密货币助记词与短信/推送OTP验证码，随后在受害者手机前台覆盖黑屏伪装层，同步将实时屏幕流推送至攻击者面板并调用dispatchGesture在已登录网银会话中直接回放点击完成盗刷，同时采用AES加密WebSocket与Telegram Bot通道回传控制指令。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过仿冒金融或工具类APK诱导Android受害者侧载安装并授予无障碍服务（Accessibility）与通知/短信访问权限 → 2. 无障碍服务监听文本变更事件，静默记录锁屏PIN、钱包助记词与银行一次性验证码（OTP） → 3. 受害者打开网银并完成生物/口令登录后，木马瞬间弹出全屏黑屏覆盖层遮蔽视觉并启动实时VNC屏幕流 → 4. 远端操作员借dispatchGesture在已登录的真实手机网银会话中直接模拟点击发起大额转账

## 3. 权威披露核心信号与界面诱骗机制
> Brandefense 2026年11月报告建议将银行设备上的无障碍授权直接视为欺诈强信号，并要求在转账环节同步校验活跃无障碍服务、屏幕投射状态与Play Integrity完整性。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与金融App应在转账交易前强制核查活跃无障碍服务、MediaProjection录屏状态与全屏黑色覆盖层，拦截黑屏遮挡下的dispatchGesture合成手势注入。

## 5. 权威一手信源
- [HookBot Panels, Multi-Port RATs and Telegram Kits - Brandefense ODIN Research](https://brandefense.io/odin-research/reports/hookbot-panels-multi-port-rats-and-telegram-kits/)
