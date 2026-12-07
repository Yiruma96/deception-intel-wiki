# [事件] MITRE ATT&CK Android阻止应用卸载规范（T1629.001）：无障碍performGlobalAction强制返回桌面与Device Admin封锁卸载及DET0598检测

- **追踪批次**：`Hop-165A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK移动子技术规范T1629.001（Impair Defenses: Prevent Application Removal）精准剖析Android银行木马（Anubis、Chameleon、Crocodilus、FluBot、GodFather、Gustuff、Mandrake、S.O.V.A.）在骗取无障碍或设备管理权限后调用performGlobalAction(GLOBAL_ACTION_HOME=2 / GLOBAL_ACTION_BACK=1)强行踢出设置卸载页的持久化对抗机制及DET0598/AN1644检测模型（A1+A3）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Impair Defenses: Prevent Application Removal (T1629.001)》规范：恶意Android应用在完成高危权限诱导后，会立即部署双层防卸载防线以阻止受害者自救清理——其一，借设备管理员权限（Device Admin，如Mandrake、OBAD）使系统卸载按钮置灰失效；其二，借无障碍服务监听系统设置包名，一旦检测到受害者点开本应用的“应用信息”“卸载”或“取消激活设备管理器”页面，立即调用`performGlobalAction(2)`（`GLOBAL_ACTION_HOME`，强行踢回主屏幕）或`performGlobalAction(1)`（`GLOBAL_ACTION_BACK`，连续模拟返回键退出，覆盖Anubis、Chameleon、Crocodilus、FluBot、GodFather、Gustuff与S.O.V.A.）。规范强调企业需以`DevicePolicyManager.setPermittedAccessibilityServices`收敛白名单，并教育用户通过安全模式（Safe Mode）卸载顽固木马。

## 2. 端侧四阶段交互链

1. 恶意App骗取Android无障碍服务或设备管理器权限后，立即在后台注册对系统设置（`com.android.settings`）及卸载确认界面的节点监听 → 2. 受害者察觉异常（如手机卡顿、陌生扣款或耗电飙升）试图进入设置关闭无障碍或卸载该App → 3. 进入目标设置页的毫秒瞬间，木马连续调用`performGlobalAction(GLOBAL_ACTION_HOME)`或`GLOBAL_ACTION_BACK`强行将用户弹出至桌面 → 4. 受害者在常规模式下完全无法触达卸载按钮，只能被迫重启进入安全模式或借助端侧HSDR强力解绑才能清除

## 3. 核心要点提炼

> 无障碍服务在系统设置卸载页高频调用`performGlobalAction(GLOBAL_ACTION_HOME / BACK)`是A1银行木马最典型的防卸载自保指纹，可直接触发端侧熔断回收权限。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应在系统设置与应用管理前台期间严密监测非系统无障碍服务调用`performGlobalAction(1/2)`拦截用户退出或卸载操作的异常行为，发现即强制挂起该无障碍服务并开放一键安全卸载通道；企业设备应部署`setPermittedAccessibilityServices`白名单。

## 5. 一手验证来源

- [Impair Defenses: Prevent Application Removal, Sub-technique T1629.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1629/001/)
