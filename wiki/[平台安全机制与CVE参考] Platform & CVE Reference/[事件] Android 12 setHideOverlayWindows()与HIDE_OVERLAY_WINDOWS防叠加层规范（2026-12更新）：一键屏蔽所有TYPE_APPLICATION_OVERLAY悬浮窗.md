# [事件] Android 12 setHideOverlayWindows()与HIDE_OVERLAY_WINDOWS防叠加层规范（2026-12更新）：一键屏蔽所有TYPE_APPLICATION_OVERLAY悬浮窗

* **攻击类型**：系统级防覆盖钓鱼（Overlay Attack）与敏感窗口保护规范（通过 `HIDE_OVERLAY_WINDOWS` 与 `setHideOverlayWindows()` 压制第三方 `TYPE_APPLICATION_OVERLAY` 悬浮窗叠加）
* **活跃时间与地区**：2026-12-02 更新核验（对应 Android 12 / API 级别 31 平台安全机制） · 全球范围
* **涉事软件与样本**：Android 12（API 级别 31）窗口安全框架；核心防御与关联接口包括 `HIDE_OVERLAY_WINDOWS`、`setHideOverlayWindows(true)`、`SYSTEM_ALERT_WINDOW`、`TYPE_APPLICATION_OVERLAY`、隐私信息中心（Privacy dashboard）、`knownCerts` / `knownSigner`、`setDevicePropertiesAttestationIncluded()`、`Notification.Action.Builder.setAuthenticationRequired()`、`BiometricManager.Strings`、`AssociationRequest.Builder.setDeviceProfile()`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意应用预先诱骗获取悬浮窗权限

* **行为序列与强迫交互**：
  1. 银行木马或屏幕窃密应用在早期阶段诱导用户前往系统设置开启 `SYSTEM_ALERT_WINDOW` 权限。
  2. 获权后，恶意应用潜伏后台监听前台金融、支付或认证界面的启动，准备绘制 `TYPE_APPLICATION_OVERLAY` 类型的全局叠加窗口覆盖真实界面，诱骗用户输入账号密码或点击欺诈按钮。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术（本条目为 Android 12 防叠加层平台安全规范）。

#### 阶段 2：敏感应用接入 `HIDE_OVERLAY_WINDOWS` 主动声明防护

* **行为序列与强迫交互**：
  1. 为应对悬浮窗覆盖劫持，银行、钱包与身份认证等敏感应用在 `AndroidManifest.xml` 中声明 `HIDE_OVERLAY_WINDOWS` 权限。
  2. 当应用呈现登录认证、密码输入或交易确认等高敏窗口时，调用窗口 API `setHideOverlayWindows(true)` 向系统宣告进入叠加层隔离状态。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

#### 阶段 3：系统强制隐藏全部第三方 `TYPE_APPLICATION_OVERLAY` 窗口

* **行为序列与强迫交互**：
  1. 在调用 `setHideOverlayWindows(true)` 的应用窗口可见期间，Android 12 系统强制隐藏所有由其他持有 `SYSTEM_ALERT_WINDOW` 权限的应用绘制的 `TYPE_APPLICATION_OVERLAY` 叠加窗口。
  2. 无论恶意应用此前通过何种诱导手段获得了悬浮窗权限，其伪装输入框、透明点击劫持层与虚假引导浮窗均无法叠加显示在受保护的交易确认界面上方；Android 官方同时建议常规应用改用画中画（PiP）或气泡（Bubbles）替代 `TYPE_APPLICATION_OVERLAY`。
  3. **配套隐私与认证加固**：Android 12 同步引入“隐私信息中心（Privacy dashboard）”展示近 24 小时位置、相机与麦克风访问时间轴（支持应用展示访问理由），并通过 `Notification.Action.Builder.setAuthenticationRequired()` 要求锁屏通知敏感操作前必须解锁设备。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

#### 阶段 4：攻击替代路径转移与端侧联合防护

* **行为序列与强迫交互**：
  1. 当单纯悬浮窗覆盖在接入 `setHideOverlayWindows(true)` 的金融应用上失效后，现代银行木马被迫转向诱获无障碍服务（Accessibility），在监听到目标金融包名进入前台时直接拉起独立全屏钓鱼 Activity 进行顶替，或配合黑屏遮罩实施自动化转账。
  2. 端侧检测需将敏感金融界面的 `HIDE_OVERLAY_WINDOWS` 防护与无障碍跨包拉起全屏 Activity 异常拦截联动，阻断攻击路径转移。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键防叠加层权限与窗口接口**：
  * 清单权限：`android.permission.HIDE_OVERLAY_WINDOWS`
  * 窗口方法：`Window.setHideOverlayWindows(boolean hide)`（传入 `true` 时，在当前窗口可见期间屏蔽所有 `WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY` 叠加窗口）
* **Android 12 关联安全与权限 API 摘要**：
  * 签名级权限信任：`knownCerts` 属性与 `knownSigner` 标志支持按签名证书摘要向其他应用授予签名权限。
  * 生物识别本地化提示：`BiometricManager.Strings`（`getButtonLabel()`、`getPromptMessage()`、`getSettingName()`）提供明确生物认证提示文案，减少歧义诱导。
  * 锁屏通知鉴权：`Notification.Action.Builder.setAuthenticationRequired(true)` 强制执行敏感通知操作前设备已解锁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [功能和 API 概览 (Android 12) - Android Developers](https://developer.android.com/about/versions/12/features?hl=zh-cn)
