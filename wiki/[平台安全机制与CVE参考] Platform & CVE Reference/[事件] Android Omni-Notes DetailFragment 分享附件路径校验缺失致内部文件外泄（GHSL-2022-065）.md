# [事件] Android Omni-Notes DetailFragment 分享附件路径校验缺失致内部文件外泄（GHSL-2022-065）

* **攻击类型**：Android Intent 路径校验缺失与内部沙盒私有文件外泄（`CVE-2023-33188` / `GHSL-2022-065`）
* **活跃时间与地区**：2022 年 8 月 10 日由 GitHub CodeQL 团队成员 Tony Torralba（`@atorralba`）向 Omni-Notes 维护者提交报告，2023 年 5 月 26 日正式公开安全公告（`CVE-2023-33188`）· 影响全球开源笔记应用 Omni-Notes · 实测受影响版本：`6.1.0`（包名示例：`it.feio.android.omninotes.foss`）
* **涉事软件与样本**：涉事应用：`Omni-Notes`（测试版本 `6.1.0`，包名 `it.feio.android.omninotes.foss`） · 涉事组件与类：`MainActivity`、`DetailFragment`（`handleIntents()` / `importAttachments()`）、`AttachmentTask`（`doInBackground()`）、`StorageHelper`（`createAttachmentFromUri()` / `createExternalStoragePrivateFile()` / `createNewAttachmentFile()`） · 漏洞编号：`CVE-2023-33188` / `GHSL-2022-065`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同机恶意应用构造指向私有沙盒的分享 Intent

* **行为序列与强迫交互**：
  1. 同设备上的恶意或已被攻陷的第三方应用利用 Omni-Notes 对外接收笔记分享的 Intent 入口，构造一个携带 `android.intent.action.SEND`（或 `ACTION_SEND_MULTIPLE`）动作及任意 `text/plain` 等 MIME 类型的外部 Intent。
  2. 攻击者在该 Intent 的 `android.intent.extra.STREAM`（`EXTRA_STREAM`）附加字段中，填入指向 Omni-Notes 自身内部私有存储目录的 `file://` URI（例如位于 `/data/data/it.feio.android.omninotes.foss/shared_prefs/` 下的配置文件或内部数据库文件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：投递外部 Intent 触发 `DetailFragment` 导入逻辑

* **行为序列与强迫交互**：
  1. 恶意应用通过 `MainActivity` 启动该分享 Intent，Omni-Notes 的 `DetailFragment.handleIntents()` 检测到 Intent 符合 `Intent.ACTION_SEND`、`Intent.ACTION_SEND_MULTIPLE` 或 `INTENT_GOOGLE_NOW` 且 `getType() != null` 后，调用 `importAttachments(i)`。
  2. `importAttachments()` 从 `EXTRA_STREAM` 中提取传入的 `Uri`（或 `Uri` 列表），未对来源路径是否落入自身应用私有存储目录进行任何校验或过滤，直接创建并执行 `AttachmentTask`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：应用自发将内部私有文件拷贝至外置存储

* **行为序列与强迫交互**：
  1. `AttachmentTask.doInBackground()` 调用 `StorageHelper.createAttachmentFromUri(OmniNotes.getAppContext(), uri)`，在 `moveSource` 为 `false` 的默认路径下进一步进入 `StorageHelper.createExternalStoragePrivateFile()`。
  2. `createExternalStoragePrivateFile()` 先调用 `createNewAttachmentFile()` 在应用外置存储目录（`mContext.getExternalFilesDir(null)`，对应 `/sdcard/Android/data/it.feio.android.omninotes.foss/files/`）创建新附件文件，随后通过 `mContext.getContentResolver().openInputStream(uri)` 读取恶意 Intent 指定的内部私有文件并将其完整复制到该外置存储目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：读取外置存储副本窃取笔记库与密码哈希

* **行为序列与强迫交互**：
  1. 原本受 Android 应用沙盒隔离保护的内部存储文件被复制到外置存储目录后，设备中任何拥有外置存储读取权限的应用均可直接读取该副本。
  2. 攻击者借此窃取 Omni-Notes 内部数据库（包含用户记录的全部私密笔记内容）以及应用配置 XML（`it.feio.android.omninotes.foss_preferences.xml`），其中若用户设置了应用锁密码，文件中以明文形式存储了密码与密保答案的 MD5 哈希（如字段 `password` 与 `password_answer`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外部 Intent 接收入口（`DetailFragment.java`）**：
  * 第 517 行附近 `handleIntents()` 检查 `IntentChecker.checkAction(i, Intent.ACTION_SEND, Intent.ACTION_SEND_MULTIPLE, INTENT_GOOGLE_NOW) && i.getType() != null` 后直接调用 `importAttachments(i)`：
```java
// DetailFragment:517 - Handles third party apps requests of sharing
if (IntentChecker.checkAction(
        i, Intent.ACTION_SEND, Intent.ACTION_SEND_MULTIPLE, INTENT_GOOGLE_NOW)
    && i.getType() != null) {
    // --snip--
    importAttachments(i);
}
```
  * 第 552 行附近 `importAttachments()` 读取 `EXTRA_STREAM` 中的单个或列表 `Uri`，直接交由 `AttachmentTask` 异步执行：
```java
// DetailFragment:552
if (!i.hasExtra(Intent.EXTRA_STREAM)) {
    return;
}
if (i.getExtras().get(Intent.EXTRA_STREAM) instanceof Uri) {
    Uri uri = i.getParcelableExtra(Intent.EXTRA_STREAM);
    if (!INTENT_GOOGLE_NOW.equals(i.getAction())) {
        String name = FileHelper.getNameFromUri(mainActivity, uri);
        new AttachmentTask(this, uri, name, this).execute();
    }
} else {
    ArrayList<Uri> uris = i.getParcelableArrayListExtra(Intent.EXTRA_STREAM);
    for (Uri uriSingle : uris) {
        String name = FileHelper.getNameFromUri(mainActivity, uriSingle);
        new AttachmentTask(this, uriSingle, name, this).execute();
    }
}
```
* **未校验路径的文件拷贝链（`AttachmentTask.java` 与 `StorageHelper.java`）**：
  * `AttachmentTask.doInBackground()`（第 31 行所在类）直接调用 `StorageHelper.createAttachmentFromUri(OmniNotes.getAppContext(), uri)`。
  * `StorageHelper.createExternalStoragePrivateFile()`（第 109 行）通过 `createNewAttachmentFile()` 在 `mContext.getExternalFilesDir(null)` 下生成目标路径，并使用 `getContentResolver().openInputStream(uri)` 将不可信 `uri` 指向的文件复制至外置存储：
```java
// StorageHelper:109
File file = createNewAttachmentFile(mContext, extension);
contentResolverInputStream = mContext.getContentResolver().openInputStream(uri);
contentResolverOutputStream = new FileOutputStream(file);
copyFile(contentResolverInputStream, contentResolverOutputStream);
```
* **泄露配置数据结构示例（`shared_prefs` XML）**：
  * 外置拷贝文件暴露了 `password`、`password_answer`（对应用户输入口令的 MD5 摘要）、`password_question` 及 `settings_password_access` 等配置项。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2022-065 — CVE-2023-33188 (Insufficient Path Validation in Omni-Notes Android App)](https://securitylab.github.com/advisories/GHSL-2022-065_Omni-Notes)
