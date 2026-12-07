---
title: "[事件] Android InputMethodService自定义输入法权限边界（2026-12更新）：BaseInputConnection跨应用读取光标文本与键盘击键窃密诱导链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-148A"
ui_self_check: "2026年12月4日更新的Android自定义输入法（IME）开发规范详述InputMethodService与BaseInputConnection读取光标周边文本、提交输入及处理Android 11+内联自动填充的能力，揭示山寨美化/AI输入法绕过无障碍服务实现全机击键窃密的诱导链。"
---

# [事件] Android InputMethodService自定义输入法权限边界（2026-12更新）：BaseInputConnection跨应用读取光标文本与键盘击键窃密诱导链

## 0. §四.4 界面诱骗一句话自检
> 2026年12月4日更新的Android自定义输入法（IME）开发规范详述InputMethodService与BaseInputConnection读取光标周边文本、提交输入及处理Android 11+内联自动填充的能力，揭示山寨美化/AI输入法绕过无障碍服务实现全机击键窃密的诱导链。

## 1. 事件摘要与核心载体
Android Developers官方《Create an input method》（2026年12月4日更新）阐述了Android可扩展输入法框架的核心权限边界：应用声明action.view.InputMethod并继承InputMethodService后，一旦诱导用户在系统设置中启用并切换为当前活跃键盘，即可经BaseInputConnection读取输入框光标前后文本、捕获全系统所有应用的每一次按键输入，并在Android 11+接收内联自动填充建议。相较于触发强受限设置拦截的无障碍服务，恶意或灰产“炫彩皮肤/AI润色/颜文字键盘”诱导切换默认输入法的摩擦更低，且可在不申请无障碍权限的情况下直接记录银行卡号、聊天隐私与账号密码。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为免费炫彩皮肤、AI智能回复或语音转文字的恶意输入法App在安装后弹出两步式可视化引导：“第一步在系统设置启用键盘，第二步切换为默认输入法” → 2. 系统虽在启用时弹出“可能收集包括密码和信用卡号在内的所有输入文本”提示，但攻击者以“系统统一提示请放心点确定”话术消解警惕 → 3. 启用后恶意InputMethodService借助BaseInputConnection全量捕获受害者在浏览器、聊天与金融App中的击键明文与剪贴板历史并后台回传 → 4. 端侧SG与HSDR需对非主流输入法申请网络权限叠加后台高频外传加密文本及诱导切换默认IME的界面流程触发告警

## 3. 权威披露核心信号与界面诱骗机制
> Android InputMethodService一旦被设为默认键盘即可借BaseInputConnection全量获取跨应用输入文本，成为绕过无障碍受限设置的低摩擦击键窃密通道。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应审查非知名输入法声明INTERNET权限并监控其后台外联；金融App对支付密码与敏感凭据框应采用应用内独立安全键盘避免经过第三方IME。

## 5. 权威一手信源
- [Create an input method | Views - Android Developers](https://developer.android.com/develop/ui/views/touch-and-input/creating-input-method)
