# [事件] Android Enterprise工作资料按应用分流VpnService接口与setPermittedCrossProfileNotificationListeners跨空间通知隔离机制案

* **攻击类型**：高危权限诱导 · BYOD 个人空间诱导开启跨资料通知监听权（`NotificationListenerService`）窃取工作空间 MFA 通知，及滥用按应用分流 `VpnService` 豁免自身并黑洞阻断安全服务流量
* **活跃时间与地区**：2026-08 · 全球 Android Enterprise 企业 BYOD（自携设备）办公终端 · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：机制规范映射 BYOD 个人空间（Personal Profile）中伪装为智能手表表盘助手或网络工具的恶意 APK 及银行木马；涉及核心系统接口与企业策略：`NotificationListenerService`（跨资料通知镜像/读取）、`DevicePolicyManager.setPermittedCrossProfileNotificationListeners`（企业 MDM/EMM 跨空间通知监听白名单控制）、`VpnService`、`VpnService.Builder.addAllowedApplication()`、`VpnService.Builder.addDisallowedApplication()`、Always-on VPN、Lockdown mode（含 Android 10+ Lockdown exemptions 与 Android 17+ System VPN app exclusion），以及受冲击目标安全组件 `Google Play Protect`；未披露具体恶意样本包名、开发者、签名证书或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与个人空间投递（伪装伴侣应用或网络工具）

* **行为序列与强迫交互**：
  1. 攻击者瞄准同时挂载了企业 Work Profile 的 BYOD 员工个人空间（Personal Profile），投递伪装为智能手表表盘助手、伴侣同步组件或网络实用工具的恶意 APK。
  2. 攻击者借助手表通知同步或网络优化等日常功能借口，降低员工对个人空间安装普通第三方应用的防备心理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 2：端内诱导开启高危权限（通知读取权与 `VpnService` 隧道）

* **行为序列与强迫交互**：
  1. 恶意伴侣应用引导受害者在个人空间开启系统“通知使用权”（`NotificationListenerService`）；在正常 Android 生态中，智能手表同步或车载 Android Auto 等伴侣应用依赖该接口实现跨空间通知镜像。
  2. 恶意网络工具或银行木马则诱导受害者授予 `VpnService` 本地 VPN 隧道权限，使其接管端侧路由配置能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 3：跨空间 MFA 截获与按应用分流黑洞对抗

* **行为序列与强迫交互**：
  1. **跨空间通知窃密路径**：若企业 MDM/EMM 未显式调用 `DevicePolicyManager.setPermittedCrossProfileNotificationListeners` 锁死跨空间通知监听白名单，个人空间内被诱导授权的恶意 `NotificationListenerService` 将越过双空间默认预期，尝试探测并收集来自工作资料（Work Profile）的受保护通知，包括企业即时通讯消息与 SSO/MFA 动态口令验证码。
  2. **按应用 VPN 分流豁免路径**：依据 Android Enterprise 架构机制，按应用分流 VPN（Per-app VPN，单一隧道选择性路由）并非由 EMM 内核直接强制，而是完全交由 VPN 应用自身调用 `VpnService.Builder.addAllowedApplication()` 或 `VpnService.Builder.addDisallowedApplication()` 执行。银行木马在个人端滥用 `addDisallowedApplication()` 原语，将自身包名与 C2 通信排除在监控隧道之外，同时将 `Google Play Protect` 等安全检测组件的流量引导至黑洞以阻断云端防护与查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 4：BYOD 个人侧失陷向企业工作空间横向蔓延

* **行为序列与强迫交互**：
  1. 攻击者利用跨空间截获的企业 MFA 验证码与登录通知突破企业身份认证，实现从 BYOD 个人空间失陷向企业受管空间的横向渗透。
  2. 若企业侧未在工作资料中部署独立的托管 VPN 通道（结合 Always-on VPN 与 Lockdown mode 策略）并执行严格的 `setPermittedCrossProfileNotificationListeners` 零信任白名单限制，企业数据隔离边界将持续暴露在个人侧恶意应用的跨界探测之下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Enterprise Architecture: Per-App VpnService Builder Filtering & setPermittedCrossProfileNotificationListeners Controls - Jason Bayton](https://bayton.org/android/android-enterprise-faq)
