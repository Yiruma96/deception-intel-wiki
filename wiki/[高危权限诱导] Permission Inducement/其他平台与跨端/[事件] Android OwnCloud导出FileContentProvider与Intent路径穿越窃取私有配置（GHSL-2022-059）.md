# [事件] Android OwnCloud导出FileContentProvider与Intent路径穿越窃取私有配置（GHSL-2022-059）

* **攻击类型**：高危组件导出与跨路径边界越权（零权限导出 `ContentProvider` SQL 注入窃密 + 外部文件接收 Activity `EXTRA_STREAM` / `EXTRA_TITLE` 路径校验绕过导致的私有配置外泄与内部存储 `.txt` 文件任意写入）
* **活跃时间与地区**：2022-07-26 由 CodeQL 团队研究员 `@atorralba`（Tony Torralba）通过 HackerOne 向 ownCloud 通报；2022-12-12 v3.0 修复 GHSL-2022-060；2023-02-02 / 2023-02-07 公开披露 · 全球受影响 Android 端侧设备
* **涉事软件与样本**：受影响应用 `Owncloud Android app`（Tested Version `v2.21.1`，包名 `com.owncloud.android` / 调试包 `com.owncloud.android.debug`）；导出组件 `.providers.FileContentProvider`（Authority `org.owncloud`、`org.owncloud.files`）与 `ReceiveExternalFilesActivity`；漏洞编号 `GHSL-2022-059`（`CVE-2023-24804`）、`GHSL-2022-060`（`CVE-2023-23948`）；涉及数据库 `filelist`、`owncloud_database`（含 `room_master_table`、`folder_backup`）与私有文件 `com.owncloud.android_preferences.xml`、`owncloud.*.log`；无已挂载本地样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同设备低权限恶意应用驻留并锁定云盘私有边界

* **行为序列与强迫交互**：
  1. 攻击者诱导设备安装或驻留无需任何特殊文件读取权限的同设备第三方恶意应用。
  2. 该恶意应用无需申请外部存储或敏感系统权限，即可针对设备上的 `Owncloud Android app`（`v2.21.1`）两大导出入口发起本地跨进程访问：其一为未设权限限制的 `FileContentProvider`，其二为处理跨应用分享的 `ReceiveExternalFilesActivity`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：免权限查询/注入导出 FileContentProvider 窃取内部数据库信息

* **行为序列与强迫交互**：
  1. 因 `AndroidManifest.xml` 将 `.providers.FileContentProvider` 声明为 `android:exported="true"` 且未附加访问权限，设备上的任何第三方应用均可自由调用其 `query`、`insert`、`update` 与 `delete` 接口（不仅可直接读写暴露出的表内容，还可进一步触发 SQL 注入）。
  2. 针对旧版 `filelist` 数据库，恶意应用利用 `insert` 与 `update` 方法中未净化的列名与参数构造注入语句，将同库其他表的查询结果写入受控行的 `path` 字段后直接读出。
  3. 针对 `owncloud_database` 中原本未通过 `ContentProvider` 暴露的两张内部表（`room_master_table` 与 `folder_backup`），尽管 `query` 方法启用了 `strictMode`，恶意应用仍可利用 `SHARES` 分支中 `selection` 与 `sortOrder` 参数的盲注缺口逐字符渗出内部表数据（如 `room_master_table` 中的 `identity_hash`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：构造跨应用 Intent 绕过路径黑名单读取 OwnCloud 私有配置与日志

* **行为序列与强迫交互**：
  1. 在 `ReceiveExternalFilesActivity` 处理 `Intent.ACTION_SEND` 文件分享的场景中，OwnCloud 原本为修复历史漏洞（HackerOne #377107）在 `prepareStreamsToUpload()` 中添加了拦截逻辑，当 `EXTRA_STREAM` URI 同时包含 `"/data"` 与自身包名时终止 Activity——但代码中额外排除了包含 `getCacheDir().getPath()` 的路径。
  2. 恶意应用利用两条绕过路径规避校验：一是提供以应用缓存目录为前缀并拼接上级跳转的 `file://` URI（经缓存目录跳回 `shared_prefs` 下的 `com.owncloud.android_preferences.xml` 等私有配置文件）；二是提供指向 OwnCloud 自身文件提供器 `org.owncloud.files` 的 `content://` URI（跳过字符串包含 `"/data"` 的前置判断，读取内部 `files/owncloud/logs/` 日志等敏感文件）。
  3. 当上传流程触发时，OwnCloud 会将自身应用沙箱内的私有配置或日志文件当作外部待分享文件上传至网盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借助纯文本分享接口在应用私有目录任意写入 `.txt` 文件

* **行为序列与强迫交互**：
  1. 当第三方应用以 `text/plain` 类型向 `ReceiveExternalFilesActivity` 发送携带 `Intent.EXTRA_TEXT` 与 `Intent.EXTRA_TITLE` 的 `ACTION_SEND` Intent 时，应用会弹出 `showUploadTextDialog()` 对话框并使用 Intent 传入内容预填文件名输入框。
  2. 用户点击确认上传后，应用追加 `.txt` 后缀并调用 `savePlainTextToFile(fileName)`，直接使用 `new File(getCacheDir(), fileName)` 将 `EXTRA_TEXT` 内容写入文件。
  3. 由于未对 `fileName` 中的 `../` 进行净化，带有路径穿越前缀的文件名可越出缓存目录，向 OwnCloud 内部私有存储受控目录（如 `shared_prefs/` 等）写入任意内容的 `.txt` 文本文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未设权限保护的导出 ContentProvider 声明**（`AndroidManifest.xml:153`）：

```xml
<provider
    android:name=".providers.FileContentProvider"
    android:authorities="@string/authority"
    android:enabled="true"
    android:exported="true"
    android:label="@string/sync_string_files"
    android:syncable="true" />
```

* **`FileContentProvider.kt` SQL 注入入口与危险汇点**：`delete()`（L85/L102）、`insert()`（L183/L197）、`query()`（L304/L337/L402）与 `update()`（L458）均直接将调用方可控的 `where`、`values`、`selection` 与 `sortOrder` 传入 `SQLiteDatabase` 或 `SupportSQLiteQueryBuilder`：

```kotlin
// FileContentProvider.kt:337 (SHARES 分支查询盲注点)
SHARES -> {
    val supportSqlQuery = SupportSQLiteQueryBuilder
        .builder(ProviderTableMeta.OCSHARES_TABLE_NAME)
        .columns(computeProjection(projection))
        .selection(selection, selectionArgs) // 未净化注入点
        .orderBy(
            if (TextUtils.isEmpty(sortOrder)) {
                sortOrder // 未净化注入点
            } else {
                ProviderTableMeta.OCSHARES_DEFAULT_SORT_ORDER
            }
        ).create()
    val newDb: SupportSQLiteDatabase =
        OwncloudDatabase.getDatabase(MainApp.appContext).openHelper.writableDatabase
    return newDb.query(supportSqlQuery)
}
```

* **`ReceiveExternalFilesActivity.java` 路径过滤绕过缺陷**（L521）：`prepareStreamsToUpload()` 对 `getCacheDir().getPath()` 的豁免条件使以缓存目录起头的 `../` 遍历路径及 `content://org.owncloud.files/...` URI 均能逃逸拦截：

```java
private void prepareStreamsToUpload() {
    for (Uri stream : mStreamsToUpload) {
        String streamToUpload = stream.toString();
        if (streamToUpload.contains("/data")
                && streamToUpload.contains(getPackageName())
                && !streamToUpload.contains(getCacheDir().getPath())) {
            finish();
        }
    }
}
```

* **纯文本临时文件写入路径穿越缺陷**（`ReceiveExternalFilesActivity.java:920, 983`）：`savePlainTextToFile(String fileName)` 未规范化或剥离目录分隔符，直接基于 `getCacheDir()` 构造目标 `File` 对象并写入 `Intent.EXTRA_TEXT`：

```java
private Uri savePlainTextToFile(String fileName) {
    Uri uri = null;
    String content = getIntent().getStringExtra(Intent.EXTRA_TEXT);
    try {
        File tmpFile = new File(getCacheDir(), fileName); // 缺少路径穿越校验
        FileOutputStream outputStream = new FileOutputStream(tmpFile);
        outputStream.write(content.getBytes());
        outputStream.close();
        uri = Uri.fromFile(tmpFile);
    } catch (IOException e) {
        Timber.w(e, "Failed to create temp file for uploading plain text: %s", e.getMessage());
    }
    return uri;
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2022-059 — CVE-2023-24804 (Exported FileContentProvider & Private File Exfiltration in OwnCloud Android)](https://securitylab.github.com/advisories/GHSL-2022-059_GHSL-2022-060_Owncloud_Android_app)
