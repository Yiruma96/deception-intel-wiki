# [事件] Android官方Zip Path Traversal（ZipSlip）风险规范剖析恶意归档借..与目录穿越覆写应用私有存储并实现代码执行

* **攻击类型**：高危权限诱导 / 归档解压路径穿越（Zip Path Traversal / ZipSlip，涉及 ZIP、TAR、RAR、7z 等压缩格式，借 `../` 目录穿越实现任意文件覆写与代码执行；OWASP 分类：`MASVS-STORAGE: Storage`）
* **活跃时间与地区**：2024 年 09 月（规范记录） · 全球（Android 平台存储与归档解析通用风险；官方规范未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 标准压缩包 `java.util.zip`（`ZipInputStream`、`ZipEntry`）及第三方 TAR、RAR、7z 解压库；原文为官方安全风险规范，未指向单一特定恶意家族、包名、签名证书、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造含目录穿越条目的恶意压缩归档

* **行为序列与强迫交互**：
  1. 攻击者利用 ZIP 等压缩归档内部以完整限定名（fully qualified name）存储每个压缩文件的格式特性，在归档条目的文件名中嵌入斜杠及目录穿越字符 `../`（类似问题亦存在于处理 TAR、RAR、7z 格式的第三方解压库中）。
  2. 攻击者将该恶意归档通过外部来源（如附件、网页下载或外部导入通道）投递给目标设备上的用户或目标应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导目标应用导入并触发未校验路径的解压流程

* **行为序列与强迫交互**：
  1. 受害设备上的目标 Android 应用通过 `ZipInputStream` 等外部或内置解压代码片段读取该归档条目。
  2. 由于 `java.util.zip` 包默认不检查归档条目名称中是否包含 `../` 目录穿越字符，许多第三方外部解压代码片段或库也存在同类缺陷。
  3. 应用从 `ZipEntry` 提取文件名后，直接将其与目标解压目录路径拼接（`File(targetPath, name)`），未校验解析后的规范路径（`canonicalPath`）是否严格处于预期目标目录之下，也未检查目标目录是否安全（仅应用自身可写、非攻击者可控，以避免符号链接攻击）或是否为空目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：逃逸目标目录并覆写应用私有存储文件

* **行为序列与强迫交互**：
  1. 含有 `../` 的条目名称在路径拼接后发生目录逃逸，跳出预期解压子目录并定位至应用私有存储或其他可写位置中的既有文件。
  2. 解压写入过程直接完成任意文件覆写（Arbitrary File Overwrite），或覆盖目标目录中原本存在的关键文件（若解压前未保证目标目录为空）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：触发应用崩溃或借宿主权限上下文实现代码执行

* **行为序列与强迫交互**：
  1. 被覆写的文件破坏应用原有逻辑或被替换为攻击者受控内容，视具体场景可导致应用崩溃（App Crashes）。
  2. 在多数严重场景或极端情况下，通过覆写应用所加载的敏感文件或可执行资源，攻击者得以直接引发应用被攻陷（Application Compromise）并实现任意代码执行（Code Execution）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **漏洞机制与危险 API 特征**：
  * ZIP 归档允许在条目名中保存 `/` 和 `../` 等特殊字符，而 `java.util.zip`（如 `ZipInputStream.getNextEntry()` 与 `ZipEntry.getName()` / `zipEntry.name`）默认不校验条目名是否包含 `../`。
  * 若目标解压目录并非仅由应用自身可写或处于攻击者可控路径下，即使校验了路径字符串仍可能面临符号链接攻击（symlink attacks）；若解压前未确认目标目录为空，还可能意外覆写既有文件。
* **官方规范披露的路径规范化校验与空目录检查代码**：
  * 解压每个条目之前，先使用 `canonicalPath` / `getCanonicalPath()` 校验目标文件是否严格属于目标目录子路径（注意拼接 `File.separator` 防止同前缀目录名绕过）：
```kotlin
companion object {
    @Throws(IOException::class)
    fun newFile(targetPath: File, zipEntry: ZipEntry): File {
        val name: String = zipEntry.name
        val f = File(targetPath, name)
        val canonicalPath = f.canonicalPath
        if (!canonicalPath.startsWith(targetPath.canonicalPath + File.separator)) {
            throw ZipException("Illegal name: $name")
        }
        return f
    }
}
```
```java
public static File newFile(File targetPath, ZipEntry zipEntry) throws IOException {
    String name = zipEntry.getName();
    File f = new File(targetPath, name);
    String canonicalPath = f.getCanonicalPath();
    if (!canonicalPath.startsWith(targetPath.getCanonicalPath() + File.separator)) {
        throw new ZipException("Illegal name: " + name);
    }
    return f;
}
```
  * 开始解压前检查目标位置是否为目录且目录为空，防止意外覆写既有文件：
```kotlin
@Throws(IOException::class)
fun unzip(inputStream: InputStream?, destinationDir: File) {
    if (!destinationDir.isDirectory) {
        throw IOException("Destination is not a directory.")
    }
    val files = destinationDir.list()
    if (files != null && files.isNotEmpty()) {
        throw IOException("Destination directory is not empty.")
    }
    ZipInputStream(inputStream).use { zipInputStream ->
        var zipEntry: ZipEntry
        while (zipInputStream.nextEntry.also { zipEntry = it } != null) {
            val targetFile = File(destinationDir, zipEntry.name)
            // ...
        }
    }
}
```
```java
void unzip(final InputStream inputStream, File destinationDir) throws IOException {
    if (!destinationDir.isDirectory()) {
        throw new IOException("Destination is not a directory.");
    }
    String[] files = destinationDir.list();
    if (files != null && files.length != 0) {
        throw new IOException("Destination directory is not empty.");
    }
    try (ZipInputStream zipInputStream = new ZipInputStream(inputStream)) {
        ZipEntry zipEntry;
        while ((zipEntry = zipInputStream.getNextEntry()) != null) {
            final File targetFile = new File(destinationDir, zipEntry);
            // ...
        }
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zip Path Traversal (ZipSlip) | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/zip-path-traversal)
