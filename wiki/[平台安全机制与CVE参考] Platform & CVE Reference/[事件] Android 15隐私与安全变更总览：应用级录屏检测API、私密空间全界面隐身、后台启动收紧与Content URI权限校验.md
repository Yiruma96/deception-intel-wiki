# [事件] Android 15隐私与安全变更总览：应用级录屏检测API、私密空间全界面隐身、后台启动收紧与Content URI权限校验

* **攻击类型**：高危权限诱导与屏幕共享反制机制 · 针对远程录屏窃密（`MediaProjection`）、后台钓鱼拉起、Intent 模糊劫持、低版本绕过侧载与 Content URI 越权访问的 Android 15 系统级安全与隐私强化特性
* **活跃时间与地区**：Android 15（API 级别 35）及 Android 15 QPR1 发布周期（本篇信源归档于 2026 年 12 月） · 全球 · 覆盖面向 Android 15 设备的所有应用及以 Android 15+ 为目标平台的应用生态
* **涉事软件与样本**：涉及关键安全特性、API 与系统限制：`Screen recording detection`（应用级录屏检测 API）、`Partial screen sharing`（基于 `MediaProjection` 回调的局部屏幕共享，最初于 Android 14 QPR2 启用）、Android 15 QPR1 媒体投影状态栏指示器与锁屏自动停止机制、`Private space`（私密空间）、`FLAG_STOPPED` 停用状态强化、最低可安装目标 API 级别限制（`targetSdkVersion < 24` 禁止安装）、`UriRelativeFilterGroup` / `UriRelativeFilter`、`Secured background activity launches`、`Safer intents`、`Permission checks on content URIs`、`Credential Manager`（集成生物识别提示与自动填充）、`E2eeContactKeysManager`；官方特性总览未披露特定恶意家族、包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：屏幕共享/录屏诱导窃密与实时检测反制

* **行为序列与强迫交互**：
  1. 在远程协助类与屏幕共享类诈骗中，攻击者常诱导受害者开启全屏录屏或投屏会话（基于 `MediaProjection`），随后要求受害者打开手机银行、钱包或认证界面以窥探余额、密码及验证码。
  2. Android 15 正式向应用开放 **Screen recording detection（录屏检测）** API，使金融、支付或高敏应用能够在自身界面被录屏或共享的瞬间主动感知状态变化并采取遮罩或风险提示措施。
  3. 配合 **Partial screen sharing（局部屏幕共享）**（最初在 Android 14 QPR2 启用），用户可仅共享或录制单个应用窗口而非整个设备屏幕，且应用可通过 `MediaProjection` 回调自定义局部共享体验，阻断跨窗口窥探其他敏感 App。
  4. 在 Android 15 QPR1 中，系统进一步在状态栏加入显著的媒体投影指示器（覆盖屏幕共享、投屏与录屏），为用户提供清晰的持续感知与一键停止入口；同时，**当设备屏幕锁定时，正在进行的媒体投影会自动停止**，切断息屏后持续录屏的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：敏感应用隔离与私密空间（Private space）全界面隐身

* **行为序列与强迫交互**：
  1. 恶意软件或物理/同屏窥视场景下，攻击者往往会扫描设备已安装应用列表、最近任务快照、系统通知或设置界面，以定位受害者的银行、加密钱包或隐私通讯工具。
  2. Android 15 引入 **Private space（私密空间）**，允许用户在设备上创建受额外一层身份验证保护的独立空间以存放敏感应用。
  3. 存放于私密空间内的应用在启动器（Launcher）中位于独立容器内；一旦私密空间处于锁定状态，其中的应用将从最近任务视图（recents view）、通知栏、系统设置以及设备中其他应用的可见性范围内彻底隐藏。
  4. 对于依赖常规应用可见性机制交互的辅助工具或第三方应用，均需遵循私密空间的受限可见性规则，无法在锁定态下随意探测或诱导跳转私密空间内的高敏应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：老旧低版本木马安装拦截与强停状态（`FLAG_STOPPED`）全量挂起任务清除

* **行为序列与强迫交互**：
  1. 部分恶意软件长期刻意将 `targetSdkVersion` 压低至过旧的 API 级别，以规避现代 Android 系统的权限模型与后台限制。Android 15 将最低可安装目标 API 级别明确收紧：凡 `targetSdkVersion` 低于 `24` 的应用均**无法在设备上安装**。
  2. 此外，针对用户主动强行停止（进入 `FLAG_STOPPED` 状态）的恶意或异常应用，Android 15 强化了停用状态生命周期管控：应用仅能通过用户的直接或间接主动操作脱离 `FLAG_STOPPED` 状态。
  3. 除既有广播唤醒限制外，系统在应用进入 `FLAG_STOPPED` 状态时还会**直接取消其全部 `PendingIntent`**，彻底粉碎后台恶意组件借预先埋设的延迟或定时 `PendingIntent` 在被强停后重新自启复活的路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台 Activity 劫持封堵、精准 `Intent` 匹配与 `Content URI` 权限校验

* **行为序列与强迫交互**：
  1. 针对恶意后台应用借特权拉起其他应用至前台、提升自身权限或实施覆盖钓鱼的行为，Android 15（针对目标平台 15+ 应用）进一步强化了 **Secured background activity launches（受保护的后台 Activity 启动）** 限制。
  2. 在组件间通信安全层面，Android 15 引入 **Safer intents（更安全的 Intent）**：面向 Android 15 的应用在发往特定组件的 Intent 中必须准确匹配目标组件的 `intent-filter` 规范，且**不带 action 的 Intent 将不再匹配任何 `intent-filter`**；同时新增 `UriRelativeFilterGroup` 与 `UriRelativeFilter`，支持针对 URL 查询参数、URL 片段以及拦截/排除规则的精细化 Intent 解析校验。
  3. 在文件与数据共享层面，Android 15 新增了一组用于对 **Content URI 执行权限检查** 的 API，防止应用在跨组件传递 `content://` URI 时发生隐式越权泄露；在认证交互层面，`Credential Manager` 将生物识别提示原生整合进凭据创建与登录流程，并与自动填充（autofill）及特定用户名/密码视图字段绑定，同时提供 `E2eeContactKeysManager` 辅助端到端加密密钥管理，降低钓鱼劫持凭据与伪造弹窗的空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 15 features and changes list - Android Developers](https://developer.android.com/about/versions/15/summary)
