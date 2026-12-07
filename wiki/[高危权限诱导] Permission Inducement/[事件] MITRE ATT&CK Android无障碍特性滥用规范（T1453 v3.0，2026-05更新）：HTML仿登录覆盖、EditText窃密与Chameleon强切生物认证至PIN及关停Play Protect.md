# [事件] MITRE ATT&CK Android无障碍特性滥用规范（T1453 v3.0，2026-05更新）：HTML仿登录覆盖、EditText窃密与Chameleon强切生物认证至PIN及关停Play Protect

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动技术规范T1453 v3.0（Abuse Accessibility Features）系统梳理Android无障碍滥用全貌：HTML对象高仿登录覆盖、EditText输入监听窃密，以及Chameleon借无障碍强行将生物识别降级为PIN、自动批复权限、阻止卸载与关闭Play Protect的经典L3/L4链路（A1+A5）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Abuse Accessibility Features (T1453, v3.0)》（2026年5月12日更新）：Android无障碍特性原本服务于残障辅助（如字体缩放、色彩对比与Action Blocks），但已被攻击者系统化武器化为两大凭据收割模式——（1）叠加HTML仿冒登录界面诱导用户输入银行/钱包账密；（2）监听`EditText`文本字段变动静默记录击键。规范重点收录了Anubis、Chameleon与CherryBlos的典型程序化行为：其中Chameleon在骗取无障碍授权后，主动干预系统设置将受害者的指纹/人脸生物认证强制降级切换为PIN认证以便后续窃取锁屏PIN，并同步自动授予额外高危权限、封锁应用卸载与关停Google Play Protect。

## 2. 端侧四阶段交互链

1. 恶意App以辅助工具或假官方应用名义诱导受害者进入系统设置开启无障碍服务（`T1453`） → 2. 获权后木马如Chameleon般自动进入安全设置将生物识别降级切换为PIN码，并静默点击放行悬浮窗、短信等高危权限且关闭Play Protect → 3. 受害者打开金融或钱包应用（如CherryBlos瞄准加密钱包）瞬间，恶意无障碍服务覆盖高仿HTML登录页或监听`EditText`实时截获凭据 → 4. 当受害者尝试卸载时，无障碍服务自动拦截设置页点击以维持长期驻留

## 3. 核心要点提炼

> MITRE `T1453` v3.0凸显了“借无障碍强制将生物认证降级为PIN + 关停Play Protect + HTML登录覆盖”这一高危L3/L4自演化链条。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需对非白名单无障碍服务尝试操作“安全与生物识别设置”“Google Play Protect开关”与“应用卸载页”的自动化点击实施零容忍熔断；SG应对具备无障碍服务且包含大量金融HTML模板的APK静态阻断。

## 5. 一手验证来源

- [Abuse Accessibility Features, Technique T1453 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1453/)
