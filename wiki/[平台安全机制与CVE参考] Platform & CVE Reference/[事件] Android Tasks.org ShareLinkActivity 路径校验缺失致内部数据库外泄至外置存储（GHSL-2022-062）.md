# [事件] Android Tasks.org ShareLinkActivity 路径校验缺失致内部数据库外泄至外置存储（GHSL-2022-062）

* **攻击类型**：Android 导出组件路径校验缺失 · 第三方 `ACTION_SEND` Intent 越权读取应用内部私有数据库与配置文件至外置存储
* **活跃时间与地区**：2022-07-28（GHSL 向 `support@tasks.org` 首次通报） · 2022-09-26（向 `alex@tasks.org` 跟进通报） · 2022-10-01（开发者确认问题） · 2022-10-24（Tasks.org 在 `12.7.1` 与 `13.0.1` 版本发布修复）｜影响全球运行受影响版本 Tasks.org 客户端的 Android 设备；为安全研究协同披露漏洞（PoC 演示导出私有数据库文件大小 `156K`），原文未披露在野实际感染规模或涉案金额
* **涉事软件与样本**：受影响应用 `Tasks.org`（包名 `org.tasks`，测试版本 `v12.7`，受影响版本 `< 12.7.1` 与 `< 13.0.1`） · 漏洞编号 `CVE-2022-39349` / `GHSL-2022-062` / `GHSA-8x58-cg74-8jg8` · 涉事组件与代码文件 `com.todoroo.astrid.activity.ShareLinkActivity`（`ShareLinkActivity.kt`）、`FileHelper.kt` · 目标私有路径 `/data/data/org.tasks/databases/database`、`/data/data/org.tasks/shared_prefs/org.tasks_preferences.xml` · 外置泄密目录 `/sdcard/Android/data/org.tasks/files/attachments/` · 攻击前提权限：同机恶意或遭攻陷应用持有外置存储读取权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同机恶意应用驻留

* **行为序列与强迫交互**：
  1. 同一台 Android 设备上存在恶意或已被攻陷的第三方应用，该应用仅具备常规外置存储读取权限，无权直接访问 `org.tasks` 应用沙盒内的私有存储目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：向导出组件发送指向私有文件的分享 Intent

* **行为序列与强迫交互**：
  1. 恶意应用构造以 `android.intent.action.SEND` 为动作的显式 Intent，目标指向 Tasks.org 导出的 `com.todoroo.astrid.activity.ShareLinkActivity`。
  2. 攻击者在 `android.intent.extra.STREAM` 参数中填入指向 Tasks.org 内部私有存储的 `file://` URI（例如内部数据库或偏好设置 XML 文件路径），绕过常规文件选择器交互直接发起分享调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：未校验路径复制私有数据至外置存储

* **行为序列与强迫交互**：
  1. `ShareLinkActivity.onCreate` 接收到 `Intent.ACTION_SEND` 且检测到附件存在时，调用 `copyAttachment(intent)`。
  2. `copyAttachment` 取出 `EXTRA_STREAM` 中的 `Uri`，未经目录边界或合法性校验即传入 `FileHelper.copyToUri` 与 `FileHelper.copyStream`。
  3. `FileHelper.copyStream` 通过 `contentResolver.openInputStream` 打开 Tasks.org 自身的私有文件，并经 `ByteStreams.copy` 将其完整写入外置存储附件目录 `/sdcard/Android/data/org.tasks/files/attachments/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨沙盒读取明文日程与关联账号信息

* **行为序列与强迫交互**：
  1. 恶意应用随后从 Tasks.org 的外置存储附件目录读取已被搬运出的 `database` 或偏好文件，获取用户待办任务中的敏感文本信息。
  2. 若用户启用了 CalDAV 同步，数据库中还包含 `caldav_accounts` 表记录的同步地址与账号信息（注：原文指出其中的密码字段使用 Android KeyStore 密钥加密，一定程度上降低了该字段直接泄露的危害）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`ShareLinkActivity.kt` 漏洞触发与路径透传关键代码（`v12.7`）**：

```kotlin
// ShareLinkActivity:34
public override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    val intent = intent
    val action = intent.action
    when {
        // --snip--
        Intent.ACTION_SEND == action -> lifecycleScope.launch {
            // --snip--
            if (hasAttachments(intent)) {
                task.putTransitory(TaskAttachment.KEY, copyAttachment(intent))
                firebase.addTask("share_attachment")
            }
            // --snip--
        }
        // --snip--
    }
}

// ShareLinkActivity:91
private fun copyAttachment(intent: Intent): ArrayList<Uri> {
    val uri = intent.getParcelableExtra<Uri>(Intent.EXTRA_STREAM) ?: return ArrayList()
    // --snip--
    return arrayListOf(FileHelper.copyToUri(this, preferences.attachmentsDirectory!!, uri, basename))
}
```

* **`FileHelper.kt` 未校验输入流直接复制至目标目录**：

```kotlin
// FileHelper.kt:184
fun copyToUri(context: Context, destination: Uri, input: Uri, basename: String): Uri = try {
    val output = newFile(
            context,
            destination,
            getMimeType(context, input),
            basename,
            getExtension(context, input))
    copyStream(context, input, output)
    output
} catch (e: IOException) {
    throw IllegalStateException(e)
}

// FileHelper.kt:197
fun copyStream(context: Context, input: Uri?, output: Uri?) {
    val contentResolver = context.contentResolver
    try {
        val inputStream = contentResolver.openInputStream(input!!)
        val outputStream = contentResolver.openOutputStream(output!!)
        ByteStreams.copy(inputStream!!, outputStream!!)
        inputStream.close()
        outputStream.close()
    } catch (e: IOException) {
        throw IllegalStateException(e)
    }
}
```

* **外泄数据库结构示例**：内部库 `/data/data/org.tasks/databases/database` 包含 `caldav_accounts` 等敏感表，未受限的 `ACTION_SEND` 调用会将其以未受保护的文件形态落盘至 `/sdcard/Android/data/org.tasks/files/attachments/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2022-062 — CVE-2022-39349 (Arbitrary File Read in Tasks.org Android App)](https://securitylab.github.com/advisories/GHSL-2022-062_Tasks_org)
  * [Tasks.org GitHub Security Advisory — GHSA-8x58-cg74-8jg8](https://github.com/tasks/tasks/security/advisories/GHSA-8x58-cg74-8jg8)
