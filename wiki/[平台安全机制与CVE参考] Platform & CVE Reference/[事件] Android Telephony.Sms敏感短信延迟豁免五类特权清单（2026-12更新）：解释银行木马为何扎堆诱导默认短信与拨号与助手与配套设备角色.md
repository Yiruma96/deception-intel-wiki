# [事件] Android Telephony.Sms敏感短信延迟豁免五类特权清单（2026-12更新）：解释银行木马为何扎堆诱导默认短信与拨号与助手与配套设备角色

* **攻击类型**：高危权限诱导 · 默认系统角色与短信读取豁免特权面滥用（针对含 SMS Retriever Hash 的敏感短信 3 小时延迟防护之角色绕过机制）
* **活跃时间与地区**：2026-12-04 UTC 官方 API 文档更新 · 全球（Android 平台通用机制；原文为 Android Developers 官方参考文档，未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事系统类与 API 为 `android.provider.Telephony.Sms`、`android.telephony.SmsManager`、`Telephony.Sms.getDefaultSmsPackage`、`Telephony.Sms.Intents.SMS_DELIVER_ACTION`、`SmsManager.FinancialSmsCallback`；涉及权限与特权角色包括 `READ_SMS`、`SEND_SMS`、`Manifest.permission.SMS_FINANCIAL_TRANSACTIONS`、`android.Manifest.permission.READ_PRIVILEGED_PHONE_STATE`、`SYSTEM_UI_INTELLIGENCE` 角色、默认短信应用（The default SMS app）、默认助手应用（The default Assistant app）、默认拨号器应用（The default Dialer app）、运营商应用（Carrier apps）、已连接设备伴侣应用（Connected device companion apps）、系统应用（System apps）以及已知签名者应用（Known signer apps）；无独立恶意软件家族、包名、C2 或样本哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规短信读取权限受限（3 小时延迟访问屏障）

* **行为序列与强迫交互**：
  1. 根据 Android Developers 于 2026 年 12 月 4 日更新的 `android.provider.Telephony.Sms` 官方文档，系统针对包含 SMS Retriever Hash（应用签名证书 SHA-256 哈希经 Base64 编码后截取前 11 个字符）的文本短信实施访问延迟限制。
  2. 常规应用在收到此类含一次性校验摘要的敏感短信后，对短信内容的访问会被系统延迟 **3 小时**（`delayed by 3 hours after reception`），从而阻断普通窃密应用在验证码有效期内瞬时截获短信内容。
  3. 仅依赖普通 `READ_SMS` 权限的恶意应用无法在短信到达时立即读取受保护的验证码短信，因此必须转向获取官方文档明确列出的豁免身份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：对照官方延迟豁免清单选定特权角色诱导路径

* **行为序列与强迫交互**：
  1. `Telephony.Sms` 文档明确规定：若应用持有 `READ_SMS` 权限且同时属于八类特定豁免应用之一，即可豁免上述 3 小时延迟限制，并在短信到达瞬间立即访问短信内容（`exempt from this delay, and can access these SMS messages immediately upon receipt, if they hold the READ_SMS permission`）。
  2. 官方文档列出的全部八类豁免应用为：
     - 默认短信应用（The default SMS app）
     - 默认助手应用（The default Assistant app）
     - 默认拨号器应用（The default Dialer app）
     - 运营商应用（Carrier apps）
     - 已连接设备伴侣应用（Connected device companion apps）
     - 系统应用（System apps）
     - 已知签名者应用（Known signer apps）
     - 持有 `SYSTEM_UI_INTELLIGENCE` 角色的应用（The `SYSTEM_UI_INTELLIGENCE` role holding app）
  3. 扣除系统预置应用（System apps）、运营商应用（Carrier apps）、已知签名者应用（Known signer apps）与系统级 `SYSTEM_UI_INTELLIGENCE` 角色后，第三方应用可通过端侧用户交互申请或诱导切换的核心特权面集中于：**默认短信应用**、**默认助手应用**、**默认拨号器应用**与**已连接设备伴侣应用**（以及在特定条件下的金融短信通道），这也从平台机制层面解释了银行木马为何扎堆诱导用户授予上述角色。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导授予默认角色或配置环境探测

* **行为序列与强迫交互**：
  1. 攻击者或恶意应用引导用户在系统默认应用设置或对应角色/伴侣设备授权交互中，将恶意应用设为**默认短信应用**、**默认助手应用**或**默认拨号器应用**，或将其配对为**已连接设备伴侣应用**，同时配合申请 `READ_SMS` 权限。
  2. 若恶意应用需要探测设备当前配置的默认短信应用包名，在 Android 11 及以上版本中可通过在 `AndroidManifest.xml` 中声明 `<queries>` 节点查询响应 `android.provider.Telephony.SMS_DELIVER`（即 `Telephony.Sms.Intents.SMS_DELIVER_ACTION`）的包，随后调用 `Telephony.Sms.getDefaultSmsPackage(Context)` 获取当前默认短信应用包名或判断自身是否已取得默认短信身份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：瞬时窃取短信与借助 `SmsManager` 操控收发记录

* **行为序列与强迫交互**：
  1. 一旦恶意应用同时满足 `READ_SMS` 与上述豁免身份（如默认短信、默认助手、默认拨号器或已连接设备伴侣应用），即可绕过 3 小时延迟限制，在短信抵达设备瞬间通过 `Telephony.Sms` 及其子表（`Inbox`、`Conversations` 等）直接读取含 SMS Retriever Hash 的敏感短信正文（`BODY`）与发信方地址（`ADDRESS`）。
  2. 若应用具备 `Manifest.permission.SEND_SMS` 权限，还可通过 `SmsManager`（如 `sendTextMessage`、`sendMultipartTextMessage`、`sendDataMessage`）执行文本、分片或指定端口的数据短信发送。根据 `SmsManager` 文档：自 Android 4.4（API 级别 19）起，**当且仅当**应用未被选为默认短信应用时，系统才会自动将其通过 `sendTextMessage` / `sendMultipartTextMessage` 发送的短信写入 SMS Provider；而**默认短信应用**始终自行负责将已发送短信写入 SMS Provider——这意味着一旦恶意应用夺取默认短信角色，即可在发送外泄或扩散短信后自行决定是否写入本地短信数据库以隐藏发送痕迹。
  3. 此外，`SmsManager` 文档还披露了与金融及底层配置相关的敏感接口能力：
     - `getSmsMessagesForFinancialApp`：需持有 `Manifest.permission.SMS_FINANCIAL_TRANSACTIONS`，可通过 `SmsManager.FinancialSmsCallback` 异步获取 `CursorWindow` 中的短信消息。
     - `getSmscAddress()`：要求应用为默认短信应用，或持有 `android.Manifest.permission.READ_PRIVILEGED_PHONE_STATE`，或具备运营商特权（carrier privileges），用于读取 (U)SIM 中的 SMSC 短信中心地址。
     - 针对高费率短号码与高频发送限制，系统通过 `RESULT_ERROR_SHORT_CODE_NEVER_ALLOWED`、`RESULT_ERROR_SHORT_CODE_NOT_ALLOWED` 与 `RESULT_UNEXPECTED_EVENT_STOP_SENDING` 等状态码反映用户拒绝或取消短号码发送弹窗的行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* 以下核心 API 定义、Manifest 查询配置与权限约束均摘自 Android Developers 官方文档原文：

1. **Android 11+ 查询默认短信应用所需的 Manifest 声明与调用接口（`Telephony.Sms`）**：
```xml
<queries>
  <intent>
    <action android:name="android.provider.Telephony.SMS_DELIVER"/>
  </intent>
</queries>
```
```java
public static String getDefaultSmsPackage (Context context)
```
* 搭配 `Telephony.Sms.CONTENT_URI`（`Telephony.TextBasedSmsColumns` 字段 `ADDRESS`、`BODY`、`DATE`、`DATE_SENT`、`SUBSCRIPTION_ID`、`THREAD_ID`、`TYPE` 等）访问文本短信数据。

2. **敏感短信 3 小时延迟豁免清单（`Telephony.Sms` 原文列举）**：
```text
Access to SMS Messages containing an SMS retriever hash (Base64 encoded SHA256 hash of an
app's signing certificate, truncated to 11 characters) is delayed by 3 hours after reception.
However, certain apps are exempt from this delay, and can access these SMS messages
immediately upon receipt, if they hold the READ_SMS permission. These exempted apps are:
- The default SMS app
- The default Assistant app
- The default Dialer app
- Carrier apps
- Connected device companion apps
- System apps
- Known signer apps
- The SYSTEM_UI_INTELLIGENCE role holding app
```

3. **短信发送、金融短信回调与 SMSC 读取接口（`SmsManager`）**：
```java
// 需 Manifest.permission.SEND_SMS；默认短信应用需自行负责写入 SMS Provider
public void sendTextMessage(String destinationAddress, String scAddress, String text, PendingIntent sentIntent, PendingIntent deliveryIntent)
public void sendMultipartTextMessage(String destinationAddress, String scAddress, ArrayList<String> parts, ArrayList<PendingIntent> sentIntents, ArrayList<PendingIntent> deliveryIntents)
public void sendDataMessage(String destinationAddress, String scAddress, short destinationPort, byte[] data, PendingIntent sentIntent, PendingIntent deliveryIntent)

// 需 Manifest.permission.SMS_FINANCIAL_TRANSACTIONS
public void getSmsMessagesForFinancialApp(Bundle params, Executor executor, SmsManager.FinancialSmsCallback callback)

// 需默认短信应用身份、READ_PRIVILEGED_PHONE_STATE 或运营商特权
public String getSmscAddress()
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Telephony.Sms | API reference - Android Developers](https://developer.android.com/reference/android/provider/Telephony.Sms)
  * [SmsManager | API reference - Android Developers](https://developer.android.com/reference/android/telephony/SmsManager)
