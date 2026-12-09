# [事件] Android 18（targetSdkVersion 38，2026-12-05发布）反NFC中继钓鱼细粒度金融AID权限门禁与EXIF GPS静默剥离

* **攻击类型**：高危权限诱导与系统权限架构防护（反 NFC 中继钓鱼金融支付 AID 细粒度权限拆分 + `ACTION_GET_CONTENT` 相册选图 EXIF GPS 位置元数据默认剥离）
* **活跃时间与地区**：Android 18 官方《新機能と動作の変更》（面向 `targetSdkVersion 38` 及以上应用） · 全球 · 影响所有注册金融/支付 AID 卡模拟服务或读卡器模式通信的应用、调用 `Intent.ACTION_GET_CONTENT` 读取媒体位置元数据（依赖 `ACCESS_MEDIA_LOCATION`）的应用，以及 `WebView` 加载 `content://` URI 与系统智能组件（PCC 沙箱）
* **涉事软件与样本**：涉事系统权限与 API 包括通用权限 `android.permission.NFC`、新增专用普通级权限 `android.permission.NFC_PAYMENT_AID_CE`（HCE 卡模拟支付服务）与 `android.permission.NFC_PAYMENT_AID_READER`（外部支付卡读卡器模式）、`NfcAdapter.getAidsForPaymentPermission()`、`HostApduService`、`OffHostApduService`、`NfcAdapter.enableReaderMode()`、`IsoDep.transceive()`、受保护金融 AID 前缀示例（Visa `A000000003`、Mastercard `A000000004`、`2PAY.SYS.DDF01`）、媒体位置权限 `ACCESS_MEDIA_LOCATION`、意图扩展参数 `MediaStore.EXTRA_REQUEST_LOCATION_METADATA_ACCESS`、`MediaStore.setRequireOriginal()`；无关联恶意样本、包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通用 NFC 权限过宽与相册位置元数据伴随泄露的旧态风险面

* **行为序列与强迫交互**：
  1. 在 NFC 支付安全方面：Android 18 之前的系统将所有 NFC 通信统一归口于宽泛的 `android.permission.NFC` 权限下，未将高敏金融支付应用标识（Application Identifier，AID）交互独立设门。原文指出，当前已出现广泛利用 Android 设备在 POS 终端或支持 NFC 的 ATM 机上拦截并重放非接触式支付卡交易的 NFC 中继钓鱼攻击（NFC relay phishing attacks）。
  2. 在媒体位置隐私方面：此前应用以媒体 MIME 类型发起 `Intent.ACTION_GET_CONTENT` 打开系统照片选择器（PhotoPicker）时，只要调用方应用持有广泛的运行时存储位置权限 `ACCESS_MEDIA_LOCATION`，系统即会直接共享照片中的位置元数据，未能按单次选图会话进行细粒度用户确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 18 拆分金融 AID 双专用权限门禁（反 NFC 中继钓鱼）

* **行为序列与强迫交互**：
  1. Android 18 在《NFC フィッシング攻撃からの保護》（Protection against NFC phishing attacks）中，将金融交易访问从通用 `android.permission.NFC` 中拆分出来，引入两个专用普通级（normal-level）细粒度权限：
     - `android.permission.NFC_PAYMENT_AID_CE`：面向主机卡模拟（HCE）支付服务（注册包含金融/支付 AID 组的 `HostApduService` 或 `OffHostApduService`）。
     - `android.permission.NFC_PAYMENT_AID_READER`：面向与外部支付卡交互的读卡器模式应用（通过 `NfcAdapter.enableReaderMode()` / `IsoDep.transceive()` 向外部 NFC 卡发送针对支付 AID 的 APDU `SELECT` 指令）。
  2. 系统同时提供 `NfcAdapter.getAidsForPaymentPermission()` 接口，供应用查询平台强制保护的支付 AID 前缀列表（文档列举受保护金融/支付 AID 示例包括 Visa 的 `A000000003`、Mastercard 的 `A000000004` 及 `2PAY.SYS.DDF01`）。
  3. 强制拦截结果：若应用未持有 `NFC_PAYMENT_AID_CE` 而尝试注册包含受保护支付 AID 的卡模拟服务，NFC 协议栈将直接拒绝整个 AID 组的注册；若读卡器模式应用未持有 `NFC_PAYMENT_AID_READER` 而发送匹配受保护支付 AID 的 APDU `SELECT` 指令，系统将直接抛出运行时 `SecurityException`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：PhotoPicker（ACTION_GET_CONTENT）解耦权限与 EXIF GPS 静默剥离

* **行为序列与强迫交互**：
  1. 面向 Android 18（`targetSdkVersion 38`）及以上的应用通过 `Intent.ACTION_GET_CONTENT` 配合媒体 MIME 类型启动照片选择器时，位置信息共享与宽泛权限 `ACCESS_MEDIA_LOCATION` 彻底解耦（与 `MediaStore.ACTION_PICK_IMAGES` 行为保持一致），转为按单次会话（per-session）单独授权。
  2. 调用方应用若确实需要获取位置元数据，必须在发起 `ACTION_GET_CONTENT` 时显式设置意图扩展字段 `MediaStore.EXTRA_REQUEST_LOCATION_METADATA_ACCESS` 为 `true`，此时 PhotoPicker 界面会向用户展示本会话专属的位置共享开关；用户决定为最终结果，若应用未请求该扩展字段或被用户拒绝，系统默认静默返回已剥离 EXIF GPS 坐标的媒体文件。
  3. 若下游应用或第三方媒体库仅凭持有 `ACCESS_MEDIA_LOCATION` 而直接调用 `MediaStore.setRequireOriginal(photoUri)` 或追加 `requireOriginal=1` 尝试打开原始流，在未请求位置访问或遭用户拒绝时，`contentResolver.openInputStream(originalUri)` 将抛出未处理的 `UnsupportedOperationException`，应用需捕获异常并回退至默认脱敏 URI。
  4. 向下兼容边界：运行 Android 17 及以下系统的设备、在 `targetSdkVersion <= 37` 时期持久化获得的 URI，以及尚未接收对应 Mainline 模块更新的 Android 18+ 设备，仍会回退检查 `ACCESS_MEDIA_LOCATION`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：配套 WebView 与 Private Compute Core（PCC）沙箱边界收紧

* **行为序列与强迫交互**：
  1. 在同一 Android 18（`targetSdkVersion 38`）规范中，`WebSettings.getAllowContentAccess()` 的默认值由 `true` 改为 `false`，默认阻断 `WebView` 通过 `loadUrl()`、`<iframe>`、`<img>`、`fetch()` 访问 `content://` URI（未显式开启时返回 `ERR_ACCESS_DENIED`），防止恶意网页内容借宿主应用权限读取私有 Content Provider 数据。
  2. 针对系统智能服务（`PCC フレームワークの適用と制限`），`system_server` 要求目标为 Android 18+ 的配置型系统智能服务必须声明 `android:privateComputeCore="true"` 或 `android:isolatedProcess="true"`，非 PCC 进程发起的 `AudioRecord` / `MediaRecorder` 采集将不再享有隐私指示灯豁免，强制展示状态栏麦克风或摄像头隐私指示符。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* 本篇来源为 Android 18 官方新特性与行为变更文档（非恶意软件逆向报告）。原文提供的核心清单与 API 配置片段如下：

1. **AndroidManifest.xml 金融支付 AID 权限声明（NFC_PAYMENT_AID_CE / NFC_PAYMENT_AID_READER）**：

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.NFC_PAYMENT_AID_CE" />
    <uses-permission android:name="android.permission.NFC_PAYMENT_AID_READER" />
</manifest>
```

2. **PhotoPicker 按会话显式请求位置元数据与异常回退处理**：

```kotlin
val intent = Intent(Intent.ACTION_GET_CONTENT).apply {
    type = "image/*"
    putExtra(MediaStore.EXTRA_REQUEST_LOCATION_METADATA_ACCESS, true)
}

val originalUri = MediaStore.setRequireOriginal(photoUri)
val inputStream = try {
    contentResolver.openInputStream(originalUri)
} catch (e: UnsupportedOperationException) {
    contentResolver.openInputStream(photoUri)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [新機能と動作の変更 (Android 18) - Android Developers](https://developer.android.com/about/versions/18/features-and-changes?hl=ja)
