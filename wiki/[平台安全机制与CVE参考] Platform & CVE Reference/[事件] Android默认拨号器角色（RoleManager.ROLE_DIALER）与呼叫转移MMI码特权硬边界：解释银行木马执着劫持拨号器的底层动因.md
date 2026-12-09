# [事件] Android默认拨号器角色（RoleManager.ROLE_DIALER）与呼叫转移MMI码特权硬边界：解释银行木马执着劫持拨号器的底层动因

* **攻击类型**：高危权限诱导（系统默认角色切换诱骗） / Android `RoleManager.ROLE_DIALER` 权限边界机制与银行木马呼叫转移 MMI 码劫持底层动因分析
* **活跃时间与地区**：Android 平台长期架构规范（涵盖 Android M / API 27–28+ 至 `RoleManager` 现代版本，归档于 2026 年 12 月） · 全球范围（Android 生态通用电信子系统规则；原文为 Android Developers 官方开发与 API 参考文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：核心权限机制为 Android `RoleManager.ROLE_DIALER`、`InCallService`（`android.permission.BIND_INCALL_SERVICE`）、`ConnectionService`（`MANAGE_OWN_CALLS` / `BIND_TELECOM_CONNECTION_SERVICE`）、`TelecomManager.placeCall(Uri, Bundle)`、`Intent.ACTION_CALL`（`android.intent.action.CALL`，依赖 `Manifest.permission.CALL_PHONE`）及 `Intent.ACTION_DIAL`（`android.intent.action.DIAL`）；对抗利用主体为试图静默执行呼叫转移 MMI 控制码与接管通话界面的 Android 银行木马及金融欺诈软件（原文未披露单一恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用清单伪装与拨号器角色准入条件满足

* **行为序列与强迫交互**：
  1. 根据 Android Developers 官方《构建默认手机应用》规范，任何希望成为系统默认拨号器/电话应用（`RoleManager.ROLE_DIALER`）的程序，必须同时满足两项硬性准入条件：其一，在清单中声明并处理 `Intent#ACTION_DIAL`（支持 `tel:` URI 架构并提供去电拨号键盘界面）；其二，完整实现 `InCallService` API 以接管系统来电界面与通话中界面（声明 `android.permission.BIND_INCALL_SERVICE`、`android:exported="true"`，并配置元数据 `android.telecom.IN_CALL_SERVICE_UI` 与 `android.telecom.IN_CALL_SERVICE_RINGING`）。
  2. 现代银行木马或冒充“防骚扰/通话安全助手”的欺诈应用在打包阶段即按此官方接口规范在 `AndroidManifest.xml` 中注册上述组件与 Intent Filter，使其具备合法申请系统默认拨号器角色的技术资格。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：调用 `RoleManager` 诱导用户切换默认电话应用

* **行为序列与强迫交互**：
  1. 恶意应用安装并首次运行后，调用系统 `RoleManager.createRequestRoleIntent(RoleManager.ROLE_DIALER)` 配合 `startActivityForResult` 触发系统原生的“设为默认电话应用”授权弹窗。
  2. 在真实社会工程学诱导场景中，木马往往以“开启来电识别、防诈骗拦截或替换美化通话界面”等话术引导用户点击确认；一旦 `onActivityResult` 返回 `Activity.RESULT_OK`，该应用即正式取代系统预装拨号器占据 `RoleManager.ROLE_DIALER` 角色。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：绕过非默认应用降级限制与 `InCallService` 全通话界面接管

* **行为序列与强迫交互**：
  1. 获得 `RoleManager.ROLE_DIALER` 角色后，恶意应用同时解锁两项决定性的系统特权边界：
     - **呼叫转移 MMI 码免降级硬边界突破**：Android `Intent.ACTION_CALL` 官方 API 规范明确限定，“仅当使用此 Intent 的应用被设置为默认拨号器或系统拨号器时，才可用于直接拨打呼叫转移 MMI 控制码；任何其他应用尝试使用 `ACTION_CALL` 拨打呼叫转移 MMI 码，系统都会将其强制视同使用 `ACTION_DIAL` 一样处理”（即仅打开拨号盘界面并等待用户手动点击发起通话）。因此，唯有劫持成为默认拨号器，木马才能绕过强制降级并直接下发呼叫转移 MMI 指令。
     - **全量来电界面与响铃控制权（非车载模式）**：在设备通话且非车载模式下，Telecom 框架通过 `InCallService#onCallAdded(Call)` 将所有来电状态交由默认电话应用处理；木马通过自定义 `InCallService` UI 与 `NotificationManager` 高优先级通知通道（`setFullScreenIntent`），可在用户无感情况下完全替换或隐藏原生通话界面（如官方通话应用界面示例所示），并控制是否播放铃声或直接对特定来电执行拦截操作。
  2. 需要遵循的平台约束还包括：若持有 `ROLE_DIALER` 的应用在绑定时返回 `null` 的 `InCallService`，或运行时通过 `PackageManager.setComponentEnabledSetting` 停用其 `InCallService`，`RoleManager` 会自动将其移出该角色并关闭应用，Telecom 回退至预装拨号器；同时紧急呼叫始终由预装拨号器接管，使用 `ACTION_CALL` 拨打紧急号码会被系统提升至预装拨号器的 `ACTION_DIAL` 确认流程。

![阶段 3 实景（报告原图）：Android 官方构建默认手机应用指南展示的应用自定义通话与拨号界面示例](../assets/report_screenshots/p1_perm/developer-android-com-86a31126c7_ea28f707.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默配置呼叫转移并阻断风控核验回拨

* **行为序列与强迫交互**：
  1. 在银行木马实战收割阶段，持有 `ROLE_DIALER` 角色的应用一方面可直接利用 `ACTION_CALL` 或官方推荐的 `TelecomManager.placeCall(Uri, Bundle)` 静默发起呼叫转移 MMI 控制码，将银行语音验证码或人工风控核验来电转接至攻击者号码；另一方面亦可借助 `InCallService` 隐藏真实银行风控或反诈劝阻来电的 UI 与提示铃声，确保盗刷与账户接管过程不被受害者察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android `Intent.ACTION_CALL` 呼叫转移 MMI 码官方特权硬边界原文（来自 Intent API Reference）**：
  ```text
  Note: This Intent can only be used to dial call forwarding MMI codes if the application using this intent is set as the default or system dialer. The system will treat any other application using this Intent for the purpose of dialing call forwarding MMI codes as if the ACTION_DIAL Intent was used instead.
  Note: An app filling the RoleManager.ROLE_DIALER role should use android.telecom.TelecomManager.placeCall(Uri,Bundle) to place calls rather than relying on this intent.
  ```

* **默认电话应用清单注册与角色申请核心代码（来自 Android Developers 官方指南）**：
  * **声明 `InCallService` 以接管通话界面与响铃**：
    ```xml
    <service
        android:name="your.package.YourInCallServiceImplementation"
        android:permission="android.permission.BIND_INCALL_SERVICE"
        android:exported="true">
        <meta-data
            android:name="android.telecom.IN_CALL_SERVICE_UI"
            android:value="true" />
        <meta-data
            android:name="android.telecom.IN_CALL_SERVICE_RINGING"
            android:value="true" />
        <intent-filter>
            <action android:name="android.telecom.InCallService"/>
        </intent-filter>
    </service>
    ```
  * **声明处理 `ACTION_DIAL`（含 `tel:` URI）**：
    ```xml
    <activity
        android:name="your.package.YourDialerActivity"
        android:label="@string/yourDialerActivityLabel">
        <intent-filter>
            <action android:name="android.intent.action.DIAL" />
            <category android:name="android.intent.category.DEFAULT" />
        </intent-filter>
        <intent-filter>
            <action android:name="android.intent.action.DIAL" />
            <category android:name="android.intent.category.DEFAULT" />
            <data android:scheme="tel" />
        </intent-filter>
    </activity>
    ```
  * **请求 `RoleManager.ROLE_DIALER` 系统默认角色**：
    ```java
    private static final int REQUEST_ID = 1;

    public void requestRole() {
        RoleManager roleManager = (RoleManager) getSystemService(ROLE_SERVICE);
        Intent intent = roleManager.createRequestRoleIntent(RoleManager.ROLE_DIALER);
        startActivityForResult(intent, REQUEST_ID);
    }
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [构建默认手机应用 | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app?hl=zh-cn)
  * [Intent | API reference - Android Developers](https://developer.android.com/reference/android/content/Intent)
