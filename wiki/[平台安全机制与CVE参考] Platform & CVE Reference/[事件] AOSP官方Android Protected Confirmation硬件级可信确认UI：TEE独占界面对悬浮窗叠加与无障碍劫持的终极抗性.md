# [事件] AOSP官方Android Protected Confirmation硬件级可信确认UI：TEE独占界面对悬浮窗叠加与无障碍劫持的终极抗性

* **攻击类型**：高危交易确认界面劫持与仿冒硬件安全弹窗诱骗（利用 `TYPE_APPLICATION_OVERLAY` 悬浮窗覆盖与 `AccessibilityNodeInfo.performAction` 无障碍自动点击劫持传统应用层确认流，对抗 TEE `Trusted UI` 硬件可信确认防线）
* **活跃时间与地区**：2018 年（Android 9 / API level 28 起引入）至 2026 年 12 月持续维护（AOSP 2026 年 12 月 1 日文档更新） · 全球支持硬件可信确认的 Android 设备 · 覆盖基于 TEE 的 `ConfirmationUI` 与 `KeyMint`（原 `Keymaster`）`Tag::TRUSTED_CONFIRMATION_REQUIRED` 密钥授权体系
* **涉事软件与样本**：Android 系统硬件安全组件（`Android Protected Confirmation`、`Trusted UI`、`TEE`、`ConfirmationUI`、`KeyMint`/`Keymaster`、`Tag::TRUSTED_CONFIRMATION_REQUIRED`）；在野对抗方涉及具备悬浮窗（`TYPE_APPLICATION_OVERLAY`）与无障碍自动化点击能力的银行木马/自动转账木马（ATS）；本文档为 AOSP 官方安全机制规范基线，未挂载单一在野恶意样本或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：金融/高敏业务前置监控与确认通道降级探测

* **行为序列与强迫交互**：
  1. 已通过前期社工手段获取无障碍服务与悬浮窗权限的在野金融木马或自动转账木马（ATS），在后台持续监听前台窗口状态。
  2. 当受害者打开银行、数字钱包或关键策略配置应用并准备发起高额转账或绑定新设备时，恶意木马探测目标确认流是否接入硬件支持的 `Android Protected Confirmation`，并伺机寻找或诱导降级至可被应用层触控与无障碍接口干预的传统确认弹窗或短信确认通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用层 `TYPE_APPLICATION_OVERLAY` 仿冒“硬件确认”弹窗覆盖诱骗

* **行为序列与强迫交互**：
  1. 若目标金融应用未启用 `Android Protected Confirmation` 或被诱导走传统应用层确认路径，恶意木马立即利用 `TYPE_APPLICATION_OVERLAY` 在前台交易页上方叠加外观高度仿冒系统高对比度风格的假确认弹窗。
  2. 与官方 TEE 确认界面不同，伪造浮层往往在普通 Android 窗口框架层渲染，并引导受害者在屏幕触控区域直接点击“确认”按钮（或借由点击透传/遮罩误导用户完成授权），以掩盖真实转账要素或后台待执行的非法交易。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * （结合既有档案所述在野覆盖层仿冒模式）恶意木马通过全屏或高对比度悬浮窗向受害者展示伪造的系统确认卡片，谎称正在进行“硬件级安全核验，请点击确认”，诱导其在应用层触屏点击。

#### 阶段 3：TEE 独占 `Trusted UI` 与物理按键确认机制对比（阻断覆盖与合成手势）

* **行为序列与强迫交互**：
  1. 在正常启用 **Android Protected Confirmation**（支持 Android 9 / API level 28 及以上）的设备上，当应用调用高置信度交易确认时，系统并非在普通 OS 窗口栈渲染提示，而是由位于可信执行环境（TEE）内的两大核心组件接管：
     * **`ConfirmationUI`（TEE 应用）**：由 TEE 硬件隔离环境独立接管显示屏与物理按键输入，向用户呈现不可篡改的 `Trusted UI` 确认摘要（如下图官方示例界面：展示盾牌安全标识与标题 `Android Protected Confirmation`、明确交易声明 `You are going to transfer 4200 EUR to IBAN DE16533700240123456701`、补充说明 `This confirmation provides an extra layer of security for the action you're about to take.`，以及右侧指向物理电源键的提示 `Double-press power to confirm` 与 `Cancel`）。
     * **`KeyMint` 扩展（原 `Keymaster`）**：支持生成带有 `Tag::TRUSTED_CONFIRMATION_REQUIRED` 使用约束的硬件密钥；只有当用户真实按下物理按键完成确认后，`ConfirmationUI` 才生成密码学确认令牌（confirmation tokens）并传递给 `KeyMint`，最终由硬件密钥签名并把不可抵赖的授权声明传递至远端服务方。
  2. 即使 Android 主操作系统框架层或 Linux 内核已被恶意无障碍服务、录屏木马或悬浮窗代码攻破，攻击者也无法在 `Trusted UI` 激活期间篡改显示文案、叠加遮挡层或通过 `AccessibilityNodeInfo.performAction` 注入触屏合成点击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（注：下图中 `Android Protected Confirmation` 及 `Double-press power to confirm` 等文案均为 AOSP 官方 TEE 可信 UI 真实界面文本，非施害方话术）。

![阶段 3 实景（报告原图）：AOSP 官方 Android Protected Confirmation 硬件可信确认 UI 界面（TEE 渲染转账声明与电源键双击物理确认提示）](../assets/report_screenshots/p1_perm/source-android-com-513af58297_b7c0566f.png)

#### 阶段 4：未受 TEE 保护路径下的后台自动转账收割与端侧校验边界

* **行为序列与强迫交互**：
  1. 当用户处于未受 `Trusted UI` 保护的普通应用层确认页并被阶段 2 的伪造弹窗欺骗点击后，木马随即利用后台持有的无障碍服务调用 `AccessibilityNodeInfo.performAction` 自动填写收款方与金额并提交转账，完成资金盗刷。
  2. 相反，对于绑定 `Tag::TRUSTED_CONFIRMATION_REQUIRED` 密钥且经由物理按键触发的确认流，因恶意代码无法伪造 TEE `ConfirmationUI` 签发的密码学确认令牌，任何无障碍自动化点击或假悬浮窗均无法完成远端高敏交易签名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Protected Confirmation | Android Open Source Project](https://source.android.com/docs/security/features/protected-confirmation)
