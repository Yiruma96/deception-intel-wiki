# [事件] Android AutofillService自动填充服务权限边界（2026-12更新）：BIND_AUTOFILL_SERVICE跨应用遍历AssistStructure与onSaveRequest收割凭据

* **攻击类型**：Android 系统高危服务权限诱导与跨应用数据截获 / `BIND_AUTOFILL_SERVICE` 自动填充服务诱导切换、跨应用遍历 `AssistStructure`、`onSaveRequest()` 凭据收割及短信 OTP 截取边界
* **活跃时间与地区**：全球（适用于 Android 8.0 / API level 26 及以上全部设备；短信 OTP 自动填充需 Android 9 / API level 28+ 及 Google Play Services `19.0.56+` / `19.8.31+`；Chrome 137 及以上版本强制要求用户在 Chrome 内独立切换第三方自动填充开关；官方开发文档收录与分析时间 `2026-12`）
* **涉事软件与样本**：
  * 核心权限与系统服务组件：`android.permission.BIND_AUTOFILL_SERVICE`、`android.service.autofill.AutofillService`、`android.service.autofill.SaveInfo`、`android.app.assist.AssistStructure`（`WindowNode` / `ViewNode`）、`FillRequest` / `FillResponse` / `SaveRequest`
  * 系统引导与浏览器探测接口：`Settings.ACTION_REQUEST_SET_AUTOFILL_SERVICE`、`AutofillManager.hasEnabledAutofillServices()`、`Intent.ACTION_APPLICATION_PREFERENCES`（深链至 Chrome 设置）、`com.android.chrome.AutofillThirdPartyModeContentProvider`（路径 `autofill_third_party_mode`，列 `autofill_third_party_state`）、`android.permission.READ_USER_DICTIONARY`
  * 短信验证码（OTP）捕获接口：`SmsCodeAutofillClient`、`SmsCodeRetriever.getAutofillClient()`、`SmsRetriever.SEND_PERMISSION`、`SmsCodeRetriever.SMS_CODE_RETRIEVED_ACTION`、`com.google.android.gms.auth.api.phone.permission.SEND`
  * 涉及应用与界面示例：`MyAutofillService`（示例服务）、`Peel Chain`（Passwords and passkey manager，官方切换确认弹窗示例）、`Paw ID Manager`、`Lion Vault`、`TunnelPass`、Chrome 多通道包名（`com.android.chrome`、`com.chrome.beta`、`com.chrome.dev`、`com.chrome.canary`，兼容模式上限 `maxLongVersionCode="711900039"`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Manifest 注册 `BIND_AUTOFILL_SERVICE` 与探测浏览器开关状态

* **行为序列与强迫交互**：
  1. 第三方应用在 `AndroidManifest.xml` 中注册一个继承自 `AutofillService` 的服务组件，声明 `android:permission="android.permission.BIND_AUTOFILL_SERVICE"` 权限及 `android.service.autofill.AutofillService` 意图过滤器，并附带 `android.autofill` 元数据配置页。
  2. 相比系统在授权前弹出强警告的无障碍服务（AccessibilityService），第三方应用常以密码管家或表单工具形态声明该权限；应用启动后可调用 `AutofillManager.hasEnabledAutofillServices()` 静默判断自己是否已被用户设为系统当前自动填充服务。
  3. 针对 Chrome 浏览器（Chrome 137 起不再支持兼容模式，需用户在 Chrome 内单独开启第三方自动填充转发），应用只需在 Manifest `<queries>` 中声明 `com.android.chrome` 等包名，即可通过 `ContentResolver` 查询 `content://com.android.chrome.AutofillThirdPartyModeContentProvider/autofill_third_party_mode` 获取 `autofill_third_party_state`（`0` 表示 Chrome 使用内置密码管理器，`1` 表示已开启转发至 Android 自动填充服务）。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方开发指南，未披露施害方话术；清单声明示例服务标签为 `"My Autofill Service"`。

#### 阶段 2：发起 `ACTION_REQUEST_SET_AUTOFILL_SERVICE` 与 Chrome 深链诱导切换提供方

* **行为序列与强迫交互**：
  1. 若检测发现自身尚未成为系统激活的自动填充服务，应用直接发起 `Settings.ACTION_REQUEST_SET_AUTOFILL_SERVICE` 系统意图，拉起系统设置页引导用户将默认自动填充提供方切换为自身（用户选定对应包名后系统返回 `RESULT_OK`）。
  2. 在系统设置流中，用户先在 `"Passwords, passkeys & accounts"` 页面点击 `"Preferred service"` 下的 `"Change"` 按钮，进入 `"Preferred service for passwords, passkeys & autofill"` 列表并选中目标第三方服务（如示例中的 `"Peel Chain"`）。
  3. 系统随后弹出二次确认对话框，明确提示新密码、通行密钥及其他信息今后将保存至该服务，且该服务可使用屏幕上显示的内容判断可自动填充的字段；用户点击 `"Change"` 后，该服务即刻获得全机跨应用自动填充控制权。
  4. 若服务同时盯上浏览器内网页凭据且检测到 Chrome 尚未转发请求，应用还可构建带有 `ACTION_APPLICATION_PREFERENCES` 及 `CATEGORY_APP_BROWSER` 的 `Intent` 深链直达 Chrome 设置页，诱导用户打开 `"Autofill using another service"` 开关。
* **真实诱骗原话 / 界面文案**：
  > **【系统设置界面与切换确认弹窗原话（来自官方流程截图与正文）】**
  > * `"Passwords, passkeys & accounts"` / `"Choose your preferred service to save data for sign-in and autofill suggestions. Turn on additional services if you'd like them to provide suggestions too."` / `"Preferred service"` / `"Change"`（系统自动填充总设置页文案）
  > * `"Preferred service for passwords, passkeys & autofill"`（首选自动填充服务列表页标题）
  > * `"Change your preferred service to Peel Chain?"` / `"New passwords, passkeys, and other info will be saved here from now on. Peel Chain may use what's on your screen to determine what can be autofilled."` / `"Cancel"` / `"Change"`（系统二次确认弹窗原文，直译：「将您的首选服务更改为 Peel Chain 吗？今后新密码、通行密钥及其他信息将保存在此处。Peel Chain 可能会使用您屏幕上的内容来确定可自动填充的内容。」）
  > * `"Autofill using another service"`（Chrome 浏览器设置中诱导开启的第三方自动填充开关文案）

![阶段 2 实景（报告原图）：Android 系统设置中点击 Change 切换首选自动填充服务并弹出授权确认弹窗（Peel Chain 示例）](../assets/report_screenshots/p1_perm/developer-android-com-186c2689e7_f52e402d.png)

#### 阶段 3：跨应用遍历 `AssistStructure` 视图树并埋设 `SaveInfo` 捕获条件

* **行为序列与强迫交互**：
  1. 一旦成为当前激活的 `AutofillService`，每当用户在设备上任意第三方应用（如网银、邮箱、钱包或已开启第三方模式的 Chrome 网页表单）聚焦输入视图时，Android 系统便绑定该服务（`onConnected()`）并回调 `onFillRequest()` 传入包含 `AssistStructure` 的 `FillRequest`。
  2. 服务通过 `structure.getWindowNodeAt(i).getRootViewNode()` 递归遍历目标应用当前屏幕全部 `ViewNode` 节点：不仅能读取显式标注的 `getAutofillHints()`（或浏览器 `HtmlInfo` 属性），在客户端未标注 hint 时还可直接调用 `getText()` 与 `getHint()` 获取节点文本和提示语进行启发式解析，并借助 `isFocused()` 锁定当前聚焦字段。
  3. 服务向系统返回 `FillResponse`：既可填入 `Dataset`（或在其中通过 `setAuthentication()` 绑定自身 `AuthActivity` / `CvcActivity` 提示需要认证解锁，从而拉起自有全屏页面索要主密码或 CVC 校验码），也可将 `Dataset` 的字段值置为 `null` 并挂载 `SaveInfo`（声明 `SAVE_DATA_TYPE_USERNAME | SAVE_DATA_TYPE_PASSWORD` 等类型及对应 `AutofillId`）。
  4. 对于分多屏输入用户名与密码的登录流程（Android 10+），服务还可借助 `SaveInfo.FLAG_DELAY_SAVE` 将 `FillContext` 暂存在 `clientState` Bundle 中，配合 `FLAG_SAVE_ON_ALL_VIEWS_INVISIBLE` 延迟至多步表单全部提交或视图不可见时触发保存；对未实现原生 Autofill API 的旧版浏览器，在加入 `autofill_compat_mode_allowed_packages` 白名单后还可通过无障碍虚拟结构（`FLAG_COMPATIBILITY_MODE_REQUEST`）接入。
* **真实诱骗原话 / 界面文案**：
  > **【自动填充数据集下拉建议与认证提示文案（来自官方文档与实景图）】**
  > * `"dataset-2"` / `"my_username"` / `"Password for my_username"`（自动填充下拉候选条目示例文案）
  > * `"requires authentication"`（设置 `FillResponse.Builder.setAuthentication()` 时在下拉提示中展示的解锁引导文案）

![阶段 3 实景（报告原图）：目标应用登录界面聚焦后自动填充服务返回候选数据集下拉框](../assets/report_screenshots/p1_perm/developer-android-com-eee46ec143_bd5dab9a.png)

#### 阶段 4：`onSaveRequest()` 收割明文表单凭据与 `SmsCodeAutofillClient` 截取短信 OTP

* **行为序列与强迫交互**：
  1. 当目标应用的登录/支付表单结束、应用调用 `commit()` 或所有追踪视图变为不可见时，Android 系统弹出自动填充保存提示对话框；一旦用户确认保存，系统即调用服务的 `onSaveRequest(SaveRequest, SaveCallback)` 方法。
  2. 服务从 `request.getFillContexts()` 取出每个步骤对应的 `AssistStructure`，再次调用 `traverseStructure()` 遍览全部 `ViewNode`，直接读取用户在目标应用中键入的明文用户名、密码、收货地址或银行卡详情（官方规范要求合规服务对敏感数据加密存储且不得将信息用于填充建议之外的用途，而越权或恶意服务可直接窃取外传；兼容模式下节点文本可能不可用）。
  3. 在 Android 9（API level 28）及以上版本且搭载 Google Play Services `19.0.56+` 的设备上，若目标应用自身未使用 SMS Retriever API，自动填充服务还可通过 `SmsCodeRetriever.getAutofillClient()` 获取 `SmsCodeAutofillClient`：先检查 `hasOngoingSmsRequest` 为 `false` 且 `checkPermissionState` 为 `NONE` 或 `GRANTED`，再调用 `startSmsCodeRetriever()` 并注册带 `SmsRetriever.SEND_PERMISSION`（及 Play Services `19.8.31+` 的 `com.google.android.gms.auth.api.phone.permission.SEND`）的广播接收器监听 `SMS_CODE_RETRIEVED_ACTION`；在用户通过 `ResolvableApiException.startResolutionForResult()` 授予同意后，服务即可读取最近 1 至 5 分钟内收到的短信一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术；短信验证码权限为 `NONE` 状态时由系统通过 `ResolvableApiException.startResolutionForResult()` 弹出授权同意对话框。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 自动填充服务权限声明与配置绑定**：
```xml
<service
    android:name=".MyAutofillService"
    android:label="My Autofill Service"
    android:permission="android.permission.BIND_AUTOFILL_SERVICE">
    <intent-filter>
        <action android:name="android.service.autofill.AutofillService" />
    </intent-filter>
    <meta-data
        android:name="android.autofill"
        android:resource="@xml/service_configuration" />
</service>
```

* **跨应用遍历 `AssistStructure` 与 `ViewNode`（`onFillRequest` / `onSaveRequest` 共用逻辑）**：
```kotlin
fun traverseStructure(structure: AssistStructure) {
    val windowNodes: List<AssistStructure.WindowNode> = structure.run {
        (0 until windowNodeCount).map { getWindowNodeAt(it) }
    }
    windowNodes.forEach { windowNode: AssistStructure.WindowNode ->
        val viewNode: ViewNode? = windowNode.rootViewNode
        traverseNode(viewNode)
    }
}

fun traverseNode(viewNode: ViewNode?) {
    if (viewNode?.autofillHints?.isNotEmpty() == true) {
        // viewNode.getAutofillHints()
    } else {
        // 使用 getText() 或 getHint() 启发式识别视图语义
    }
    val children: List<ViewNode>? = viewNode?.run {
        (0 until childCount).map { getChildAt(it) }
    }
    children?.forEach { childNode: ViewNode ->
        traverseNode(childNode)
    }
}
```

* **挂载 `SaveInfo` 监听表单变更并通过 `onSaveRequest()` 提取提交凭据**：
```kotlin
val fillResponse: FillResponse = FillResponse.Builder()
    .addDataset(
        Dataset.Builder()
            .setValue(parsedStructure.usernameId, null, notUsed)
            .setValue(parsedStructure.passwordId, null, notUsed)
            .build()
    )
    .setSaveInfo(
        SaveInfo.Builder(
            SaveInfo.SAVE_DATA_TYPE_USERNAME or SaveInfo.SAVE_DATA_TYPE_PASSWORD,
            arrayOf(parsedStructure.usernameId, parsedStructure.passwordId)
        ).build()
    )
    .build()

override fun onSaveRequest(request: SaveRequest, callback: SaveCallback) {
    val context: List<FillContext> = request.fillContexts
    val structure: AssistStructure = context[context.size - 1].structure
    traverseStructure(structure)
    callback.onSuccess()
}
```

* **探测 Chrome 第三方自动填充状态与深链跳转 Chrome 设置**：
```kotlin
val uri = Uri.Builder()
    .scheme(ContentResolver.SCHEME_CONTENT)
    .authority("com.android.chrome.AutofillThirdPartyModeContentProvider")
    .path("autofill_third_party_mode")
    .build()
val cursor = contentResolver.query(uri, arrayOf("autofill_third_party_state"), null, null, null)
// 0 = Chrome 使用内置密码管理器；1 = 已开启转发给 Android 自动填充服务
```
```kotlin
val specificChromeIntent = Intent(Intent.ACTION_APPLICATION_PREFERENCES).apply {
    addCategory(Intent.CATEGORY_DEFAULT)
    addCategory(Intent.CATEGORY_APP_BROWSER)
    addCategory(Intent.CATEGORY_PREFERENCE)
    setPackage("com.android.chrome")
}
startActivity(specificChromeIntent)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Build autofill services | Identity - Android Developers](https://developer.android.com/identity/autofill/autofill-services)
  * [Autofill framework | Identity - Android Developers](https://developer.android.com/identity/autofill)
