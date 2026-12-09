# [事件] Android Nextcloud ContentProvider权限控制不足致同机应用越权读取云盘数据（GHSL-2021-1007）

* **攻击类型**：高危权限诱导 · Android 导出 `ContentProvider` 组件权限控制不足（`CVE-2021-41166` / `GHSL-2021-1008`）与 SQL 注入（`CVE-2021-43863` / `GHSL-2021-1007`）导致同机恶意应用免权限越权读取云盘私有数据库及文件缩略图
* **活跃时间与地区**：2021-10-04（向 Nextcloud HackerOne 提交漏洞报告并获确认）→ 2021-10-13（Nextcloud 修复 `GHSL-2021-1008`）→ 2021-12-21（Nextcloud 修复 `GHSL-2021-1007` 并完成补丁审阅）→ 2022-01-25（GitHub Security Lab 公开全部安全公告）· 全球（影响使用 Nextcloud Android 客户端受影响版本的所有设备；测试版本为 `3.17.0`；原文未披露在野感染量或涉案金额）
* **涉事软件与样本**：
  * **受影响目标应用**：Nextcloud Android 客户端（Nextcloud Android app，测试版本 `3.17.0`）
  * **涉事导出组件与 URI**：
    * `.providers.FileContentProvider`（`android:exported="true"`，开放 URI 包含根目录 `content://org.nextcloud/`、文件表 `content://org.nextcloud/file/` 与目录表 `content://org.nextcloud/dir`）
    * `.providers.DiskLruImageCacheFileProvider`（`android:exported="true"`、`android:grantUriPermissions="true"`，URI 为 `content://org.nextcloud.imageCache.provider`）
  * **关联权限与内部数据表**：`android.permission.MANAGE_DOCUMENTS`（仅配置于 `DiskLruImageCacheFileProvider` 的 `android:readPermission`，未配置 `android:writePermission`）；内部数据库 `filelist` 及表 `ocshares`、`SQLITE_MASTER`
  * **漏洞与公告标识**：`GHSL-2021-1007` / `CVE-2021-43863`（`GHSA-wrwg-jwpg-r3c4`）、`GHSL-2021-1008` / `CVE-2021-41166`（`GHSA-vjp2-f63v-w479`）
  * **恶意应用 / C2 / 域名 / 样本哈希**：安全公告未披露在野恶意样本的包名、签名证书、C2 或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同机低权限恶意应用落地与导出组件探测

* **行为序列与强迫交互**：
  1. 攻击者在受害者 Android 设备上运行同机本地应用，且该应用无需申请 `android.permission.MANAGE_DOCUMENTS` 等特殊系统权限。
  2. 该本地应用定位设备上已安装的 Nextcloud Android 客户端（测试版本 `3.17.0`），针对其在 `AndroidManifest.xml` 中声明为 `android:exported="true"` 的两个导出内容提供者组件（`.providers.FileContentProvider` 与 `.providers.DiskLruImageCacheFileProvider`）发起跨应用 IPC 调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过 Manifest 与源码层权限校验边界

* **行为序列与强迫交互**：
  1. 绕过 `FileContentProvider` 权限校验（`GHSL-2021-1007` / `CVE-2021-43863`）：尽管组件内部分路径受 `path-permission` 保护，但根目录（`content://org.nextcloud/`）、文件表（`content://org.nextcloud/file/`）与目录表（`content://org.nextcloud/dir`）既未在 `AndroidManifest.xml` 中配置 `path-permission`，又在 `FileContentProvider.java` 的 `isCallerNotAllowed(Uri uri)` 方法中被归入 `ROOT_DIRECTORY`、`SINGLE_FILE`、`DIRECTORY` 及 `default` 分支，直接返回 `false`（表示允许调用方访问），使同机任意应用均可与这三张表自由交互。
  2. 绕过 `DiskLruImageCacheFileProvider` 读权限限制（`GHSL-2021-1008` / `CVE-2021-41166`）：该组件在 `AndroidManifest.xml` 中仅配置了 `android:readPermission="android.permission.MANAGE_DOCUMENTS"`，却未配置 `android:writePermission`。由于无论读取还是写入文件最终均经由同一 `openFile` 方法处理，攻击应用只需以写入模式请求访问即可绕过 `readPermission` 检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发 SQL 注入与写模式文件句柄越权获取

* **行为序列与强迫交互**：
  1. 利用 `FileContentProvider` 的 `insert`、`update`、`query` 与 `delete` 入口串联注入：首先向 `content://org.nextcloud/file` 插入一条新建文件记录；随后利用 `update` 方法未对 `ContentValues values` 与 `selection` 做净化处理的缺陷，在 `ContentValues` 键名中拼接子查询语句，将新建记录的 `path` 字段更新为 `filelist` 数据库中任意指定表和列（如 `SQLITE_MASTER` 表名或 `ocshares` 表中的共享 `token`）的 `GROUP_CONCAT` 查询结果。
  2. 另在 `query` 入口中，源码仅在 `selectionArgs == null && selection != null` 时对 `selection` 做占位符包裹，攻击者只要传入非空 `selectionArgs` 即可将任意 `selection` 与 `sortOrder` 送入 `sqlQuery.query(...)`；在 `deleteSingleFile` 与 `deleteDirectory` 中，`where` 参数也直接拼接进入 `db.delete(...)`。
  3. 利用 `DiskLruImageCacheFileProvider` 的 `openFile` 缺陷：调用 `ContentResolver.acquireContentProviderClient(Uri.parse("content://org.nextcloud.imageCache.provider"))` 后，以 `"w"`（写入模式）调用 `openFile(uri, "w")`；由于重写的 `openFile` 方法完全忽略 `mode` 参数并直接返回 `getParcelFileDescriptorForOCFile(getFile(uri))`，调用方在无 `MANAGE_DOCUMENTS` 权限的情况下即可取得目标缓存文件的 `ParcelFileDescriptor` 句柄。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免弹窗静默读取云盘敏感表记录与缓存缩略图

* **行为序列与强迫交互**：
  1. 攻击应用通过 `ContentResolver.query` 读取前述临时文件记录被改写后的 `path` 字段，从而越权提取原本需特殊权限才能访问的 `filelist` 数据库敏感表数据（包括 `ocshares` 表中所有 Nextcloud 共享文件的访问 `token`，进而可构造链接访问对应共享文件），并在读取完成后调用 `delete` 删除临时记录。
  2. 攻击应用利用写模式获取的 `ParcelFileDescriptor` 构造 `FileInputStream`，在零弹窗、零用户交互及无 `MANAGE_DOCUMENTS` 权限的条件下，将 Nextcloud 管理文件的缓存图像缩略图完整读取并拷贝至攻击者本地私有存储目录，造成敏感信息泄露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`FileContentProvider` Manifest 导出与 `isCallerNotAllowed` 权限缺口（`GHSL-2021-1007` / `CVE-2021-43863`）**：
```xml
<provider
    android:name=".providers.FileContentProvider"
    android:authorities="@string/authority"
    android:enabled="true"
    android:exported="true"
    android:label="@string/sync_string_files"
    android:syncable="true">
    --snip--
</provider>
```
```java
// FileContentProvider.java:1018 (false 表示允许调用方访问)
private boolean isCallerNotAllowed(Uri uri) {
    switch (mUriMatcher.match(uri)) {
        case SHARES:
        case CAPABILITIES:
        case UPLOADS:
        case SYNCED_FOLDERS:
        case EXTERNAL_LINKS:
        case ARBITRARY_DATA:
        case VIRTUAL:
        case FILESYSTEM:
            String callingPackage = mContext.getPackageManager().getNameForUid(Binder.getCallingUid());
            return callingPackage == null || !callingPackage.equals(mContext.getPackageName());
        case ROOT_DIRECTORY:
        case SINGLE_FILE:
        case DIRECTORY:
        default:
            return false;
    }
}
```

* **`FileContentProvider` 危险 SQL 拼接与未净化参数传递路径**：
```java
// FileContentProvider.java:199 deleteSingleFile / FileContentProvider.java:220 deleteDirectory
count = db.delete(
    ProviderTableMeta.FILE_TABLE_NAME,
    ProviderTableMeta._ID + "=" + uri.getPathSegments().get(1)
        + (!TextUtils.isEmpty(where) ? " AND (" + where + ")" : ""),
    whereArgs
);

// FileContentProvider.java:137
count = db.delete(ProviderTableMeta.FILE_TABLE_NAME, where, whereArgs);

// FileContentProvider.java:617 query（调用方传入非空 selectionArgs 即可绕过此检查）
if (selectionArgs == null && selection != null) {
    selectionArgs = new String[]{ selection };
    selection = "(?)";
}
sqlQuery.setStrict(true);
Cursor c = sqlQuery.query(db, projectionArray, selection, selectionArgs, null, null, order);

// FileContentProvider.java:658 update
return db.update(ProviderTableMeta.FILE_TABLE_NAME, values, selection, selectionArgs);
```
  * **概念验证触发机制摘要**：同机无特权应用先向 `content://org.nextcloud/file` 插入占位文件条目，随后借助 `update` 入口在字段映射键名中注入 SQL 子查询，将目标表（如 `SQLITE_MASTER` 或 `ocshares`）的敏感列数据回写至该条目的 `path` 字段，再经 `query` 读出并调用 `delete` 清理占位记录。

* **`DiskLruImageCacheFileProvider` 缺失 `writePermission` 与忽略 `mode` 参数缺陷（`GHSL-2021-1008` / `CVE-2021-41166`）**：
```xml
<provider
    android:name=".providers.DiskLruImageCacheFileProvider"
    android:authorities="@string/image_cache_provider_authority"
    android:grantUriPermissions="true"
    android:readPermission="android.permission.MANAGE_DOCUMENTS"
    android:exported="true">
</provider>
```
```java
@Override
public ParcelFileDescriptor openFile(@NonNull Uri uri, @NonNull String mode) throws FileNotFoundException {
    return getParcelFileDescriptorForOCFile(getFile(uri));
}
```
  * **概念验证触发机制摘要**：由于 Manifest 未声明 `android:writePermission` 且 `openFile` 忽略了 `mode` 参数，同机无特权应用通过 `acquireContentProviderClient` 连接 `content://org.nextcloud.imageCache.provider` 并以写模式（`"w"`）调用 `openFile`，即可绕过 `MANAGE_DOCUMENTS` 读权限检查并取得缓存缩略图的可读文件描述符。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2021-1007 — CVE-2021-43863 (SQL Injection & Insufficient Permission Control in Nextcloud Android)](https://securitylab.github.com/advisories/GHSL-2021-1007-Nextcloud_Android_app)
  * [Nextcloud Security Advisory — GHSA-wrwg-jwpg-r3c4](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-wrwg-jwpg-r3c4)
  * [Nextcloud Android Security Advisory — GHSA-vjp2-f63v-w479](https://github.com/nextcloud/android/security/advisories/GHSA-vjp2-f63v-w479)
