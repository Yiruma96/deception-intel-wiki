# [事件] MITRE ATT&CK Android 阻止应用卸载技术规范（2026-05 更新）：无障碍全局操作与设备管理器防卸载机制

* **攻击类型**：MITRE ATT&CK 战术类别为 Defense Evasion（防御规避），父技术类别为 Impair Defenses（削弱防御）；通过滥用设备管理权限或无障碍服务阻断用户卸载恶意应用。
* **活跃时间与地区**：规范创建于 2022-04-01，最后更新于 2026-05-12（v1.2）；适用平台为 Android（全球范围）。原文收录 9 个恶意软件家族实证案例，未披露具体发案数或涉案金额。
* **涉事软件与样本**：
  * 恶意家族（原文披露）：`Anubis`、`Chameleon`、`Crocodilus`、`FluBot`、`GodFather`、`Gustuff`、`Mandrake`、`OBAD`、`S.O.V.A.`（原文未披露包名、签名证书或样本哈希，无本地样本归档）。
  * 涉事机制与系统接口：Android 设备管理 API（Device Administration API / `DevicePolicyManager`）、无障碍服务（Accessibility APIs）及全局操作接口 `performGlobalAction(int)`（包含 `GLOBAL_ACTION_HOME` 与 `GLOBAL_ACTION_BACK`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备管理或无障碍权限获取

* **行为序列与强迫交互**：
  1. 恶意软件诱导用户激活 Android 设备管理员（Device Administrator）权限或开启无障碍服务，获取系统级配置约束或界面控制能力。
  2. 在早期 Android 版本中，启用设备管理器的应用无法直接卸载，必须先由用户显式停用管理权限（较新 Android 版本已改进为支持一步停用并卸载）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：设置界面监测与强制交互拦截

* **行为序列与强迫交互**：
  1. 当受害者尝试卸载恶意应用并进入系统设置或卸载确认弹窗时，已获取无障碍权限的样本（如 `Chameleon`、`FluBot`、`GodFather`、`Anubis`、`Gustuff`、`S.O.V.A.`）会实时监测当前界面状态。
  2. 检测到卸载确认框或应用管理界面后，木马调用 `performGlobalAction(int)` 执行全局操作——传入 `GLOBAL_ACTION_HOME` 将用户直接踢回主屏幕，或传入 `GLOBAL_ACTION_BACK` 模拟返回键关闭卸载对话框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：常规卸载阻断与防御处置

* **行为序列与强迫交互**：
  1. 结合设备管理器防卸载限制（如 `Mandrake`、`OBAD`）与无障碍全局动作的持续阻断，恶意应用在常规运行模式下阻止用户完成清理。
  2. 防御侧可通过企业管理策略（`DevicePolicyManager.setPermittedAccessibilityServices`）限定允许启用无障碍的应用白名单、推动设备升级至较新 Android 版本、监测包管理或卸载界面处于前台时触发的异常全局返回/回桌面操作，并指导受影响用户重启进入安全模式（Safe Mode）卸载顽固应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Impair Defenses: Prevent Application Removal, Sub-technique T1629.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1629/001)
