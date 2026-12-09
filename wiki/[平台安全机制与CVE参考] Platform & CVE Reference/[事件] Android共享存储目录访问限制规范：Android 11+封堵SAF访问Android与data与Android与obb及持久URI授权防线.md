# [事件] Android共享存储目录访问限制规范：Android 11+封堵SAF访问Android与data与Android与obb及持久URI授权防线

* **攻击类型**：高危权限诱导 · 存储访问框架（Storage Access Framework, SAF）目录树与文档 URI 诱导授权及持久化权限（`takePersistableUriPermission`）滥用边界规范
* **活跃时间与地区**：Android 4.4（API 19）引入 SAF、Android 5.0（API 21）引入目录树授权、Android 7.0（API 24）引入虚拟文件、Android 11（API 30）起实施目录选择硬封堵、Android 12（API 31）扩展媒体等价 URI 支持 · 全球 Android 生态 · 官方开发者规范文档（未披露具体案件发案数或涉案金额）
* **涉事软件与样本**：Android Storage Access Framework（SAF）系统文件选择器、Documents Provider（含 `ExternalStorageProvider`、`MediaDocumentsProvider`）；核心 Intent 动作与 API：`Intent.ACTION_CREATE_DOCUMENT`、`Intent.ACTION_OPEN_DOCUMENT`、`Intent.ACTION_OPEN_DOCUMENT_TREE`、`DocumentsContract.EXTRA_INITIAL_URI`、`ContentResolver.takePersistableUriPermission()`、`Intent.FLAG_GRANT_READ_URI_PERMISSION`、`Intent.FLAG_GRANT_WRITE_URI_PERMISSION`、`DocumentsContract.deleteDocument()`、`getMediaUri()`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：发起无系统存储权限的 SAF 选择请求

* **行为序列与强迫交互**：
  1. 自 Android 4.4（API 19）起，应用无需申请 `READ_EXTERNAL_STORAGE` 等系统级存储权限，即可通过发送存储访问框架（SAF）Intent 唤起系统文件选择器（System Picker）。
  2. 攻击或待测应用可构造 `ACTION_OPEN_DOCUMENT`（选择单个文件）、`ACTION_CREATE_DOCUMENT`（另存新文件，不可覆盖同名文件，系统自动追加 `(1)` 后缀）或 `ACTION_OPEN_DOCUMENT_TREE`（Android 5.0 / API 21+，请求访问整个目录树及其全部子目录文件），并可选附带 `DocumentsContract.EXTRA_INITIAL_URI` 将文件选择器初始视图直接定位到目标路径。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方存储安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 2：Android 11+ 系统选择器层面的敏感目录封堵边界

* **行为序列与强迫交互**：
  1. 在 Android 11（API 30）之前的版本中，恶意或过度索权应用可利用 `ACTION_OPEN_DOCUMENT_TREE` 或 `ACTION_OPEN_DOCUMENT` 尝试诱导用户在系统选择器中勾选敏感目录以获取跨应用外置数据或全盘文件访问权。
  2. 自 Android 11（API 30）起，系统在 SAF 选择器层面强制实施硬性访问限制：
     * 使用 `ACTION_OPEN_DOCUMENT` 时，**禁止**请求用户从 `Android/data/` 目录及其全部子目录、以及 `Android/obb/` 目录及其全部子目录中选择单个文件。
     * 使用 `ACTION_OPEN_DOCUMENT_TREE` 时，**禁止**请求用户授权以下目录：内部存储卷根目录、设备厂商认定为“可靠”（reliable，无论模拟或可移除）的每张 SD 卡卷根目录、`Download` 目录，以及 `Android/data/` 与 `Android/obb/` 目录及其全部子目录内的文件选择。
  3. 官方同时提醒：在通过 `ACTION_OPEN_DOCUMENT_TREE` 获取授权的目录中遍历大量文件会导致应用性能下降；若仅需访问媒体文件，建议使用 photo picker，而在 Android 9（API 28）及以下才需声明 `maxSdkVersion="28"` 的 `READ_EXTERNAL_STORAGE`。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方存储安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 3：用户确认选定后 URI 授权生效与目录内容操作

* **行为序列与强迫交互**：
  1. 一旦用户在系统选择器中确认选择了未被系统封堵的目录或文件，系统在 `onActivityResult()` 的 `resultData?.data` 中向调用方返回对应的内容 URI，应用无需额外系统存储权限即可对该路径执行操作。
  2. 通过该 URI，应用可查询 `OpenableColumns.DISPLAY_NAME`、`OpenableColumns.SIZE`（远程文件大小未知时可能为 `null`）和 `Document.COLUMN_FLAGS` 等元数据，也可通过 `openFileDescriptor()` / `openInputStream()` 读取文件内容，在具备 `FLAG_SUPPORTS_WRITE` 时以 `"w"` 模式原地覆写（注意 `DocumentFile.canWrite()` 在仅含 `FLAG_SUPPORTS_DELETE` 时也会返回 `true`，需直接检查 `FLAG_SUPPORTS_WRITE`），在具备 `SUPPORTS_DELETE` 时调用 `DocumentsContract.deleteDocument()` 删除文件，或通过 `getMediaUri()` 获取等价的 MediaStore URI（支持 `ExternalStorageProvider`，Android 12+ 新增支持 `MediaDocumentsProvider`，但不会额外授予新权限）。
  3. 对于 Android 7.0（API 25）+ 的虚拟文件（`FLAG_VIRTUAL_DOCUMENT`），因无本地二进制实体而无法直接调用 `openInputStream()`（发起选择 Intent 时不可加 `CATEGORY_OPENABLE`），需通过 `getStreamTypes()` 与 `openTypedAssetFileDescriptor()` 按替代 MIME 类型（如 `"image/png"`）读取。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方存储安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 4：调用 `takePersistableUriPermission` 固化跨重启持久化权限

* **行为序列与强迫交互**：
  1. 默认情况下，系统授予应用的 URI 访问权限仅持续到用户设备重启为止。
  2. 若应用通过 `ContentResolver.takePersistableUriPermission(uri, takeFlags)` 显式“接管”系统提供的可持久化 URI 权限（传入 `Intent.FLAG_GRANT_READ_URI_PERMISSION` 与/或 `Intent.FLAG_GRANT_WRITE_URI_PERMISSION`，且在 Java 示例中通过 `intent.getFlags() & (FLAG_GRANT_READ_URI_PERMISSION | FLAG_GRANT_WRITE_URI_PERMISSION)` 提取），则在设备重启后无需再次经由系统选择器，即可继续静默访问用户曾授权的文件或目录树。
  3. 仅当关联文档被移动或删除时，该持久化 URI 授权才会失效并需要重新向用户请求权限；此外，SAF 管理的文件位于应用私有目录及媒体库之外，在应用自身被卸载后仍会保留在设备上。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方存储安全规范文档，未披露具体攻击者诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方文档披露的 SAF 目录树请求及持久化 URI 授权关键 API 调用模式如下：

* **诱导目录树授权与初始路径定位（`ACTION_OPEN_DOCUMENT_TREE` + `EXTRA_INITIAL_URI`）**：
```kotlin
fun openDirectory(pickerInitialUri: Uri) {
    // Choose a directory using the system's file picker.
    val intent = Intent(Intent.ACTION_OPEN_DOCUMENT_TREE).apply {
        // Optionally, specify a URI for the directory that should be opened in
        // the system file picker when it loads.
        putExtra(DocumentsContract.EXTRA_INITIAL_URI, pickerInitialUri)
    }
    startActivityForResult(intent, YOUR_REQUEST_CODE)
}
```

* **单文件打开与初始 URI 定位（`ACTION_OPEN_DOCUMENT`）**：
```kotlin
const val PICK_PDF_FILE = 2

fun openFile(pickerInitialUri: Uri) {
    val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
        addCategory(Intent.CATEGORY_OPENABLE)
        type = "application/pdf"
        putExtra(DocumentsContract.EXTRA_INITIAL_URI, pickerInitialUri)
    }
    startActivityForResult(intent, PICK_PDF_FILE)
}
```

* **持久化 URI 授权固化（`takePersistableUriPermission`）**：
```kotlin
val contentResolver = applicationContext.contentResolver
val takeFlags: Int = Intent.FLAG_GRANT_READ_URI_PERMISSION or
        Intent.FLAG_GRANT_WRITE_URI_PERMISSION
// Check for the freshest data.
contentResolver.takePersistableUriPermission(uri, takeFlags)
```
```java
final int takeFlags = intent.getFlags()
            & (Intent.FLAG_GRANT_READ_URI_PERMISSION
            | Intent.FLAG_GRANT_WRITE_URI_PERMISSION);
// Check for the freshest data.
getContentResolver().takePersistableUriPermission(uri, takeFlags);
```

* **目录与文件权限边界摘要**：
  * Android 11（API 30）起，`ACTION_OPEN_DOCUMENT` 与 `ACTION_OPEN_DOCUMENT_TREE` 均封堵 `Android/data/` 与 `Android/obb/` 及其全部子目录。
  * Android 11（API 30）起，`ACTION_OPEN_DOCUMENT_TREE` 额外封堵内部存储根目录、可靠 SD 卡卷根目录及 `Download` 目录。
  * 一旦对其他用户共享目录成功调用 `takePersistableUriPermission()`，权限即跨越设备重启长期有效，直至目标文档/目录被移动或删除。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Access documents and other files from shared storage - Android Developers](https://developer.android.com/training/data-storage/shared/documents-files)
