# [事件] MITRE ATT&CK移动输入捕获规范（T1417与T1417.001）：第三方输入法与无障碍TYPE_VIEW_TEXT_CHANGED击键窃取及EMM白名单防护

- **追踪批次**：`Hop-163A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK移动技术规范T1417（Input Capture）与T1417.001（Keylogging）系统定义了移动端两大核心击键与凭据捕获诱权路径——伪装第三方输入法诱导切换键盘（A5）与注册AccessibilityService监听TYPE_VIEW_TEXT_CHANGED事件（A1），并明确企业EMM调用DevicePolicyManager.setPermittedAccessibilityServices白名单收敛方案。

## 1. 机制与诱骗面综述

综合MITRE ATT&CK《Input Capture (T1417)》与《Keylogging (T1417.001)》技术规范：移动恶意软件捕获用户账号密码与锁屏PIN主要依赖两类需用户显式交互授权的高危机制——其一，伪装为个性化皮肤/快捷短语第三方输入法诱导用户在系统设置中启用并切换为默认键盘；其二，注册`AccessibilityService`重写`onAccessibilityEvent()`并监听`AccessibilityEvent.TYPE_VIEW_TEXT_CHANGED`（覆盖BRATA、Crocodilus、DocSwap、Drinik、EventBot、GodFather、Gustuff、KoSpy、SharkBot等主流家族），在用户逐字输入密码、卡号与聊天内容时实时截获文本，或配合`T1417.002`（GUI Input Capture）弹出仿冒系统对话框套取凭据。规范明确建议企业端使用`DevicePolicyManager.setPermittedAccessibilityServices`与Knox第三方输入法白名单从源头收口。

## 2. 端侧四阶段交互链

1. 恶意App伪装为“酷炫主题输入法”或“系统省电辅助工具”，在启动向导中诱导用户启用第三方输入法或开启无障碍服务 → 2. 获权后，恶意无障碍服务持续监听`TYPE_VIEW_TEXT_CHANGED`事件（或恶意输入法直接承接全部按键），无感记录受害者在银行、钱包与聊天软件中输入的所有字符 → 3. 针对受密码隐藏属性保护的界面，恶意程序进一步叠加`T1417.002`仿冒GUI登录/锁屏对话框补全明文密码 → 4. 窃取的击键序列连同目标应用包名与时间戳被打包回传C2用于账户接管

## 3. 核心要点提炼

> 监听`TYPE_VIEW_TEXT_CHANGED`的无障碍击键记录与仿冒第三方输入法是MITRE `T1417`体系下最普遍的A1/A5凭据窃取双引擎，需以白名单策略与敏感输入隔离双管齐下。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态分析中精准标记监听`TYPE_VIEW_TEXT_CHANGED`且具备网络外传能力的非辅具无障碍服务；HSDR需在金融密码输入框强制切换至系统安全键盘并阻断非白名单无障碍服务读取文本变更事件；企业设备应落地`DevicePolicyManager.setPermittedAccessibilityServices`显式白名单。

## 5. 一手验证来源

- [Input Capture, Technique T1417 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1417/)
- [Input Capture: Keylogging, Sub-technique T1417.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1417/001/)
