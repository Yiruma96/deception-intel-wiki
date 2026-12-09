# [事件] Android官方Dirty Stream规范（不可信ContentProvider文件名）披露恶意共享源借路径穿越覆写目标App私有代码与配置

* **攻击类型**：跨应用组件交互漏洞与零权限沙箱越界 · Dirty Stream（不可信 `ContentProvider` / `FileProvider` 文件名路径穿越，`CWE-73` / `MASVS-CODE`）
* **活跃时间与地区**：2024-09（官方规范归档时间） · 全球 · 适用于所有作为文件接收端（Client Application）并盲信外部共享源返回文件名的 Android 应用（官方规范未披露具体受影响应用数量或涉案金额）
* **涉事软件与样本**：涉事组件为 Android `FileProvider`（`ContentProvider` 子类）、接收端应用私有存储目录（`filesDir` / `getFilesDir()`）、`SharedPreferences` 配置文件及应用私有代码文件；漏洞分类归属 `OWASP MASVS-CODE: Code Quality` 与 `CWE-73 External Control of Filename or Path`；贡献研究方为 Microsoft Threat Intelligence 的 Dimitrios Valsamaras 与 Michael Peck（对应研究《Dirty Stream Attack: Turning Android Share Targets Into Attack Vectors》）；无具体恶意样本包名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造恶意共享源 `FileProvider`

* **行为序列与强迫交互**：
  1. 在 Android 跨应用文件分享模型中，提供文件的应用被称为服务端应用（Server Application），通过 `FileProvider`（`ContentProvider` 的子类）向作为客户端应用（Client Application）的接收方共享文件。
  2. 攻击者开发一个无需敏感存储或高危权限的恶意服务端应用，在其中自定义并实现受攻击者控制的恶意 `FileProvider`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借系统分享交互传递含路径穿越序列的文件名

* **行为序列与强迫交互**：
  1. 攻击者诱导或触发目标客户端应用接收来自恶意服务端应用的共享文件请求（例如通过 Share Target 分享或打开外部文件）。
  2. 当客户端应用查询共享文件的文件描述符（`fd`）及元信息（如通过 Cursor 读取服务端返回的展示文件名 `displayName`）时，恶意 `FileProvider` 在提供的文件名中植入路径穿越字符（如 `../` 及目录分隔符 `/`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标应用盲信输入写入私有目录引发覆写与代码执行

* **行为序列与强迫交互**：
  1. 若客户端应用在将接收到的文件流写入自身应用专属存储（app-specific storage，如 `context.filesDir`）时，未忽略外部传入的文件名、也未对路径穿越字符执行过滤与规范化（Canonicalization）校验，而是直接拼接服务端提供的文件名构建目标文件路径。
  2. 恶意共享源即可利用路径穿越将文件写入客户端应用沙箱内的任意目标位置，覆写客户端应用的 `SharedPreferences` 等配置文件以篡改应用行为，或直接覆写应用自身的可执行代码文件，最终在目标客户端应用上下文中实现恶意代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **漏洞归因与规范定位**：
  * OWASP 分类：`MASVS-CODE: Code Quality`；弱点编号：`CWE-73 External Control of Filename or Path`。
  * 攻击本质：客户端应用将不可信服务端 `ContentProvider` / `FileProvider` 返回的文件名直接用于文件系统路径构造。
* **官方推荐缓解方案一：忽略外部文件名并生成内部唯一临时文件名（Kotlin / Java）**：
  接收方完全不读取或不使用服务端提供的文件名，直接调用 `File.createTempFile("temp", null, cacheDir)`（或 `getCacheDir()`）将文件描述符 `fd` 内容安全写入内部缓存目录：

```kotlin
// Code in https://developer.android.com/training/secure-file-sharing/request-file#OpenFile
// used to obtain file descriptor (fd)
try {
    val inputStream = FileInputStream(fd)
    val tempFile = File.createTempFile("temp", null, cacheDir)
    val outputStream = FileOutputStream(tempFile)
    val buf = ByteArray(1024)
    var len: Int
    len = inputStream.read(buf)
    while (len > 0) {
        if (len != -1) {
            outputStream.write(buf, 0, len)
            len = inputStream.read(buf)
        }
    }
    inputStream.close()
    outputStream.close()
} catch (e: IOException) {
    e.printStackTrace()
    Log.e("MainActivity", "File copy error.")
    return
}
```

```java
// Code in https://developer.android.com/training/secure-file-sharing/request-file#OpenFile
// used to obtain file descriptor (fd)
FileInputStream inputStream = new FileInputStream(fd);
// Create a temporary file
File tempFile = File.createTempFile("temp", null, getCacheDir());
// Copy the contents of the file to the temporary file
try (OutputStream outputStream = new FileOutputStream(tempFile)) {
    byte[] buffer = new byte[1024];
    int length;
    while ((length = inputStream.read(buffer)) > 0) {
        outputStream.write(buffer, 0, length);
    }
} catch (IOException e) {
    e.printStackTrace();
    Log.e("MainActivity", "File copy error.");
    return;
}
```

* **官方推荐缓解方案二：对 `displayName` 执行路径字符净化与规范化路径校验（Kotlin / Java）**：
  若业务确需保留文件名，必须剥离目录分隔符 `/` 并替换 `".."` 与 `"/"` 为 `"_"`，再结合 `saferOpenFile(filePath, context.filesDir.canonicalPath)` 进行规范化路径边界校验以阻断路径穿越：

```kotlin
protected fun sanitizeFilename(displayName: String): String {
    val badCharacters = arrayOf("..", "/")
    val segments = displayName.split("/")
    var fileName = segments[segments.size - 1]
    for (suspString in badCharacters) {
        fileName = fileName.replace(suspString, "_")
    }
    return fileName
}

val displayName = returnCursor.getString(nameIndex)
val fileName = sanitizeFilename(displayName)
val filePath = File(context.filesDir, fileName).path
// saferOpenFile defined in Android developer documentation
val outputFile = saferOpenFile(filePath, context.filesDir.canonicalPath)
// fd obtained using Requesting a shared file from Android developer documentation
val inputStream = FileInputStream(fd)
// Copy the contents of the file to the new file
try {
    val outputStream = FileOutputStream(outputFile)
    val buffer = ByteArray(1024)
    var length: Int
    while (inputStream.read(buffer).also { length = it } > 0) {
        outputStream.write(buffer, 0, length)
    }
} catch (e: IOException) {
    // Handle exception
}
```

```java
protected String sanitizeFilename(String displayName) {
    String[] badCharacters = new String[]{"..", "/"};
    String[] segments = displayName.split("/");
    String fileName = segments[segments.length - 1];
    for (String suspString : badCharacters) {
        fileName = fileName.replace(suspString, "_");
    }
    return fileName;
}

String displayName = returnCursor.getString(nameIndex);
String fileName = sanitizeFilename(displayName);
String filePath = new File(context.getFilesDir(), fileName).getPath();
// saferOpenFile defined in Android developer documentation
File outputFile = saferOpenFile(filePath, context.getFilesDir().getCanonicalPath());
// fd obtained using Requesting a shared file from Android developer documentation
FileInputStream inputStream = new FileInputStream(fd);
// Copy the contents of the file to the new file
try (OutputStream outputStream = new FileOutputStream(outputFile)) {
    byte[] buffer = new byte[1024];
    int length;
    while ((length = inputStream.read(buffer)) > 0) {
        outputStream.write(buffer, 0, length);
    }
} catch (IOException e) {
    // Handle exception
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Improperly trusting ContentProvider-provided filename (Dirty Stream) - Android Developers](https://developer.android.com/privacy-and-security/risks/untrustworthy-contentprovider-provided-filename)
