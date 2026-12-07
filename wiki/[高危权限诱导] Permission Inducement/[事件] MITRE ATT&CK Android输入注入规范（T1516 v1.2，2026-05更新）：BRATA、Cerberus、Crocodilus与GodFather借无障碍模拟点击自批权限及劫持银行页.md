# [事件] MITRE ATT&CK Android输入注入规范（T1516 v1.2，2026-05更新）：BRATA、Cerberus、Crocodilus与GodFather借无障碍模拟点击自批权限及劫持银行页

- **追踪批次**：`Hop-166A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动技术规范T1516 v1.2（Input Injection）详述Android无障碍API三大输入注入原语（模拟屏幕点击/滑动、注入GLOBAL_ACTION_BACK等全局按键、向输入框代填文本），并归档BRATA、Cerberus、Crocodilus、Ginp与GodFather借输入注入免交互自批权限、抢占默认短信及重定向至StubActivity钓鱼页的L3/L4实战链（A1）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Input Injection (T1516, v1.2)》（2026年5月12日更新）：Android无障碍服务的输入注入能力一旦落入木马之手，便从辅助残障人士的工具演变为完全免人工交互的自动化提权与盗刷引擎。规范归纳了三类核心注入动作及其在野代表：（1）模拟点击与上下左右滑动（如BRATA、Cerberus、Crocodilus用于静默点击系统弹窗“允许”自批剩余高危权限，Ginp用于自动将自身设为默认短信应用）；（2）注入全局动作（`GLOBAL_ACTION_BACK`/`HOME`阻断卸载与返回）；（3）向金融输入框直接填充转账金额与收款账号，或如GodFather般在受害者打开正版银行App瞬间将其无缝重定向至恶意`StubActivity`钓鱼界面。

## 2. 端侧四阶段交互链

1. 恶意App先通过社工话术骗取唯一的Android无障碍服务开关 → 2. 获权后木马连续拉起短信、悬浮窗、设备管理或默认短信系统确认框，同时借`T1516`输入注入毫秒级代点“允许/设为默认”完成零人工交互提权 → 3. 当受害者打开正版支付或网银App时，木马借无障碍将其重定向至伪造`StubActivity`或直接在真实页面注入收款人与金额文本 → 4. 恶意输入注入自动点击确认转账，全过程可在黑屏或假升级遮罩下静默完成

## 3. 核心要点提炼

> 输入注入（`T1516`）是A1无障碍木马从L2诱权跃迁至L3自批权限与L4自动盗刷的核心引擎，识别非硬件触摸来源的权限确认与转账点击是端侧破局关键。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应在系统权限审批对话框、默认角色切换弹窗及金融转账确认页严格校验输入事件源（拦截非物理触摸屏触发的`AccessibilityService`注入点击与文本填充）；SG需对非辅具白名单且调用`dispatchGesture`/`ACTION_SET_TEXT`的APK标高危。

## 5. 一手验证来源

- [Input Injection, Technique T1516 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1516/)
