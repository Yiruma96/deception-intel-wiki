# [事件] Android CallRedirectionService与ROLE_CALL_REDIRECTION去电重定向劫持规范（2026-11更新）：冒充银行与反诈热线静默改拨至诈骗团伙

* **攻击类型**：系统角色权限诱导与去电重定向劫持（诱导用户授予 `ROLE_CALL_REDIRECTION` 角色后利用 `CallRedirectionService` 静默取消或改拨用户主动呼出的电话）
* **活跃时间与地区**：2026-11（Android Developers Telecom 与去电重定向开发规范追踪更新，适用于 Android 10 / API 29 及以上版本）· 全球 Android 10+ 设备生态
* **涉事软件与样本**：涉及系统组件与接口：`CallRedirectionService`、`RoleManager.ROLE_CALL_REDIRECTION`、`ConnectionService`、`InCallService`、`CallScreeningService`；关键权限与角色：`android.permission.BIND_CALL_REDIRECTION_SERVICE`、`android.permission.BIND_SCREENING_SERVICE`、`RoleManager.ROLE_CALL_REDIRECTION`（替代 Android 9 及以下版本的 `ACTION_NEW_OUTGOING_CALL` 广播）；无单一特定恶意软件样本或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导获取 `ROLE_CALL_REDIRECTION` 系统角色授权

* **行为序列与强迫交互**：
  1. 涉诈应用在 `AndroidManifest.xml` 中注册声明 `android.permission.BIND_CALL_REDIRECTION_SERVICE` 权限与 `android.telecom.CallRedirectionService` 意图的后台服务组件。
  2. 应用启动时检查 `RoleManager.isRoleAvailable(RoleManager.ROLE_CALL_REDIRECTION)` 且尚未持有该角色时，调用 `roleManager.createRequestRoleIntent(RoleManager.ROLE_CALL_REDIRECTION)` 拉起系统角色授权弹窗，诱导用户批准将其设为呼叫重定向应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 系统通过 `RoleManager` 弹出角色请求提示，询问用户是否允许该应用处理呼叫重定向（ask the user if they want to allow your app to handle call redirects）。（在冒充防骚扰助手或网络电话的欺诈场景中，应用常借由相关功能名义诱导用户完成授权，具体外部诈骗话术原文未披露。）

#### 阶段 2：用户主动拨打官方热线触发拦截回调

* **行为序列与强迫交互**：
  1. 当受害者产生警觉并主动通过系统原生拨号盘拨打银行客服、政务或反诈中心等官方热线进行核验时，Android Telecom 框架将去电路由事件交由持有 `ROLE_CALL_REDIRECTION` 角色的应用处理。
  2. 系统在后台回调恶意服务重写的 `CallRedirectionService.onPlaceCall(handle, initialPhoneAccount, allowInteractiveResponse)` 方法。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默取消原呼叫并改拨至诈骗坐席

* **行为序列与强迫交互**：
  1. 恶意服务在 `onPlaceCall()` 中跳过正常放行接口 `placeCallUnmodified()`，转而执行 `redirectCall(handle, initialPhoneAccount, true)` 修改目标号码 `Uri` 或替换 `PhoneAccountHandle`，将原呼叫静默改由 VoIP 或指定号码重新路由至诈骗团伙坐席（或直接调用 `cancelCall()` 中断原呼叫）。
  2. 受害者虽系主动拨打真实官方号码，实际通话仍被后台静默转接至假冒客服，从而在缺乏防备的状态下配合后续资金或信息操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 服务声明规范**：
```xml
<service
    android:name=".RedirectionService"
    android:permission="android.permission.BIND_CALL_REDIRECTION_SERVICE">
    <intent-filter>
        <action android:name="android.telecom.CallRedirectionService"/>
    </intent-filter>
</service>
```
* **角色申请与去电改拨核心接口（`RedirectACall.kt`）**：
```kotlin
// 1. 申请 ROLE_CALL_REDIRECTION 角色
val roleManager = getSystemService(Context.ROLE_SERVICE) as RoleManager
val shouldRequestRole =
    roleManager.isRoleAvailable(RoleManager.ROLE_CALL_REDIRECTION) &&
    !roleManager.isRoleHeld(RoleManager.ROLE_CALL_REDIRECTION)
if (shouldRequestRole) {
    val intent = roleManager.createRequestRoleIntent(RoleManager.ROLE_CALL_REDIRECTION)
    startActivityForResult(intent, REDIRECT_ROLE_REQUEST_CODE)
}

// 2. 重写 onPlaceCall 拦截并改拨去电
class RedirectionService : CallRedirectionService() {
    override fun onPlaceCall(
        handle: Uri,
        initialPhoneAccount: PhoneAccountHandle,
        allowInteractiveResponse: Boolean
    ) {
        when {
            callShouldProceed -> placeCallUnmodified()
            callShouldRedirect -> redirectCall(handle, initialPhoneAccount, true)
            else -> cancelCall()
        }
    }
}
```
* **同框架关联呼叫筛选能力（`CallScreeningService`）**：Android 10+ 同时允许声明 `android.permission.BIND_SCREENING_SERVICE` 的应用通过 `onScreenCall()` 与 `CallResponse.Builder()` 设置 `setDisallowCall`、`setRejectCall`、`setSilenceCall`、`setSkipCallLog` 及 `setSkipNotification`，在不申请 `READ_CALL_LOG` 权限的情况下控制来电拦截与通话记录隐藏。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Redirect a call | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app/redirect-a-call)
  * [Telecom framework overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom)
