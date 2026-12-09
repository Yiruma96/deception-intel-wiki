# [事件] Android 官方 CallRedirectionService 通话重定向规范（2026-11 更新）：RoleManager 角色授权与银行外呼改道攻防链

* **攻击类型**：高危权限诱导与通话重定向角色滥用（`RoleManager` 通话重定向角色诱导授权 / 外呼电话静默改道与语音钓鱼协助）
* **活跃时间与地区**：2026 年 11 月 19 日文档更新/追踪 · 全球（适用于 Android 10 及以上版本 Telecom 通话框架；原文为官方 API 机制规范与攻防模型分析，未披露具体在野发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 平台外呼通话接口 `android.telecom.CallRedirectionService`（替代自 Android 10 起废弃的 `ACTION_NEW_OUTGOING_CALL` 广播）；关键系统权限与角色：`android.permission.BIND_CALL_REDIRECTION_SERVICE`、`RoleManager.ROLE_CALL_REDIRECTION`、`Context.ROLE_SERVICE`、`RoleManager.createRequestRoleIntent()`；官方示例组件 `RedirectionService` 与 `MainActivity`（`RedirectACall.kt`）；典型滥用场景涉及伪装“智能防骚扰拨号”“国际低费率 VoIP”或银行客服专线插件类应用（原文未点名具体在野恶意包名、域名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：声明重定向服务并伪装来电/拨号工具接触用户

* **行为序列与强迫交互**：
  1. 自 Android 10（API 级别 29 / `Build.VERSION_CODES.Q`）起，系统废弃了旧版 `ACTION_NEW_OUTGOING_CALL` 广播机制，改由 `CallRedirectionService` 接口统一管理第三方应用对平台发起的外呼通话的修改、取消或重新路由（官方示例用途为第三方应用取消通话并通过 VoIP 重新路由）。
  2. 第三方应用必须在 `AndroidManifest.xml` 中注册继承自 `CallRedirectionService` 的服务（如 `.RedirectionService`），声明 `android.permission.BIND_CALL_REDIRECTION_SERVICE` 权限并配置 `android.telecom.CallRedirectionService` 的 `<intent-filter>`，以便系统拉起该服务。
  3. 在端侧诱骗攻击模型中，恶意应用常伪装为“智能防骚扰拨号”“国际低费率 VoIP”或“银行安全专线插件”等工具诱导用户下载并启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动时借 `RoleManager` 触发“通话重定向”系统角色授权弹窗

* **行为序列与强迫交互**：
  1. 根据官方规范，若应用未获用户授予通话重定向角色，系统绝不会启用其 `CallRedirectionService`。因此应用在启动时（`MainActivity.onCreate()`）需检查 `Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q`，获取 `Context.ROLE_SERVICE` 对应的 `RoleManager` 实例。
  2. 应用随后通过 `roleManager.isRoleAvailable(RoleManager.ROLE_CALL_REDIRECTION)` 与 `!roleManager.isRoleHeld(RoleManager.ROLE_CALL_REDIRECTION)` 判断角色是否可用且尚未持有。
  3. 当尚未持有该角色时，应用调用 `roleManager.createRequestRoleIntent(RoleManager.ROLE_CALL_REDIRECTION)` 生成授权 Intent，并通过 `startActivityForResult(intent, REDIRECT_ROLE_REQUEST_CODE)` 拉起系统确认对话框，提示用户确认是否允许该应用处理通话重定向，并在 `onActivityResult()` 中处理用户的选择结果。
  4. 受害者在应用伪装场景的引导下点击同意授予角色后，恶意服务即正式挂接至系统所有外呼通话的前置处理管道，单次授权即可接管后续全局外呼拦截与改道能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`onPlaceCall()` 命中外呼目标并调用 `redirectCall()` 静默改道

* **行为序列与强迫交互**：
  1. 当用户从设备发起任何呼出电话时，系统回调已获授权服务的 `onPlaceCall(handle: Uri, initialPhoneAccount: PhoneAccountHandle, allowInteractiveResponse: Boolean)` 方法。
  2. 在 `onPlaceCall()` 中，应用拥有三种核心处置能力：调用 `placeCallUnmodified()` 原样放行呼叫、调用 `cancelCall()` 直接取消通话，或修改 `handle`（目标电话号码 URI）与 `initialPhoneAccount`（`PhoneAccountHandle`）后调用 `redirectCall(handle, initialPhoneAccount, true)` 将本次呼叫重新路由至其他号码或通道。
  3. 在金融语音钓鱼（Vishing）场景下，当受害者产生警惕、挂断可疑来电并主动拨打银行卡背面官方客服电话核实时，恶意服务在 `onPlaceCall()` 中识别到银行官方号码，随即调用 `redirectCall()` 将外呼静默转接至诈骗团伙控制的坐席号码，精准击穿“挂断回拨官方号码核实”的反诈防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：掩盖转接痕迹并配合语音话术窃取凭据

* **行为序列与强迫交互**：
  1. 完成静默改道后，攻击者在部分变体中结合高仿原生通话界面或无障碍能力在屏幕继续展示原始拨打的银行官方号码，掩盖实际号码已被 `redirectCall()` 替换的事实。
  2. 受害者误以为自己正与主动回拨接通的银行官方客服通话，进而在诱导下交出银行卡密码、短信验证码或动态口令等核心凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方文档披露的 `CallRedirectionService` 清单注册、外呼接管与 `RoleManager` 角色请求核心代码（`RedirectACall.kt` 与 `AndroidManifest.xml`）：

* **1. `AndroidManifest.xml` 服务声明与高危权限绑定**
```xml
<service
    android:name=".RedirectionService"
    android:permission="android.permission.BIND_CALL_REDIRECTION_SERVICE">
    <intent-filter>
        <action android:name="android.telecom.CallRedirectionService"/>
    </intent-filter>
</service>
```

* **2. `CallRedirectionService` 外呼拦截、改道与取消实现（`RedirectACall.kt`）**
```kotlin
class RedirectionService : CallRedirectionService() {
    override fun onPlaceCall(
        handle: Uri,
        initialPhoneAccount: PhoneAccountHandle,
        allowInteractiveResponse: Boolean
    ) {
        // Determine if the call should proceed, be redirected, or cancelled.
        val callShouldProceed = true
        val callShouldRedirect = false
        when {
            callShouldProceed -> {
                placeCallUnmodified()
            }
            callShouldRedirect -> {
                // Update the URI to point to a different phone number or modify the
                // PhoneAccountHandle and redirect.
                redirectCall(handle, initialPhoneAccount, true)
            }
            else -> {
                cancelCall()
            }
        }
    }
}
```

* **3. 启动期检测与请求 `ROLE_CALL_REDIRECTION` 角色弹窗（`RedirectACall.kt`）**
```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Tell the system that you want your app to handle call redirects. This
        // is done by using the RoleManager to register your app to handle redirects.
        if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.Q) {
            val roleManager = getSystemService(Context.ROLE_SERVICE) as RoleManager
            // Check if the app needs to register call redirection role.
            val shouldRequestRole =
                roleManager.isRoleAvailable(RoleManager.ROLE_CALL_REDIRECTION) &&
                    !roleManager.isRoleHeld(RoleManager.ROLE_CALL_REDIRECTION)
            if (shouldRequestRole) {
                val intent = roleManager.createRequestRoleIntent(RoleManager.ROLE_CALL_REDIRECTION)
                startActivityForResult(intent, REDIRECT_ROLE_REQUEST_CODE)
            }
        }
    }

    companion object {
        private const val REDIRECT_ROLE_REQUEST_CODE = 1
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [通話をリダイレクトする (CallRedirectionService) - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app/redirect-a-call?hl=ja)
