---
title: "[事件] Android android.hardware.biometrics生物认证API规范（2026-08更新）：系统级弹窗隔离与FallbackOption防降级钓鱼边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-145A"
ui_self_check: "2026年8月更新的Android生物认证包参考规范明确BiometricPrompt与EmbeddedBiometricPrompt均由系统统一提供认证弹窗并规范FallbackOption与CryptoObject加密绑定，防范假指纹弹窗与强迫降级PIN输入钓鱼。"
---

# [事件] Android android.hardware.biometrics生物认证API规范（2026-08更新）：系统级弹窗隔离与FallbackOption防降级钓鱼边界

## 0. §四.4 界面诱骗一句话自检
> 2026年8月更新的Android生物认证包参考规范明确BiometricPrompt与EmbeddedBiometricPrompt均由系统统一提供认证弹窗并规范FallbackOption与CryptoObject加密绑定，防范假指纹弹窗与强迫降级PIN输入钓鱼。

## 1. 事件摘要与核心载体
Android Developers官方《android.hardware.biometrics API Reference》（2026年8月28日更新）完整定义了系统托管生物认证弹窗的核心组件，包括BiometricPrompt、EmbeddedBiometricPrompt.Builder、与硬件密钥绑定的BiometricPrompt.CryptoObject，以及结构化回退选项FallbackOption与PromptContentItemBulletedText。通过将认证弹窗绘制权严格收归系统并绑定底层密码学对象，应用可向用户清晰呈现待确认交易条目并防止恶意覆盖层伪造“指纹验证失败请改输银行卡密码”的降级钓鱼套路。

## 2. 端侧交互行为链（4 阶段）
1. 恶意覆盖层木马企图在用户打开网银或支付页时弹出自绘“假指纹识别窗”，宣称“指纹不可用，请输入6位支付密码继续” → 2. 正规金融应用依托android.hardware.biometrics系统托管弹窗与PromptContentItemBulletedText在系统可信界面展示交易摘要并绑定CryptoObject → 3. 攻击者无法在系统弹窗外伪造相同硬件签名结果，只能通过拦截真实生物窗或制造假报错诱骗用户输入明文凭据 → 4. 端侧page-tagger可通过核验“宣称指纹/人脸验证但窗口并非系统SystemUI/BiometricPrompt归属”瞬间识别假生物认证钓鱼

## 3. 权威披露核心信号与界面诱骗机制
> Android生物认证API将认证对话框绘制与CryptoObject加密验证收归系统托管，成为识别自绘假指纹窗与密码降级钓鱼的权威基准。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应将非系统进程绘制的“指纹/人脸验证”界面及伴随的“验证失败请输明文密码”引导框直接判定为高危凭据钓鱼。

## 5. 权威一手信源
- [android.hardware.biometrics | API reference - Android Developers](https://developer.android.com/reference/android/hardware/biometrics/package-summary)
