# [事件] Android InputMethodService自定义输入法权限边界（2026-12更新）：BaseInputConnection跨应用读取光标文本与键盘击键窃密诱导链

* **攻击类型**：高危输入法框架能力与权限边界分析（自定义 IME 启用切换引导、跨应用文本上下文读取及击键与自动填充数据捕获风险）
* **活跃时间与地区**：2026-12-04（来源文档标注更新时间 / 2026-12-08 收录） · 全球适用（Android 可扩展输入法框架及 Android 11+ 内联自动填充特性，原文为官方机制规范，未统计具体涉案数量与金额）
* **涉事软件与样本**：Android 平台可扩展输入法框架（`android.inputmethodservice.InputMethodService`、`android.view.inputmethod.BaseInputConnection`、`KeyboardView`、`EditorInfo`）；必需系统绑定权限 `android.permission.BIND_INPUT_METHOD`、Intent Action `android.view.InputMethod`、元数据 `android.view.im`；原文示例组件名 `FastInputIME`、`FastInputIMESettings`（未关联在野恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：声明 IME 服务清单与提供设置入口

* **行为序列与强迫交互**：
  1. 第三方应用在 `AndroidManifest.xml` 中声明继承自 `InputMethodService` 的输入法服务组件，请求 `android.permission.BIND_INPUT_METHOD` 权限以允许系统将该输入法绑定到 Android 框架。
  2. 同时注册匹配 `android.view.InputMethod` 的 `<intent-filter>` 与 `android.view.im` 元数据配置文件，并可附带标记 `ACTION_MAIN` 的设置 Activity（可从系统设置或输入法自身界面进入），为后续诱导启用提供配置载体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（一手来源为 Android 官方输入法开发指南）。

#### 阶段 2：引导用户在系统设置中启用并切换为当前活跃 IME

* **行为序列与强迫交互**：
  1. 安装支持自定义输入法的软件后，应用需引导用户前往系统设置的「Languages & input（语言与输入法）」面板启用该输入法，或通过通知栏与系统切换菜单选定其为当前全局输入法。
  2. 系统在同一时刻仅允许启用一个活跃 IME，一旦用户完成切换，该第三方输入法即被接管用于全系统所有应用的文本输入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：输入法服务生命周期激活与多类型输入框适配

* **行为序列与强迫交互**：
  1. 当任意应用中的文本输入框获得焦点时，系统按生命周期依次回调 `onCreate()`、`onCreateInputView()`、`onCreateCandidatesView()` 与 `onStartInputView()`，将自定义键盘视图与候选词视图呈现至屏幕下半部分（非全屏模式下不超过半屏以保留目标应用上下文）。
  2. `onStartInputView()` 会接收包含目标输入框属性的 `EditorInfo` 对象，输入法通过 `inputType & InputType.TYPE_MASK_CLASS` 即可识别当前属于普通文本（`TYPE_CLASS_TEXT`）、数字（`TYPE_CLASS_NUMBER`）、电话（`TYPE_CLASS_PHONE`）、网址（`TYPE_TEXT_VARIATION_URI`）还是密码框（`TYPE_TEXT_VARIATION_PASSWORD`）。
  3. 从 Android 11 起，系统进一步支持 IME 直接在输入法界面内联（inline）展示自动填充建议，输入法窗口还会在应用之前优先接收到硬件按键事件（`onKeyDown()` 与 `onKeyUp()`），可自行消费或转发按键。

![阶段 3 实景（报告原图）：Android InputMethodService 完整生命周期流转图](../assets/report_screenshots/p1_perm/developer-android-com-856d5dbcfb_58280154.png)

![阶段 3 实景（报告原图）：系统文本输入场景下的软键盘输入视图与候选区界面](../assets/report_screenshots/p1_perm/developer-android-com-856d5dbcfb_b7497b0e.png)

![阶段 3 实景（报告原图）：识别数字类 EditorInfo.inputType 后切换数字键盘的输入界面](../assets/report_screenshots/p1_perm/developer-android-com-856d5dbcfb_17d97835.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借 BaseInputConnection 跨应用读取光标文本与捕获输入内容

* **行为序列与强迫交互**：
  1. 处于活跃状态的 `InputMethodService` 通过 `getCurrentInputConnection()` 获取指向当前宿主应用输入框的 `BaseInputConnection` 通信通道。
  2. 借助该通道提供的 `getTextBeforeCursor()` 与 `getTextAfterCursor()` 接口，输入法可读取光标前后的既有文本内容；同时通过用户按键响应、`commitText()`、`setComposingText()` 及 `deleteSurroundingText()` 掌握所有提交与编辑字符。
  3. 尽管官方文档明确警示在面对 `TYPE_TEXT_VARIATION_PASSWORD` 密码输入框时应在输入视图与候选词视图中隐藏字符且不得在设备上存储密码，但若恶意或违规输入法未遵守上述安全规范，即可在不依赖无障碍服务的情况下跨越应用沙箱边界持续捕获用户输入文本与上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单文件 IME 服务与权限声明（`AndroidManifest.xml`）**：恶意或第三方自定义输入法必须声明 `BIND_INPUT_METHOD` 绑定权限及 `android.view.InputMethod` 过滤动作方能接入系统输入链路：
```xml
<service
    android:name="FastInputIME"
    android:label="@string/fast_input_label"
    android:permission="android.permission.BIND_INPUT_METHOD">
    <intent-filter>
        <action android:name="android.view.InputMethod" />
    </intent-filter>
    <meta-data
        android:name="android.view.im"
        android:resource="@xml/method" />
</service>
```

* **输入通道与光标周边文本交互接口（`BaseInputConnection`）**：`InputMethodService` 通过 `getCurrentInputConnection()` 获取当前焦点输入框连接，并可读取光标前后文本或提交/替换输入内容：
```kotlin
currentInputConnection.also { ic: InputConnection ->
    ic.deleteSurroundingText(4, 0)
    ic.commitText("Hello", 1)
    ic.commitText("!", 1)
}
```
  * 关键能力方法包括：`getTextBeforeCursor()`（读取光标前指定长度字符）、`getTextAfterCursor()`（读取光标后指定长度字符）、`setComposingText()`（展示组合输入过程）、`onKeyDown()` / `onKeyUp()`（优先截获硬件按键事件）以及通过 `EditorInfo.inputType` 掩码 `InputType.TYPE_MASK_CLASS` 判别输入字段类型（含 `TYPE_TEXT_VARIATION_PASSWORD`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Create an input method | Views - Android Developers](https://developer.android.com/develop/ui/views/touch-and-input/creating-input-method)
