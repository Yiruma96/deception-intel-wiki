# [事件] Android官方MediaProjectionConfig投屏配置接口（2026-08更新）：单应用投屏与整屏捕获来源提示对抗全屏录屏诱骗

* **攻击类型**：屏幕共享与整屏录屏诱骗（诱导用户放弃单应用投屏隔离、开启整个屏幕捕获以窥屏窃取验证码与敏感界面）
* **活跃时间与地区**：2026-08（官方 API 文档最近更新于 2026-12-04 UTC） · 全球 · 官方 API 参考规范，未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统类与接口为 `android.media.projection.MediaProjectionConfig`、`MediaProjectionConfig.Builder`、`MediaProjectionManager.createScreenCaptureIntent(MediaProjectionConfig)`；关键常量与方法包括 `PROJECTION_SOURCE_APP`（`0x00000008`）、`PROJECTION_SOURCE_APP_CONTENT`（`0x00000010`）、`PROJECTION_SOURCE_DISPLAY`（`0x00000002`）、`createConfigForDefaultDisplay()`、`createConfigForUserChoice()`、`getInitiallySelectedSource()`、`getProjectionSources()`、`getRequesterHint()`、`isAudioRequested()`、`isOwnAppContentProvided()` 与 `isSourceEnabled(int)`；未披露具体恶意样本包名、钓鱼域名、C2 或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与屏幕共享前置引导

* **行为序列与强迫交互**：
  1. 攻击者通过远程协助、视频会议或在线客服核验等名义，诱导受害者安装并打开具备屏幕投屏请求能力的应用。
  2. 攻击者以业务核验或操作指导为由，要求受害者开启屏幕共享权限，为后续捕获整屏画面制造交互前提。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：投屏配置偏向整屏与界面选择诱导

* **行为序列与强迫交互**：
  1. 在调用 `MediaProjectionManager.createScreenCaptureIntent(MediaProjectionConfig)` 发起投屏授权前，恶意应用可利用 `MediaProjectionConfig.createConfigForDefaultDisplay()` 将捕获范围限制为默认整屏（`Display.DEFAULT_DISPLAY`），或在配置 `getProjectionSources()` 与 `getInitiallySelectedSource()` 时优先或仅启用整屏投影标志 `PROJECTION_SOURCE_DISPLAY`，从而绕开单应用投影（`PROJECTION_SOURCE_APP`）或应用自身提供内容（`PROJECTION_SOURCE_APP_CONTENT`）的最小化隔离能力。
  2. 若同时通过 `Builder.setAudioRequested(boolean)` 请求音频采集（`isAudioRequested()` 返回 `true`），授权界面还将呈现启用音频共享的选项；而若未合理提供 `getRequesterHint()` 请求来源提示，用户也难以核实当前投屏会话的具体发起上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与整屏授权确认

* **行为序列与强迫交互**：
  1. 系统弹出屏幕捕获同意对话框（Consent Dialog）；在 `createConfigForUserChoice()` 模式下，系统允许用户在单应用与整屏等可用选项中自行决定捕获区域，而若应用使用 `createConfigForDefaultDisplay()` 或引导用户避开单应用选项，用户最终在对话框中确认共享整个默认显示屏幕。
  2. 一旦授权完成，目标应用即获得 `MediaProjection` 会话令牌并开始持续接收整屏画面流（及可选音频流）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨应用切换窥屏与敏感信息收割

* **行为序列与强迫交互**：
  1. 整屏投影建立后，受害者被引导离开当前会议或协助界面，切换至手机银行、支付应用、短信收件箱或系统设置等高敏页面。
  2. 由于先前授权的并非单应用隔离投影（`PROJECTION_SOURCE_APP`）而是整屏投影（`PROJECTION_SOURCE_DISPLAY`），攻击者可在远端实时捕获屏幕上显示的全部银行卡号、动态验证码、密码输入界面及隐私通知内容，进而实施资金盗刷或账号接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键类与常量位掩码（摘自 Android 官方 `MediaProjectionConfig` API 参考）**：
  * `android.media.projection.MediaProjectionConfig`（`public final class MediaProjectionConfig extends Object implements Parcelable`）及嵌套构建器 `MediaProjectionConfig.Builder`。
  * 投屏来源常量定义：
    * `public static final int PROJECTION_SOURCE_APP = 8`（`0x00000008`）：单应用投影位掩码。
    * `public static final int PROJECTION_SOURCE_APP_CONTENT = 16`（`0x00000010`）：应用提供内容投影位掩码（需配合 `isOwnAppContentProvided()` / `Builder.setOwnAppContentProvided(boolean)`）。
    * `public static final int PROJECTION_SOURCE_DISPLAY = 2`（`0x00000002`）：整屏投影位掩码。
* **核心配置与检测相关公开方法签名**：

```java
public static MediaProjectionConfig createConfigForDefaultDisplay()
public static MediaProjectionConfig createConfigForUserChoice()
public int getInitiallySelectedSource()
public int getProjectionSources()
public CharSequence getRequesterHint()
public boolean isAudioRequested()
public boolean isOwnAppContentProvided()
public boolean isSourceEnabled(int projectionSource)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MediaProjectionConfig | API reference - Android Developers](https://developer.android.com/reference/android/media/projection/MediaProjectionConfig)
