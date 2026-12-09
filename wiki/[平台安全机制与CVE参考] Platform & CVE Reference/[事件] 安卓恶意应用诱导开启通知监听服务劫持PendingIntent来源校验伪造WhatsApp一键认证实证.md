# [事件] 安卓恶意应用诱导开启通知监听服务劫持PendingIntent来源校验伪造WhatsApp一键认证实证

* **攻击类型**：高危权限诱导 · 通知访问权限滥用与跨应用 SDK 身份伪造
* **活跃时间与地区**：2026 年 3 月学术实证披露（涉及 2024–2026 年生产 SDK 鉴权范式，Meta 计划于 2026 年 4 月 15 日正式弃用 WhatsApp 的 `PendingIntent` 握手认证） · 全球 Android 生态（超 93% 移动应用集成第三方 SDK，约 90% 活跃设备运行 Android 12+，用户日均接收约 46 条通知且 91% 开启通知；Android 14 / Pixel 7 实证测试中对缺陷 SDK 攻击成功率达 50/50 即 100%，三层防御架构拦截率达 100%）
* **涉事软件与样本**：
  * 生产生态受影响认证模式：WhatsApp 一键/零点击认证（`com.whatsapp`、`com.whatsapp.w4b`、`OtpErrorReceiver`）、Alibaba Cloud ChatApp、Webex Connect、YCloud 等商业消息 SDK 文档范式，以及 Chromium `IntentHandler`、Termux 插件架构与 AOSP `MediaButtonReceiverHolder` 中类似的 `getCreatorPackage()` 校验逻辑；
  * 实证验证环境（合成样本）：`com.poc.partner`（模拟合作方应用）、`com.poc.vulnerable.sdk`（缺陷 SDK 服务端）、`com.poc.attacker`（具备 NLS 权限的攻击应用）、`com.poc.secure.sdk`（防护服务端），论文场景化名 Amplifier / MyBeats（`com.mybeats.app`）；
  * 关联在野 NLS 滥用背景家族：Tria Stealer（2.5 年内产生超 107,000 个样本）、Aberebot、OtpSteal、S.O.V.A.、SpyNote；
  * 核心权限与接口：`NotificationListenerService`（NLS）、`PendingIntent.getCreatorPackage()`、`FLAG_IMMUTABLE`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导授予通知使用权（NLS）

* **行为序列与强迫交互**：
  1. 攻击者将恶意应用伪装为常见实用工具（如通知管理、自动化或辅助工具），通过正规商店或侧载分发至受害者设备，无需 Root 或系统漏洞。
  2. 应用在系统设置中诱导用户手动勾选开启 `NotificationListenerService`（通知使用权）；即使在 Android 15 扩展「受限设置（Restricted Settings）」后，通过应用商店上架的恶意应用仍可直接获取完整 NLS 能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：静默截获合法合作方通知中的 PendingIntent 句柄

* **行为序列与强迫交互**：
  1. 攻击应用注册 NLS 服务后，在后台持续接收全机所有应用发布的状态栏通知回调，获取完整通知对象。
  2. 当目标合法合作方应用发布任意可点击通知（如播放状态、下载进度等常规推送）时，攻击应用直接提取其中携带原始创建者身份的 `PendingIntent` 引用并缓存。
  3. 即使 Android 15 对敏感通知文本实施 OTP 遮蔽（`RECEIVE_SENSITIVE_NOTIFICATIONS`），通知中嵌入的 `PendingIntent` 句柄本身仍未受阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：重放令牌触发来源混淆与 SDK 鉴权绕过

* **行为序列与强迫交互**：
  1. 攻击应用集成公开或可获取的跨应用平台 SDK，直接调用平台导出的跨进程服务接口，将截获的合法合作方 `PendingIntent` 作为身份凭证随攻击者控制的业务负载一并提交。
  2. 平台服务调用 `PendingIntent.getCreatorPackage()` 仅校验令牌创建者包名而非当前提交者进程身份，误将攻击应用识别为白名单合作方并通过鉴权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：冒充合作方身份执行特权业务操作

* **行为序列与强迫交互**：
  1. 鉴权绕过后，攻击应用借用合法合作方的品牌身份与平台配额，执行内容发布、支付发起或类似 WhatsApp 一键登录/身份联合等高敏跨应用操作。
  2. 若新兴端侧 AI 跨应用服务沿用此类弱 IPC 鉴权，攻击者还可进一步冒充合作方消耗推理配额、访问生物特征业务或实施模型提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **来源混淆（Provenance Confusion）机制本质**：`PendingIntent.getCreatorPackage()` 仅证明令牌由谁创建，无法证明由谁提交。由于 `PendingIntent` 对接收方不透明（不存在公开 API 读取其内部封装的 Intent 附加数据），业务内容必须作为独立参数传递，导致「身份令牌」与「业务载荷」分离；Android 12 强制要求的 `FLAG_IMMUTABLE` 仅防止篡改令牌内容，无法阻止第三方进程持有并重放该令牌。
* **系统性防御架构**：评估八类 Android IPC 鉴权机制后，唯有采用三层纵深架构可从根本消除来源混淆：
  1. **内核级调用方身份校验**：改用 Bound Service IPC，在服务事务入口通过 Linux 内核维护的 `Binder.getCallingUid()` 解析实际调用进程包名（端侧开销 < 1 ms），消除应用层令牌伪造空间；
  2. **签名证书校验**：通过 `PackageManager.hasSigningCertificate()` 校验调用方签名证书摘要，阻断同包名侧载仿冒；
  3. **服务端三元组核验**：由服务端独立核验 `(packageName, certHash, client_id)` 并结合宿主应用完整性校验，实现合作方动态准入与即时吊销。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exploiting PendingIntent Provenance Confusion via NotificationListenerService to Spoof Android SDK Authentication](https://arxiv.org/pdf/2603.02539)
