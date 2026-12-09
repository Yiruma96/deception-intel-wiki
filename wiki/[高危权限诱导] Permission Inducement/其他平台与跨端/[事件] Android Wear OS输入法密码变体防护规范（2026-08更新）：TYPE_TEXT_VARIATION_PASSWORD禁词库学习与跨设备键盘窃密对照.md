# [事件] Android Wear OS输入法密码变体防护规范（2026-08更新）：TYPE_TEXT_VARIATION_PASSWORD禁词库学习与跨设备键盘窃密对照

* **攻击类型**：高危权限诱导 · 第三方输入法（IME）密码态隐私边界违规与键盘输入监听风险对照
* **活跃时间与地区**：2026-08（规范归档） · 全球（Android / Wear OS 生态） · 原文为 Android Developers 官方开发规范文档，未披露具体实案发案数、感染量或涉案金额
* **涉事软件与样本**：受监管与审计对象为基于 Android 输入法编辑器（IME）框架构建的第三方 Wear OS 键盘应用（Android 6.0 / API 23 及以上，`android.hardware.type.watch`）；涉及关键框架接口 `RemoteInput`、`InputMethodService`、`ExtractedText`、`InputType.TYPE_TEXT_VARIATION_PASSWORD`；原文未披露具体恶意包名、签名证书或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：引导安装穿戴端第三方输入法并在系统设置中启用

* **行为序列与强迫交互**：
  1. Wear OS 除系统默认输入法（Default IME）外，允许用户从应用商店安装第三方开发者创建的自定义输入法，并通过 `RemoteInput` 在听写（Dictation）、表情（Emoji）、预设回复（Canned responses）、智能回复（Smart Reply）与默认 IME 等输入方式间切换。
  2. 用户在手表端系统设置中从已安装输入法列表启用第三方 IME；当应用通过 Manifest 声明 `<uses-feature android:required="true" android:name="android.hardware.type.watch" />` 且 `minSdkVersion >= 23` 时，即可作为 Wear OS 专用输入法被安装和激活。
  3. 风险场景中，恶意第三方键盘借助跨设备伴侣应用或免费键盘主题吸引用户完成安装并授权为可用/默认 IME。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Wear OS 官方文档展示的语音听写、QWERTY 键盘与 Emoji 输入界面示例](../../assets/report_screenshots/p1_perm/developer-android-com-24b96c358f_1109a5d3.png)

#### 阶段 2：从通知或应用内 `RemoteInput` 唤醒并进入全屏编辑模式

* **行为序列与强迫交互**：
  1. 第三方 IME 启用后，用户在收到通知或操作应用内文本字段时，系统通过 `RemoteInput` API 调起当前激活的输入法。
  2. 由于穿戴设备屏幕尺寸受限，Wear OS IME 通常工作在全屏模式（Full-screen mode），覆盖绝大多数应用界面，并通过 `ExtractedText` 提供正在编辑文本字段的镜像视图。
  3. `RemoteInput` 与 Wear OS 应用通常采用单行输入交互，依赖 Enter 键触发 `sendDefaultEditorAction` 以收起键盘并推进后续流程，同时要求 IME 将 `supportsSwitchingToNextInputMethod` 设为 `true` 以允许用户切回其他平台输入法。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：宿主申报密码输入标志与恶意 IME 违规处理边界

* **行为序列与强迫交互**：
  1. 当用户输入登录密码或敏感口令时，宿主输入框向 IME 传递 `InputType` 标志 `TYPE_TEXT_VARIATION_PASSWORD`。
  2. 按照 Android Developers 官方规范，IME 进入密码模式后必须针对单键点击进行优化：出于隐私保护目的，**强制禁用自动拼写纠错（auto spelling correction）、自动补全（auto completion）与手势滑动输入（gesture input）**，同时无论当前输入语言如何，都必须支持 ASCII 符号输入。
  3. 在键盘窃密对照场景中，恶意第三方 IME 刻意忽略 `TYPE_TEXT_VARIATION_PASSWORD` 标志，不在密码态关闭词库联想、候选缓存或击键记录逻辑，也不受全屏 `ExtractedText` 隔离限制，从而得以在密码框输入期间持续捕获按键事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：密码击键留存与安全合规审计对照

* **行为序列与强迫交互**：
  1. 违规 IME 在密码态继续执行本地词库学习、日志落盘或后台同步，导致用户在 Wear OS 或手机端输入的敏感口令暴露于非受控存储或网络通道。
  2. 端侧检测与合规审计依据该规范构建对照基线：在声明 `TYPE_TEXT_VARIATION_PASSWORD` 的测试输入态下，验证第三方 IME 是否仍存在联想学习、候选词持久化或异常网络外发，作为判定越权窃密输入法的核心依据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Wear OS IME 清单特征与 API 约束（摘自官方规范）**：
  * `build.gradle.kts` 最低版本限制：`minSdkVersion` 需设置为 `23`（Android 6.0）及以上，方可在支持非语音输入法的穿戴设备上安装。
  * `AndroidManifest.xml` 设备特性过滤声明：
```xml
<uses-feature
    android:required="true"
    android:name="android.hardware.type.watch" />
```
  * **关键接口与隐私标志**：
    * `InputMethodService` / `ExtractedText`：全屏模式下镜像渲染目标文本框内容，用于覆盖小屏界面。
    * `sendDefaultEditorAction`：单行文本提交动作回调。
    * `supportsSwitchingToNextInputMethod`：布尔属性，规范要求置为 `true` 以保留平台级输入法切换能力（恶意 IME 若缺失或劫持该切换键，可能阻碍用户切回安全键盘）。
    * `InputType.TYPE_TEXT_VARIATION_PASSWORD`：密码输入态判定基石；合规 IME 检测到该标志后必须关闭自动纠错、自动补全与手势词库学习并支持 ASCII 符号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Create input method editors on Wear | Wear OS - Android Developers](https://developer.android.com/training/wearables/user-input/wear-ime)
