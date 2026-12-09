# [事件] Android 14+部分相册授权（READ_MEDIA_VISUAL_USER_SELECTED）与AEP Photo Picker强制准则（2026-08更新）：封堵相册助记词批量扫图窃密

* **攻击类型**：全量相册读取权限诱导与 OCR 批量扫图窃密对抗 · 利用 Android 14+ 部分照片和视频访问（Selected Photos Access）、免权限 Photo Picker 及 Google Play AEP 准则识别并封堵强索全量存储权限的窃密/恶意 App
* **活跃时间与地区**：Android 14（API 34）引入 `READ_MEDIA_VISUAL_USER_SELECTED`；Google Play AEP Photo Picker 准则关联 2026-08（文档采集于 2026-12）· 全球 Android 设备与 Google Play 生态 · 量化机制上限：应用通过 Photo Picker 持久化持有的媒体文件 URI 授权上限为 5,000 项（超出后按 FIFO 移除最早授权）
* **涉事软件与样本**：涉及系统权限 `android.permission.READ_MEDIA_VISUAL_USER_SELECTED`、`android.permission.READ_MEDIA_IMAGES`、`android.permission.READ_MEDIA_VIDEO`、`android.permission.READ_EXTERNAL_STORAGE`、`android.permission.ACCESS_MEDIA_LOCATION`；涉及组件 `PickVisualMedia` / `PickMultipleVisualMedia`、`MediaStore`、`QUERY_ARG_LATEST_SELECTION_ONLY`、`com.google.android.gms.metadata.ModuleDependencies` 与 AEP 准则编号 `AEP-PP-GAA` / `AEP-PP-GAB`（豁免条款 `AEP-PP-EAA` / `AEP-PP-EAB` / `AEP-PP-EAC`）；潜在对立样本类型包括强索全量相册读取权限并通过 OCR 批量扫描助记词截图与身份证件的窃密木马（如 SparkCat 类）；原文未披露具体涉案包名、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：常规选图场景刻意绕开免权限 Photo Picker

* **行为序列与强迫交互**：
  1. 按照 Google Play 应用体验计划（Apps Experience Program, AEP）发布的《AEP guideline: Photo Picker》强制规范：`AEP-PP-GAA` 要求所有提示用户选择照片或视频的主流程必须集成标准或嵌入式 Android Photo Picker；`AEP-PP-GAB` 要求应用启动 Photo Picker 以保障对本地与云端媒体资源的完整检索访问（仅请求相册权限或管理受限访问状态不满足合规要求）。仅核心用例确需对照片执行批量操作（`AEP-PP-EAA`，须向 Play 审核团队提供批量处理证据与核验指引）、仅访问自身私有存储专有照片（`AEP-PP-EAB`）或获批等效替代框架（`AEP-PP-EAC`）的应用方可申请豁免。
  2. 常规 Android Photo Picker 通过 Jetpack `androidx.activity`（1.7.0+）的 `PickVisualMedia` / `PickMultipleVisualMedia` 契约拉起（半屏选择器 UI，不支持的旧设备自动回退 `ACTION_OPEN_DOCUMENT`，Android 4.4–10 及 Android Go 11–12 可经 Google Play 服务自动下发兼容模块），**全程无需声明任何存储权限**，天然隔离整机相册。
  3. 试图扫描全机相册（例如定位加密货币助记词截图、银行卡与身份证照片）的恶意或过度索权应用，尽管业务流程仅需上传单张或少量图片，仍刻意放弃 Photo Picker，转而在清单中声明 `READ_MEDIA_IMAGES` / `READ_MEDIA_VIDEO` 以图触发系统存储授权弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Android 标准 Photo Picker 网格选图界面，免声明任何存储权限即可由用户点选授权单张或指定媒体文件](../assets/report_screenshots/p1_perm/developer-android-com-9189359e03_9b11062b.png)

#### 阶段 2：Android 14+ 权限弹窗诱导用户避开“部分授权”改选“全部允许”

* **行为序列与强迫交互**：
  1. 在运行 Android 14（API 34）及以上版本且 `targetSdk >= 34` 的设备上，当应用请求 `READ_MEDIA_IMAGES` 或 `READ_MEDIA_VIDEO` 时，系统自动启用“部分照片和视频访问（Selected Photos Access）”，在系统权限弹窗向用户提供三个选项：`"Select photos and videos"`（选择照片和视频 / 仅允许部分访问）、`"Allow all"`（全部允许）以及 `"Don't allow"`（不允许）。
  2. 若应用未适配 `READ_MEDIA_VISUAL_USER_SELECTED` 权限，系统会将其运行于**兼容模式（Compatibility mode）**：一旦用户点选 `"Select photos and videos"`，系统仅在当前应用会话期间临时授予 `READ_MEDIA_IMAGES`/`READ_MEDIA_VIDEO`，当应用切入后台或被用户关闭后即收回授权；若应用已适配 `READ_MEDIA_VISUAL_USER_SELECTED`，则允许用户后续在应用内通过 `"Manage"` 重新挑选部分照片，或基于 `QUERY_ARG_LATEST_SELECTION_ONLY`（Android 15+ 或扩展版本 ≥ 12 的 Android 14）仅查询最新一次选定集合。
  3. 正因部分授权机制会阻止应用读取用户未勾选的其他敏感相册图片，窃密木马会竭力诱导用户绕过 `"Select photos and videos"` 而点击 `"Allow all"` 授予全量读取权；此外，若设备从 Android 13 或更低版本升级至 Android 14 且此前已授全量权限，系统默认保留其全量读取权（除非被用户手动收回、受企业策略限制或触发权限自动重置）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Android 14 Selected Photos Access 系统授权弹窗（包含 Select photos and videos / Allow all / Don't allow）及用户仅勾选 5 张照片的交互流程](../assets/report_screenshots/p1_perm/developer-android-com-be06b046e3_c9cd9728.png)

![阶段 2 实景（报告原图）：Android 14+ 已获部分授权后的应用内重新选图（Reselection）流程，点击 Manage 横幅可增选目标照片至 Allow (6)](../assets/report_screenshots/p1_perm/developer-android-com-be06b046e3_f8b0d989.png)

#### 阶段 3：全量相册枚举（`MediaStore`）与单次/持久授权边界对抗

* **行为序列与强迫交互**：
  1. 一旦诱骗用户点选 `"Allow all"`，恶意应用即可通过 `ContentResolver.query` 遍历 `MediaStore.Images.Media` 全量图片列表（包含原图名称、大小、MIME 类型与路径 URI），在后台批量执行 OCR 扫描或直接回传敏感照片；反之，若用户坚守 `"Select photos and videos"` 或使用 Photo Picker，恶意应用在 `MediaStore` 中仅能查询到用户显式放行的极少数 URI，且访问权随会话结束或设备重启失效。
  2. 即使应用调用 `contentResolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION)` 持久化保存 Photo Picker 选中的媒体 URI，系统对单一应用同时持有的持久媒体授权数也严格封顶 **5,000 项**（超出后按先进先出顺序淘汰最早授权的项），从系统底层封堵无休止累积全量相册索引的企图。
  3. 此外，对于仅向共享存储写入图片、录像或下载 PDF 发票的应用，自 Android 10（API 29）起已完全不需要任何存储权限（官方建议对 `READ_EXTERNAL_STORAGE` 设置 `android:maxSdkVersion="28"`），任何以此类写入场景为借口索要读取权限的行为均属过度索权异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android 14+ 部分相册授权权限声明、运行时三态权限判定与 Photo Picker 集成的核心静态与代码特征（供端侧识别合规选图与恶意全量索权差异）：

1. **`AndroidManifest.xml` 分版本相册权限声明（含 `READ_MEDIA_VISUAL_USER_SELECTED`）**：
```xml
<!-- Android 12L (API 32) 及以下 -->
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32" />

<!-- Android 13 (API 33) 及以上 -->
<uses-permission android:name="android.permission.READ_MEDIA_IMAGES" />
<uses-permission android:name="android.permission.READ_MEDIA_VIDEO" />

<!-- Android 14 (API 34) 及以上支持应用内重选部分媒体 -->
<uses-permission android:name="android.permission.READ_MEDIA_VISUAL_USER_SELECTED" />
```

2. **运行时全量权限 vs. 部分授权 vs. 拒绝状态判定逻辑**：
```kotlin
if (
    Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
    (
        ContextCompat.checkSelfPermission(context, READ_MEDIA_IMAGES) == PERMISSION_GRANTED ||
        ContextCompat.checkSelfPermission(context, READ_MEDIA_VIDEO) == PERMISSION_GRANTED
    )
) {
    // Full access on Android 13 (API level 33) or higher
} else if (
    Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE &&
    ContextCompat.checkSelfPermission(context, READ_MEDIA_VISUAL_USER_SELECTED) == PERMISSION_GRANTED
) {
    // Partial access on Android 14 (API level 34) or higher
} else if (ContextCompat.checkSelfPermission(context, READ_EXTERNAL_STORAGE) == PERMISSION_GRANTED) {
    // Full access up to Android 12 (API level 32)
} else {
    // Access denied
}
```

3. **免权限标准 Photo Picker 单选/多选调用（`PickVisualMedia` / `PickMultipleVisualMedia`）**：
```kotlin
// 单选（半屏模式打开）
val pickMedia = registerForActivityResult(PickVisualMedia()) { uri ->
    if (uri != null) {
        Log.d("PhotoPicker", "Selected URI: $uri")
    }
}
pickMedia.launch(PickVisualMediaRequest(PickVisualMedia.ImageOnly))

// 多选（例如限制最多 5 项，平台上限可通过 getPickImagesMaxLimit() 获取）
val pickMultipleMedia = registerForActivityResult(PickMultipleVisualMedia(5)) { uris ->
    if (uris.isNotEmpty()) {
        Log.d("PhotoPicker", "Number of items selected: ${uris.size}")
    }
}
pickMultipleMedia.launch(PickVisualMediaRequest(PickVisualMedia.ImageAndVideo))
```

4. **Google Play Services 旧设备兼容回退与持久化 URI 权限申请（单应用上限 5,000 项）**：
```xml
<!-- 在 Android 4.4–10 及 Android Go 11–12 设备触发安装回溯版 Photo Picker 模块 -->
<service
    android:name="com.google.android.gms.metadata.ModuleDependencies"
    android:enabled="false"
    android:exported="false"
    tools:ignore="MissingClass">
    <intent-filter>
        <action android:name="com.google.android.gms.metadata.MODULE_DEPENDENCIES" />
    </intent-filter>
    <meta-data android:name="photopicker_activity:0:required" android:value="" />
</service>
```
```kotlin
val flag = Intent.FLAG_GRANT_READ_URI_PERMISSION
context.contentResolver.takePersistableUriPermission(uri, flag)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Grant partial access to photos and videos - Android Developers](https://developer.android.com/about/versions/14/changes/partial-photo-video-access)
  * [Photo picker | App data and files - Android Developers](https://developer.android.com/training/data-storage/shared/photo-picker)
  * [AEP guideline: Photo Picker | Apps Experience Program - Android Developers](https://developer.android.com/distribute/aep/aep-req-photo-picker)
