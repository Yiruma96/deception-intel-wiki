# [事件] AOSP官方Android Protected Confirmation硬件级可信确认UI：TEE独占界面对悬浮窗叠加与无障碍劫持的终极抗性

- **追踪批次**：`Hop-157A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Android Protected Confirmation（2026-12-01更新）定义了由TEE硬件隔离接管屏幕与物理按键输入的可信确认UI机制，可直接免疫Android应用层悬浮窗叠加（Overlay）与无障碍模拟点击劫持，构成区分真硬件可信确认与恶意仿冒确认弹窗的核心端侧安全基线。

## 1. 机制与诱骗面综述

依据AOSP官方《Android Protected Confirmation》规范（2026-12-01更新）：当金融转账、数字签名或关键策略变更需要高置信度用户确认时，Android允许应用调用硬件支持的Protected Confirmation流程。该流程将确认文案交由可信执行环境（TEE）独立渲染并接管显示屏与物理按键（如电源键/音量键）输入，即便Android主操作系统内核或应用框架层已被恶意无障碍服务、全屏悬浮窗（`TYPE_APPLICATION_OVERLAY`）或录屏木马控制，恶意代码也无法篡改确认文本、遮挡画面或伪造用户点击，TEE仅在检测到真实物理按键确认后才使用硬件密钥对确认声明签名。在野银行木马与ATS自动转账木马面对此类防线时，常通过伪造外观相似的“系统安全确认窗”诱导用户在普通应用层点击“确认”或借机降级至传统短信/无障碍可劫持的确认通道。

## 2. 端侧四阶段交互链

1. 恶意金融木马在获取无障碍服务与悬浮窗权限后，监听受害者打开银行/支付应用并准备执行高额转账或绑定新设备 → 2. 若目标金融App未启用或被诱导降级绕过Protected Confirmation，木马通过`TYPE_APPLICATION_OVERLAY`叠加仿系统黑色高对比度确认弹窗，伪装为“硬件级安全核验，请点击确认” → 3. 受害者在视觉混淆下点击伪造按钮，实则触发底层透传点击或放行木马后台的`AccessibilityNodeInfo.performAction`自动提交大额转账 → 4. 若端侧检测到当前确认并非由TEE硬件按键链路触发，而是第三方进程叠加的普通WindowManager浮层，即可直接阻断该欺诈交互

## 3. 核心要点提炼

> Android Protected Confirmation依靠TEE独占显示与物理按键签名彻底免疫应用层Overlay与无障碍模拟点击，是评估高危确认界面防劫持能力与识别仿冒确认弹窗的黄金参照。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应检查高危金融与系统设置确认链路是否具备真实TEE签名态；HSDR需对非系统UID进程在金融/设置前台期间创建的仿“硬件确认/物理按键验证”全屏高对比度悬浮窗实施即时拦截与进程冻结；page-tagger与3B Agent应识别界面文案宣称“硬件安全确认”却要求触屏点击而非真实TEE通道的矛盾特征并告警。

## 5. 一手验证来源

- [Android Protected Confirmation | Android Open Source Project](https://source.android.com/docs/security/features/protected-confirmation)
