# [事件] AOSP官方Biometrics生物识别三级强度分级（Class 3与Class 2与Class 1）：BiometricPrompt与Keystore密钥绑定对抗伪生物弹窗

- **追踪批次**：`Hop-157A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Biometrics（2026-12-01更新）严格界定了Class 3（BIOMETRIC_STRONG）、Class 2（BIOMETRIC_WEAK）与Class 1（BIOMETRIC_CONVENIENCE）三档生物识别安全等级及BiometricPrompt系统弹窗边界，为识别恶意App伪造“指纹/人脸验证失败，请改输密码或开启无障碍”降级诱骗提供权威依据。

## 1. 机制与诱骗面综述

依据AOSP官方《Biometrics》规范（2026-12-01更新）：Android基于伪造接受率（SAR/IAR）与误识率将生物识别传感器划分为三级——Class 3（`BIOMETRIC_STRONG`）同时支持锁屏、`BiometricPrompt`及基于时间/单次操作的Android Keystore硬件密钥授权；Class 2（`BIOMETRIC_WEAK`）仅支持锁屏与`BiometricPrompt`但禁止集成Keystore加密密钥；Class 1（`BIOMETRIC_CONVENIENCE`）仅限锁屏解锁，严禁接入`BiometricPrompt`或Keystore。自Android 12起系统进一步提供`BiometricManager.Strings`规范化系统提示文案。在野钓鱼与高危权限木马常针对该机制实施“生物降级诱骗”：在用户习惯刷指纹/人脸的场景中，木马通过Overlay或自定义Activity伪造一个假的“指纹识别异常/生物验证已过期”弹窗，顺理成章诱导用户点击“切换密码验证”交出明文口令，或跳转“生物识别安全修复”页面骗取无障碍与设备管理器权限。

## 2. 端侧四阶段交互链

1. 恶意App在用户打开高频支付、钱包或企业办公应用瞬间，抢先绘制外观酷似系统`BiometricPrompt`底部卡片的仿冒指纹/人脸验证弹窗 → 2. 当用户将手指放在指纹区或注视屏幕时，伪造弹窗故意返回“生物识别传感器校验失败（错误码：设备安全策略已更新）” → 3. 假弹窗立即展示高对比度主按钮“改用主密码/锁屏PIN验证”或“前往设置开启安全辅助服务以重新绑定生物特征” → 4. 受害者在操作惯性下输入明文密码或顺着引导开启无障碍/设备管理器权限，导致密钥体系与终端控制权双双失守

## 3. 核心要点提炼

> AOSP生物识别分级强制由系统原生`BiometricPrompt`承载且Class 3直接绑定Keystore硬件密钥，任何第三方进程自绘仿指纹卡片并诱导降级输密码或开启无障碍服务的交互均属恶意诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需校验生物认证弹窗是否源自系统`BiometricPrompt`受托进程，阻断第三方应用绘制的仿指纹/人脸BottomSheet浮层；page-tagger与3B Agent应重点捕捉“指纹/人脸验证失败→引导改输密码或跳转无障碍/辅助修复”的异常降级话术链，及时拦截凭据窃取与权限提权。

## 5. 一手验证来源

- [Biometrics | Android Open Source Project](https://source.android.com/docs/security/features/biometric)
