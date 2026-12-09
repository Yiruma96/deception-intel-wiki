# [事件] Android AutofillManager与应用自动填充安全边界：启发式字段探测、临时数据集与企业策略禁用自动填充防线

* **攻击类型**：Android 自动填充框架（Autofill Framework）边界机制与跨应用凭据暴露面 / 启发式表单字段识别、上下文提交触发保存与非信任提供方隔离边界
* **活跃时间与地区**：全球（适用于 Android 8.0 / API level 26 及以上系统设备；文档最近更新于 `2026-12-04 UTC`，同时包含 Android 9 / API 28、Android 12 / `Build.VERSION_CODES.S` 与 API level 36 演进特性）
* **涉事软件与样本**：
  * 核心系统框架与类：`android.view.autofill.AutofillManager`、`android.view.ViewStructure`、`android.view.View`、`android.service.autofill.AutofillService`、`AutofillManager.AutofillCallback`、`PackageManager#FEATURE_AUTOFILL`
  * 关键安全控制与状态 API：`AutofillManager.isAutofillSupported()`、`AutofillManager.isEnabled()`、`AutofillManager.getAutofillServiceComponentName()`、`AutofillManager.disableAutofillServices()`、`AutofillManager.hasEnabledAutofillServices()`、`AutofillManager.commit()`、`AutofillManager.cancel()`、`ViewStructure.setDataIsSensitive()`、`EXTRA_AUTHENTICATION_RESULT_EPHEMERAL_DATASET`
  * 视图属性与启发式目标提示常量：`android:importantForAutofill`（`no` / `noExcludeDescendants`）、`android:autofillHints`（`AUTOFILL_HINT_USERNAME`、`AUTOFILL_HINT_PASSWORD`、`AUTOFILL_HINT_CREDIT_CARD_NUMBER`、`AUTOFILL_HINT_CREDIT_CARD_SECURITY_CODE`、`AUTOFILL_HINT_CREDIT_CARD_EXPIRATION_DATE`、`AUTOFILL_HINT_SMS_OTP` 等）
  * 文档示例与验证组件：`android-AutofillFramework`（含 `HeuristicsService` 与 `BadViewStructureCreationSignInActivity`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置条件建立与系统级自动填充提供方激活

* **行为序列与强迫交互**：
  1. 在支持 `PackageManager#FEATURE_AUTOFILL` 的 Android 8.0（API level 26）及以上设备上，用户需通过系统路径 `Settings > System > Languages & input > Advanced > Input assistance > Autofill service` 启用某个自动填充服务。
  2. 目标客户端应用无法绕过或覆盖用户在系统设置中的自动填充选择，仅能通过 `AutofillManager.isEnabled()` 判断当前用户是否开启了自动填充，或通过 `getAutofillServiceComponentName()` 读取当前激活的 `AutofillService` 组件名（若受低端设备限制或**企业设备策略规则 Device policy rules 禁止使用**，则 `isAutofillSupported()` 返回 `false`）。
  3. 当设备已被配置为启用不受信任的第三方自动填充服务后，受害者打开金融、支付或常规账密登录应用进入表单页面。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方开发者指南与 API 参考文档，未披露施害方诱导话术；系统配置界面路径文案为 `"Settings > System > Languages & input > Advanced > Input assistance > Autofill service"`。

#### 阶段 2：表单聚焦触发跨应用 `ViewStructure` 暴露与启发式字段探测

* **行为序列与强迫交互**：
  1. 当用户点击或聚焦支持自动填充的输入框时（`View.onFocusChanged()` 间接调用 `AutofillManager.notifyViewEntered(View)`），或者应用响应用户长按等动作显式调用 `AutofillManager.requestAutofill(View)` 时，当前 Activity 上下文内的自动填充生命周期即告创建。
  2. Android 系统随即调用应用所有窗口根视图的 `View.dispatchProvideAutofillStructure(ViewStructure, int)`，进而逐个节点触发 `View.onProvideAutofillStructure()` 与 `View.onProvideAutofillVirtualStructure()`（包含 OpenGL 或 `Canvas` 绘制的自定义虚拟视图）。
  3. 系统将生成的完整 `ViewStructure` 传送给当前激活的 `AutofillService`。即使客户端应用未显式声明 `android:autofillHints` 常量，第三方自动填充服务仍可依赖**启发式算法（heuristics）**遍历并推断各输入视图所属字段类型（如用户名、密码、信用卡号、有效期与安全码、通讯地址、姓名、手机号及短信一次性验证码 `AUTOFILL_HINT_SMS_OTP`）。
  4. 若自动填充服务返回可填充的 `Dataset`，系统在当前聚焦字段关联位置弹出数据集选择浮层 UI（应用可通过 `registerCallback(AutofillCallback)` 监听 `EVENT_INPUT_SHOWN` / `EVENT_INPUT_HIDDEN` / `EVENT_INPUT_UNAVAILABLE`）；同时服务会在响应中附带其希望监听保存的视图 ID 列表（savable views）。
* **真实诱骗原话 / 界面文案**：
  > **【系统及示例表单界面文案（来自官方指南与实景图）】**
  > * `"Sample Login Using EditTexts"` / `"Username"` / `"Password"` / `"CLEAR"` / `"LOGIN"`（登录表单界面元素）
  > * `"dataset-2"`（聚焦后系统弹出的自动填充数据集选择条目）

![阶段 2 实景（报告原图）：Android Autofill 示例登录界面在字段聚焦后弹出自动填充数据集选择框（dataset-2）](../../assets/report_screenshots/p1_perm/developer-android-com-eee46ec143_bd5dab9a.png)

#### 阶段 3：`commit()` 结束上下文并触发系统“保存至自动填充”弹窗

* **行为序列与强迫交互**：
  1. 用户在目标应用的用户名、密码或支付卡号字段中手动输入敏感凭据后，系统持续追踪服务先前标记的可保存视图值变化；若应用提供了清空表单按钮并调用 `AutofillManager.cancel()`，则当前上下文会被取消而不会触发保存提示。
  2. 当表单所在 Activity 正常结束，或单 Activity 多 Fragment 登录流程在完成最后一步输入后显式调用 `AutofillManager.commit()` 时，当前自动填充上下文正式提交结束（官方文档特别警示多步表单中切勿在输入密码前过早调用 `commit()`）。
  3. 上下文提交后，一旦可保存视图的内容发生变更，Android 系统便会主动弹出系统级确认弹窗，显示当前激活的自动填充服务名称，询问用户是否将所填数据保存至该服务。
* **真实诱骗原话 / 界面文案**：
  > **【系统保存提示弹窗与交互按钮文案（来自官方指南）】**
  > * `"Save for autofill?"`（上下文结束后系统弹出的保存确认弹窗询问文案）
  > * `"Save"`（系统弹窗内确认保存数据的按钮文案）
  > * `"Sign in"` / `"Submit"`（客户端应用内触发表单提交与上下文结束的常见按钮文案）

#### 阶段 4：明文数据移交、持久保留边界与端侧隔离防线

* **行为序列与强迫交互**：
  1. 一旦受害者在系统弹窗中点击 `"Save"`，当前表单内全部可保存字段的明文内容即被系统发送至第三方 `AutofillService`。此外，对于在提交前通过认证活动返回的 `Dataset`，在 Android 12（`Build.VERSION_CODES.S`）之前会直接替换缓存 `FillResponse` 中的旧数据集导致后续清空字段仍可重复弹出；Android 12 起需显式设置 `EXTRA_AUTHENTICATION_RESULT_EPHEMERAL_DATASET` 为 `true`，方可将该数据集标记为**临时一次性（ephemeral）**，仅填充一次即丢弃而不替换缓存。
  2. 在视图暴露控制方面，Android 系统默认将未标注的视图数据视为敏感数据（`setDataIsSensitive(true)` 语义），仅静态资源标签（如 `"enter your username"`）应设为非敏感，而包含个人身份信息（PII，如 `"Hello, John"`、邮箱、卡号、密码）的动态视图必须保持敏感标记。
  3. 在端侧主动防御层面，应用可通过三重机制阻断非信任自动填充采集：对无需自动填充或高敏输入视图配置 `android:importantForAutofill="no"`（或在活动根容器配置 `importantForAutofill="noExcludeDescendants"`）；若应用自身具备自动填充服务角色，可调用 `AutofillManager.disableAutofillServices()` 关闭服务；利用 `AutofillManager.getAutofillServiceComponentName()` 核验当前活跃服务归属，并结合企业设备策略规则（Device policy rules）直接从系统层禁止不受信任终端上的自动填充功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **启发式字段标注与高敏视图隔离属性（XML / Kotlin / Java）**：
  * 未指定 `android:autofillHints` 时服务将回退至启发式探测；不希望暴露给自动填充框架的视图须显式标记 `android:importantForAutofill="no"` 或 `noExcludeDescendants`：
```xml
<EditText
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:autofillHints="password" />
```

* **`AutofillManager` 生命周期、服务识别与禁用接口（`android.view.autofill.AutofillManager`）**：
```java
public final class AutofillManager {
    public boolean isAutofillSupported(); // 受低端机或 Device policy rules 限制可返回 false
    public boolean isEnabled();
    public ComponentName getAutofillServiceComponentName();
    public void disableAutofillServices();
    public void requestAutofill(View view);
    public void commit();
    public void cancel();
}
```
```kotlin
fun eventHandler(view: View) {
    val afm = requireContext().getSystemService(AutofillManager::class.java)
    afm?.requestAutofill(view)
}
```

* **自定义视图与虚拟视图的敏感数据暴露控制（`onProvideAutofillStructure` / `onProvideAutofillVirtualStructure`）**：
```kotlin
override fun onProvideAutofillStructure(structure: ViewStructure, flags: Int) {
    super.onProvideAutofillStructure(structure, flags)
    structure.setDataIsSensitive(false) // 仅静态非敏感标签可设为 false，PII 默认为敏感
}

override fun onProvideAutofillVirtualStructure(structure: ViewStructure, flags: Int) {
    super.onProvideAutofillVirtualStructure(structure, flags)
    structure.addChildCount(1)
    val child = structure.newChild(childIndex)
    child.setAutofillId(structure.autofillId!!, childVirtualId)
    child.setAutofillValue(childAutofillValue)
    child.setAutofillType(childAutofillType)
    val sensitive = !contentIsSetFromResources()
    child.setDataIsSensitive(sensitive)
}
```

* **临时一次性认证数据集常量（`Build.VERSION_CODES.S` 及以上）**：
  * `AutofillManager.EXTRA_AUTHENTICATION_RESULT_EPHEMERAL_DATASET`（`"android.view.autofill.extra.AUTHENTICATION_RESULT_EPHEMERAL_DATASET"`）：置为 `true` 时，经认证返回的 `Dataset` 仅用于单次自动填充后即行丢弃，不会覆写缓存中的 `FillResponse` 数据集。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Optimize your app for autofill | Identity - Android Developers](https://developer.android.com/identity/autofill/autofill-optimize)
  * [AutofillManager | API reference - Android Developers](https://developer.android.com/reference/android/view/autofill/AutofillManager)
