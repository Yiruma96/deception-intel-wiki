# [事件] Android官方ContentResolver困惑代理人（Confused Deputy）规范揭示借file与与与 URI诱骗高权邮件与分享App代读受保护私有文件

* **攻击类型**：高危权限诱导与跨应用困惑代理人（Confused Deputy）权限越界（`file://` / `content://` URI 路径遍历、符号链接 TOCTOU 竞态与权限代理窃密）
* **活跃时间与地区**：2024 年 9 月披露/收录 · 全球（Android Developers 安全风险规范，归属 OWASP `MASVS-PLATFORM: Platform Interaction`；原文为平台通用漏洞模型与缓解规范，未披露具体在野发案数、感染量或涉案金额）
* **涉事软件与样本**：受影响的 `android.content.ContentResolver` 文件/流访问接口（`openFile()`、`openFileDescriptor()`、`openInputStream()`、`openOutputStream()`、`openAssetFileDescriptor()`）；攻击载荷载体为恶意图库（malicious gallery）或文件选择器（file picker）构造的不可信 `file://` 与 `content://` URI（对比 `android.resource://`）；受害代理宿主为邮件客户端（mail app）、社交分享客户端、生态互信应用或持有 `READ_CONTACTS` 等运行时权限的高权应用；涉及高敏受保护路径 `/proc/`、`/data/misc/`、应用私有 `data/` 目录、内部数据库、内部 `ContentProvider` 及 `SharedPreferences`（原文未点名具体在野恶意包名、域名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零权限恶意应用伪装图库或文件选择器落地终端

* **行为序列与强迫交互**：
  1. 攻击者开发一个自身不具备访问目标受保护文件或系统敏感数据权限的恶意应用，并将其构建为可响应文件选取请求的恶意图库（malicious gallery）或恶意文件选择器（file picker），从而避免触发用户对敏感权限的警惕。
  2. 当受害设备上的高权限应用（例如具备读写自身私有数据库、接收同生态签名/自定义权限保护数据，或持有 `READ_CONTACTS` 等运行时权限的邮件客户端或分享应用）向外部组件发起文件、照片或附件选取交互时，攻击者引导或等待用户选用该恶意选择器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：回传特制 `file://` 或 `content://` URI 实施路径与符号链接欺骗

* **行为序列与强迫交互**：
  1. 恶意图库或文件选择器并不返回常规的外部媒体路径，而是向调用方返回一个完全或部分由攻击者控制的恶意 `file://` URI 或 `content://` URI。
  2. **针对 `file://` URI 的四种攻击变体**：
     - 直接构造完全由攻击者控制、明确指向目标应用内部敏感文件（如内部数据库或 `SharedPreferences`）的 `file://` URI；
     - 构造部分路径可控的 `file://` URI，利用路径遍历（path traversal）逃逸至受限目录；
     - 构造指向攻击者控制的符号链接（symlink）的 `file://` URI，由该符号链接间接指向目标应用的内部私有文件；
     - **竞态条件（TOCTOU）切换**：在安全路径检查与实际文件描述符打开/使用之间的时间窗口内，反复将符号链接的目标从合法文件切换为目标应用的内部文件，绕过常规路径字符串校验。
  3. **针对 `content://` URI 的两类攻击场景**：
     - 指向受害应用自身的内部、非导出（non-exported）或受权限保护的 `ContentProvider`，例如诱使邮件应用在“添加外部照片”流程中把自身内部 ContentProvider 的私密数据当作附件挂载；
     - 指向设备上第三方应用 X 的受保护 `ContentProvider`（例如同生态内定义了自定义权限/认证机制并信任受害应用的应用，或依赖 `READ_CONTACTS` 等运行时权限才能读取的系统 Provider），而该资源原本严格禁止恶意应用直接访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高权应用未经完整校验即调用 `ContentResolver` 解析 URI

* **行为序列与强迫交互**：
  1. 受害的高权限应用（如邮件或分享应用）收到恶意选择器返回的 URI 后，未验证 `ParcelFileDescriptor` 与规范化路径的设备号/inode 一致性，也未校验目标 `ContentProvider` 的归属包名、导出状态（`exported`）或显式 URI 授权（`checkUriPermission`）。
  2. 受害应用直接在自身高权限上下文中，将该不可信 URI 传入 `ContentResolver` 的 `openFile()`、`openFileDescriptor()`、`openInputStream()`、`openOutputStream()` 或 `openAssetFileDescriptor()` 等 API 获取文件描述符或读写流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：充当“困惑代理人”代读或篡改受保护数据并中继外泄

* **行为序列与强迫交互**：
  1. 依托受害应用自身拥有的文件系统权限、自定义生态互信身份或 `READ_CONTACTS` 等运行时权限，`ContentResolver` 成功打开了攻击者自身绝无权限触及的私有文件、内部数据库、`SharedPreferences` 或第三方应用附件。
  2. 受害应用随后将读取到的受保护数据作为邮件附件或分享内容打包发送或转交回攻击者侧，甚至在写流场景下按恶意 URI 修改受保护数据，完成典型的“困惑代理人（Confused Deputy）”无权限越界窃密与篡改闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方文档针对 `file://` 与 `content://` URI 困惑代理人攻击提供的完整端侧校验代码（Kotlin 与 Java 双版本）：

* **1. `file://` URI 规范化、TOCTOU 符号链接竞态检测与高危路径阻断（必须针对每次使用的文件描述符校验，若复用 URI 须重新校验）**

Kotlin 实现：
```kotlin
fun isValidFile(ctx: Context, pfd: ParcelFileDescriptor, fileUri: Uri): Boolean {
    // Canonicalize to resolve symlinks and path traversals.
    val fdCanonical = File(fileUri.path!!).canonicalPath
    val pfdStat: StructStat = Os.fstat(pfd.fileDescriptor)
    // Lstat doesn't follow the symlink.
    val canonicalFileStat: StructStat = Os.lstat(fdCanonical)

    // Since we canonicalized (followed the links) the path already,
    // the path shouldn't point to symlink unless it was changed in the meantime.
    if (OsConstants.S_ISLNK(canonicalFileStat.st_mode)) {
        return false
    }

    val sameFile = pfdStat.st_dev == canonicalFileStat.st_dev &&
                   pfdStat.st_ino == canonicalFileStat.st_ino
    if (!sameFile) {
        return false
    }
    return !isBlockedPath(ctx, fdCanonical)
}

fun isBlockedPath(ctx: Context, fdCanonical: String): Boolean {
    // Paths that should rarely be exposed
    if (fdCanonical.startsWith("/proc/") || fdCanonical.startsWith("/data/misc/")) {
        return true
    }
    // Implement logic to block desired directories. For example, specify
    // the entire app data/ directory to block all access.
}
```

Java 实现：
```java
boolean isValidFile(Context ctx, ParcelFileDescriptor pfd, Uri fileUri) {
    // Canonicalize to resolve symlinks and path traversals
    String fdCanonical = new File(fileUri.getPath()).getCanonicalPath();
    StructStat pfdStat = Os.fstat(pfd.getFileDescriptor());
    // Lstat doesn't follow the symlink.
    StructStat canonicalFileStat = Os.lstat(fdCanonical);

    // Since we canonicalized (followed the links) the path already,
    // the path shouldn't point to symlink unless it was changed in the meantime
    if (OsConstants.S_ISLNK(canonicalFileStat.st_mode)) {
        return false;
    }

    boolean sameFile = pfdStat.stDev == canonicalFileStat.stDev &&
                       pfdStat.stIno == canonicalFileStat.stIno;
    if (!sameFile) {
        return false;
    }
    return !isBlockedPath(ctx, fdCanonical);
}

boolean isBlockedPath(Context ctx, String fdCanonical) {
    // Paths that should rarely be exposed
    if (fdCanonical.startsWith("/proc/") || fdCanonical.startsWith("/data/misc/")) {
        return true;
    }
    // Implement logic to block desired directories. For example, specify
    // the entire app data/ directory to block all access.
}
```

* **2. `content://` URI 归属校验、导出状态校验与显式 URI 权限核验**

检查 URI 是否指向当前应用自身内部 `ContentProvider`（Kotlin / Java）：
```kotlin
fun belongsToCurrentApplication(ctx: Context, uri: Uri): Boolean {
    val authority: String = uri.authority.toString()
    val info: ProviderInfo = ctx.packageManager.resolveContentProvider(authority, 0)!!
    return ctx.packageName.equals(info.packageName)
}
```
```java
boolean belongsToCurrentApplication(Context ctx, Uri uri) {
    String authority = uri.getAuthority();
    ProviderInfo info = ctx.getPackageManager().resolveContentProvider(authority, 0);
    return ctx.getPackageName().equals(info.packageName);
}
```

检查目标 `ContentProvider` 是否导出（Kotlin / Java）：
```kotlin
fun isExported(ctx: Context, uri: Uri): Boolean {
    val authority: String = uri.authority.toString()
    val info: ProviderInfo = ctx.packageManager.resolveContentProvider(authority, 0)!!
    return info.exported
}
```
```java
boolean isExported(Context ctx, Uri uri) {
    String authority = uri.getAuthority();
    ProviderInfo info = ctx.getPackageManager().resolveContentProvider(authority, 0);
    return info.exported;
}
```

检查当前进程是否获得了该 URI 的显式权限授予（`FLAG_GRANT_READ_URI_PERMISSION` 或 `FLAG_GRANT_WRITE_URI_PERMISSION`），且官方文档提醒若生态内应用不要求 URI 权限授予就能互访数据，应显式禁止对应 Authority（并通过包名前缀黑名单代替逐条枚举以降低漏防风险）：
```kotlin
// grantFlag is one of: FLAG_GRANT_READ_URI_PERMISSION or FLAG_GRANT_WRITE_URI_PERMISSION
fun wasGrantedPermission(ctx: Context, uri: Uri?, grantFlag: Int): Boolean {
    val pid: Int = Process.myPid()
    val uid: Int = Process.myUid()
    return ctx.checkUriPermission(uri, pid, uid, grantFlag) == PackageManager.PERMISSION_GRANTED
}
```
```java
// grantFlag is one of: FLAG_GRANT_READ_URI_PERMISSION or FLAG_GRANT_WRITE_URI_PERMISSION
boolean wasGrantedPermission(Context ctx, Uri uri, int grantFlag) {
    int pid = Process.myPid();
    int uid = Process.myUid();
    return ctx.checkUriPermission(uri, pid, uid, grantFlag) == PackageManager.PERMISSION_GRANTED;
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Content resolvers (Confused Deputy Risk) | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/content-resolver)
