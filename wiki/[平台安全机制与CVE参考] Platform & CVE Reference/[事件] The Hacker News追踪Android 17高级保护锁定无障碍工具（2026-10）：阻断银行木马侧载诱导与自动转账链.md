# [事件] The Hacker News 追踪 Android 17 高级保护锁定无障碍工具（2026-10）：阻断银行木马侧载诱导与自动转账链

* **攻击类型**：高危权限诱导与端侧金融欺诈（Android 无障碍服务滥用、覆盖层钓鱼与免 Root 自动转账）
* **活跃时间与地区**：2026 年 10 月 2 日披露（Android 17 正式能力发布） · 全球 Android 移动银行与端侧防护生态
* **涉事软件与样本**：系统框架 `AccessibilityService API`、`Android Advanced Protection`、`accessibilityDataSensitive` 视图保护标记，以及配套防护模块 `Intrusion Logging`、`USB Protection`、`Disable WebGPU`、`Failed Authentication Lock` 与 `View Supporting Apps`；原文聚焦银行木马与间谍软件共性攻击链，未披露具体单一恶意包名或样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社会工程诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 移动银行木马与间谍软件长期以 `AccessibilityService API` 为免 Root 接管设备的主通道。
  2. 攻击者通过社会工程借口欺骗受害者为恶意应用开启无障碍服务，使原本面向残障人士（如屏幕阅读器、语音控制）的辅助能力被转化为端侧控制入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：界面劫持、覆盖层凭据窃取与权限自批

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，恶意程序在后台持续拦截界面事件并读取屏幕敏感信息。
  2. 恶意应用可在合法应用上方绘制虚假登录覆盖层并记录击键，同时自动点击授权弹窗为自身授予更多高敏权限或安装其他恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：自动化欺诈转账与防卸载阻断

* **行为序列与强迫交互**：
  1. 借助代用户操作其他应用的无障碍能力，木马程序化操控已安装的合法金融客户端，直接发起未授权资金转账。
  2. 当受害者尝试移除异常应用时，木马滥用界面拦截能力阻断卸载流程，延长驻留时间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Android 17 高级保护系统级锁定与多层防线

* **行为序列与强迫交互**：
  1. 在 Android 17 中启用 **Advanced Protection** 后，系统自动将 `AccessibilityService` 权限唯一锁定至经认证的「无障碍工具（Accessibility Tools）」类别；试图开启非认证应用无障碍开关时，界面将弹出 `Restricted by Advanced Protection` 阻断提示。
  2. 该机制与 Google 既有防线（禁止侧载应用启用无障碍、通话中阻断关闭 Play Protect/侧载/授予无障碍、视图级 `accessibilityDataSensitive` 敏感标记）形成纵深防护，并叠加 `Intrusion Logging` 持久化取证日志、USB 防护、禁用 WebGPU 与认证失败锁机等加固项。
  3. 业务开发者可感知高级保护开启态以自动启用强化防护，用户亦可通过 `View Supporting Apps` 查看读取过该状态的应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体话术。

![阶段 4 实景（报告原图）：Android 17 高级保护拦截无障碍设置弹窗（Restricted by Advanced Protection）与入侵日志（Intrusion logging）配置界面](../assets/report_screenshots/p1_perm/thehackernews-com-5a9c1aeb91_451fef22.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 17 Advanced Protection Locks Accessibility Services to Verified Accessibility Tools - The Hacker News](https://thehackernews.com/2026/10/android-17-advanced-protection-locks.html)
