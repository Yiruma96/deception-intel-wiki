---
title: "[事件] Fratricide（IEEE TDSC 2025）Android多窗口分屏（SS2FS）与画中画PiP Activity界面劫持七类攻击实证研究"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-03"
hop: "Hop-120A"
ui_self_check: "用户在Android手机上开启分屏多窗口或画中画（PiP）播放视频时，恶意应用可利用分屏切回全屏（SS2FS）时的首屏高生存优先级，悄然覆盖合法目标应用页面实施无感知界面劫持，逾85%受访用户表示难以识破。"
---

# [事件] Fratricide（IEEE TDSC 2025）Android多窗口分屏（SS2FS）与画中画PiP Activity界面劫持七类攻击实证研究

## 0. §四.4 界面诱骗一句话自检
> 用户在Android手机上开启分屏多窗口或画中画（PiP）播放视频时，恶意应用可利用分屏切回全屏（SS2FS）时的首屏高生存优先级，悄然覆盖合法目标应用页面实施无感知界面劫持，逾85%受访用户表示难以识破。

## 1. 事件摘要与核心载体
IEEE Transactions on Dependable and Secure Computing（TDSC 2025, vol. 22, pp. 3075–3092）发表系统研究《Fratricide! Hijacking in Android Multi-Window》：首次全面剖析Android多窗口模式（含分屏Split-Screen与画中画PiP）下的Activity界面劫持威胁，提出7类多窗口劫持策略；针对Android严格阻断分屏间直接跨屏通信的机制，研究利用“分屏模式切换至全屏模式（SS2FS）”时第一屏应用默认自动占据全屏前台高优先级的特性，结合PiP辅助服务维持长期窗口监测，在目标敏感页面出现瞬间投射高仿假页面完成覆盖，用户问卷调研显示逾85%受访者认为该攻击极具隐蔽性且容易受骗。

## 2. 端侧交互行为链（4 阶段）
1. 受害者在日常使用视频播放等含恶意代码的应用时触发Android多窗口分屏或画中画（PiP）模式 → 2. 恶意应用依托PiP辅助服务维持后台窗口状态长期监测，精准捕捉目标高敏页面进入活动窗口的时机 → 3. 利用分屏切回全屏（SS2FS）时首屏应用默认抢占全屏前台的系统调度优先级绕过跨屏隔离 → 4. 在目标敏感页面浮现瞬间无缝切入高仿钓鱼或诱导授权页面，令受害者在常规操作中误输凭据或误点确认

## 3. 权威披露核心信号与界面诱骗机制
> Fratricide系统实现7类Android多窗口/分屏（SS2FS）与PiP界面劫持，利用分屏转全屏首屏高优先级绕过跨屏通信限制，逾85%受访用户评估极难察觉。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需对多窗口分屏转全屏（SS2FS）与画中画切换瞬间的前台Activity包名突变实施安全水印提醒，并结合page-tagger校验切换后敏感登录/授权页的真实包签名。

## 5. 权威一手信源
- [Fratricide! Hijacking in Android Multi-Window - IEEE TDSC 2025](https://www.computer.org/csdl/journal/tq/2025/03/10819604/239HOAtrq8M)
