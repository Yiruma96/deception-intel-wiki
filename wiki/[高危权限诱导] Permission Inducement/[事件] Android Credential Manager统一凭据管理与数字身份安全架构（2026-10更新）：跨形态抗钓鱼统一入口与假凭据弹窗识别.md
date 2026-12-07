---
title: "[事件] Android Credential Manager统一凭据管理与数字身份安全架构（2026-10更新）：跨形态抗钓鱼统一入口与假凭据弹窗识别"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-147A"
ui_self_check: "2026年10月28日更新的Android Credential Manager规范统一了手机、Android XR与Wear OS上的通行密钥、密码、联合登录与数字身份（驾照/证件）交换界面，为端侧识破第三方应用伪造“系统凭据弹窗”确立视觉与进程基线。"
---

# [事件] Android Credential Manager统一凭据管理与数字身份安全架构（2026-10更新）：跨形态抗钓鱼统一入口与假凭据弹窗识别

## 0. §四.4 界面诱骗一句话自检
> 2026年10月28日更新的Android Credential Manager规范统一了手机、Android XR与Wear OS上的通行密钥、密码、联合登录与数字身份（驾照/证件）交换界面，为端侧识破第三方应用伪造“系统凭据弹窗”确立视觉与进程基线。

## 1. 事件摘要与核心载体
Android Developers官方《About Credential Manager》（2026年10月28日更新）确立了Android现代认证统一入口：通过Jetpack Credential Manager API整合通行密钥（Passkeys）、Sign-in with Google、传统密码、跨设备凭据恢复（Restore Credentials）及数字身份凭证（数字驾照、企业ID与国民身份证），并全面兼容WebView与自动填充界面。随着Credential Manager底部系统托管凭据选择卡片成为用户高度信任的标准交互，钓鱼木马开始在覆盖层中仿绘近似样式的底部“一键登录/身份核验”假卡片以套取密码与身份证件信息。

## 2. 端侧交互行为链（4 阶段）
1. 用户习惯通过Android Credential Manager统一底部卡片一键选择账号或数字证件完成快捷登录 → 2. 银行木马或钓鱼应用在用户打开目标App或WebView时，借悬浮窗或全屏Activity渲染高仿Credential Manager底部卡片 → 3. 假卡片以“通行密钥不可用，请核验账号密码与证件号”诱导受害者手动输入明文凭据 → 4. 端侧page-tagger应核验凭据选择弹窗是否归属系统Credential Manager进程，阻断第三方应用仿绘的假底部凭据卡片

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月Credential Manager统一通行密钥与数字证件托管界面，非系统进程仿绘同款底部凭据选择弹窗即为高危钓鱼信号。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应将第三方应用仿绘Credential Manager底部凭据卡片或诱导放弃数字凭证改输明文密码的行为判定为凭据钓鱼并拦截。

## 5. 权威一手信源
- [About Credential Manager | Identity - Android Developers](https://developer.android.com/identity/credential-manager)
