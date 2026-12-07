---
title: "[事件] NDSS PHYjacking（港中大）揭示零权限诱骗指纹、人脸与NFC物理输入劫持授权波及44%应用并可盗转8亿用户支付App"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-04"
hop: "Hop-126A"
ui_self_check: "零权限恶意应用无需悬浮窗或无障碍，只需借Android竞态与界面切换时机诱骗用户在看似普通的游戏/交互中按下指纹或面向摄像头（Fingerprint-jacking/Facejacking），即可偷梁换柱完成高敏支付或SSO单点登录授权。"
---

# [事件] NDSS PHYjacking（港中大）揭示零权限诱骗指纹、人脸与NFC物理输入劫持授权波及44%应用并可盗转8亿用户支付App

## 0. §四.4 界面诱骗一句话自检
> 零权限恶意应用无需悬浮窗或无障碍，只需借Android竞态与界面切换时机诱骗用户在看似普通的游戏/交互中按下指纹或面向摄像头（Fingerprint-jacking/Facejacking），即可偷梁换柱完成高敏支付或SSO单点登录授权。

## 1. 事件摘要与核心载体
香港中文大学研究团队在NDSS发表零权限物理输入劫持研究《PHYjacking: Physical Input Hijacking for Zero-Permission Authorization Attacks on Android》：针对现代智能手机广泛采用指纹、人脸识别、NFC与麦克风等物理硬件接口执行一键登录与刷脸/指纹支付授权的趋势，揭示系统API保护薄弱及Android底层竞态条件漏洞（即便App已落实常规防劫持措施仍可绕过），提出Fingerprint-jacking与Facejacking等零权限攻击；团队静态扫描3,000余款真实应用发现高达44%存在PHYjacking实现缺陷，并在拥有超8亿用户的头部支付应用上验证未授权转账、在超4亿用户社交应用上验证隐私窃取及单点登录（SSO）点击劫持。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用伪装为普通游戏、测试或工具应用诱导受害者正常交互 → 2. 在诱导用户将手指按压指纹模组或正对前置摄像头瞬间，利用系统API缺陷与竞态条件切入目标支付/SSO生物认证页 → 3. 用户的真实指纹按压或人脸活体特征被底层劫持并提交给偷换出的高敏授权对话框 → 4. 在零高危权限声明前提下直接完成未授权大额支付确认、社交隐私放行或SSO登录提权

## 3. 权威披露核心信号与界面诱骗机制
> PHYjacking实证零权限应用可借指纹劫持与人脸劫持突破生物认证防线，扫描3,000+真实应用发现44%存缺陷并在8亿用户级支付App验证未授权转账。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应在生物识别弹窗（BiometricPrompt）与NFC支付确认页切入前台后的前500毫秒内强制屏蔽自动指纹/人脸通过，确保用户具备充分视觉确认时间。

## 5. 权威一手信源
- [PHYjacking: Physical Input Hijacking for Zero-Permission Authorization Attacks on Android - NDSS Symposium](https://www.ndss-symposium.org/ndss-paper/auto-draft-187/)
