# [事件] Android官方外部存储敏感数据风险规范（2026-10更新）剖析共享存储明文落盘致低权应用免高危权限横向窃密

* **攻击类型**：高危权限诱导与共享存储横向窃密/投毒 · 外部存储敏感数据明文落盘（Sensitive Data Stored in External Storage）致任意持有普通存储权限的第三方应用跨包窃密或反向篡改投毒
* **活跃时间与地区**：2026-10（原始档案追踪时间） / 原文抓取于 2026-12-08 · 全球 Android 生态（OWASP 分类对应 `MASVS-STORAGE: Storage`；官方风险规范未披露具体发案数或感染量统计）
* **涉事软件与样本**：涉事系统权限与机制包括 `READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`requestLegacyExternalStorage`、`Scoped Storage`（分区存储，Android 10 API 29 可选开启、Android 11+ 系统强制执行）、`MediaStore API`、应用内部沙箱存储（Internal Storage）、Android KeyStore、全盘加密（Full-Disk Encryption）/ 文件级加密（File-Based Encryption）（官方安全规范文档，无具体恶意软件家族、包名、C2 或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏应用将敏感文件落盘至外部存储且未隔离/加密

* **行为序列与强迫交互**：
  1. 目标应用面向 Android 10（API 29）或更低版本构建（未强制启用 Scoped Storage，或未在 Android 10 中将 `requestLegacyExternalStorage` 设为 `false`），并将永久性或临时性敏感数据明文写入外部存储（external storage）。
  2. 开发者误以为设备已开启全盘加密或文件级加密（Android 10 起）即可防窃密；但官方文档明确指出，全盘/文件级加密仅防范物理接触等特定攻击向量，无法阻止同一设备上的其他应用在运行期通过系统存储 API 读取外部共享文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：低戒心恶意应用获取常规存储读写权限

* **行为序列与强迫交互**：
  1. 恶意应用无需申请无障碍服务、设备管理器或 Root 等高戒心敏感权限，仅在清单中声明并诱导用户授予 `READ_EXTERNAL_STORAGE` 权限（若实施篡改投毒则同时声明 `WRITE_EXTERNAL_STORAGE` 权限）。
  2. 由于外部存储（在未实施分区存储隔离条件下）缺乏应用级沙箱边界，持有常规存储权限的第三方应用即可获得跨应用访问外部存储路径的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默横向窃密或反向篡改注入恶意数据

* **行为序列与强迫交互**：
  1. **分支 A（静默窃密）**：恶意应用利用 `READ_EXTERNAL_STORAGE` 权限，在后台静默读取目标应用永久或临时写入外部存储的敏感文件，绕过内部存储沙箱保护。
  2. **分支 B（文件篡改与投毒攻击）**：声明了 `WRITE_EXTERNAL_STORAGE` 的恶意应用可对外部存储中存放的文件进行任意修改（例如向外部缓存、配置文件或待加载资源中注入恶意数据）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：诱导用户受骗或触发恶意代码执行

* **行为序列与强迫交互**：
  1. 当存在缺陷的宿主应用重新从外部存储读取上述被篡改的数据或代码且未在内部存储校验完整性哈希时，恶意数据会被直接加载至合法应用上下文中。
  2. 官方文档在 Impact 节警示，被篡改并加载的恶意数据可被设计用于**欺骗用户（deceive users）甚至直接实现任意代码执行（achieve code execution）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Sensitive Data Stored in External Storage》规范明确了分区存储（Scoped Storage）、内部存储优先、Android KeyStore 加密以及外部文件完整性校验（SHA-256 哈希须加密保存于内部存储）等技术要点：

1. **Manifest 与版本边界核查要点**：
   * 针对 Android 10（API 29）目标应用：须在 `AndroidManifest.xml` 显式设置 `requestLegacyExternalStorage="false"` 以启用 Scoped Storage，限制应用仅能访问自身创建的文件及通过 `MediaStore API` 存储的音视频等媒体类型；Android 11 及以上系统自动忽略 `requestLegacyExternalStorage` 并强制启用 Scoped Storage。
   * 敏感数据不得明文存放于外部存储，应优先置于内部存储（Internal Storage，受 Android 沙箱保护仅限所属应用访问，非 Root 环境下安全）；确需存入外部存储时须使用强加密算法并将密钥安全存放于 `Android KeyStore`。

2. **外部加载文件或代码的 SHA-256 完整性校验模板（Kotlin / Java）**：
   对于必须从外部存储加载数据或代码的场景，官方要求在加载前校验摘要，并将预期哈希值加密存储于内部存储中：
```kotlin
package com.example.myapplication

import java.io.BufferedInputStream
import java.io.FileInputStream
import java.io.IOException
import java.security.MessageDigest
import java.security.NoSuchAlgorithmException

object FileIntegrityChecker {
    @Throws(IOException::class, NoSuchAlgorithmException::class)
    fun getIntegrityHash(filePath: String?): String {
        val md = MessageDigest.getInstance("SHA-256")
        // You can choose other algorithms as needed
        val buffer = ByteArray(8192)
        var bytesRead: Int
        BufferedInputStream(FileInputStream(filePath)).use { fis ->
            while (fis.read(buffer).also { bytesRead = it } != -1) {
                md.update(buffer, 0, bytesRead)
            }
        }
    }

    private fun bytesToHex(bytes: ByteArray): String {
        val sb = StringBuilder()
        for (b in bytes) {
            sb.append(String.format("%02x", b))
        }
        return sb.toString()
    }

    @Throws(IOException::class, NoSuchAlgorithmException::class)
    fun verifyIntegrity(filePath: String?, expectedHash: String): Boolean {
        val actualHash = getIntegrityHash(filePath)
        return actualHash == expectedHash
    }

    @Throws(Exception::class)
    @JvmStatic
    fun main(args: Array<String>) {
        val filePath = "/path/to/your/file"
        val expectedHash = "your_expected_hash_value"
        if (verifyIntegrity(filePath, expectedHash)) {
            println("File integrity is valid!")
        } else {
            println("File integrity is compromised!")
        }
    }
}
```

```java
package com.example.myapplication;

import java.io.BufferedInputStream;
import java.io.FileInputStream;
import java.io.IOException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

public class FileIntegrityChecker {
    public static String getIntegrityHash(String filePath)
            throws IOException, NoSuchAlgorithmException {
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        // You can choose other algorithms as needed
        byte[] buffer = new byte[8192];
        int bytesRead;
        try (BufferedInputStream fis =
                new BufferedInputStream(new FileInputStream(filePath))) {
            while ((bytesRead = fis.read(buffer)) != -1) {
                md.update(buffer, 0, bytesRead);
            }
        }
        byte[] digest = md.digest();
        return bytesToHex(digest);
    }

    private static String bytesToHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        for (byte b : bytes) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }

    public static boolean verifyIntegrity(String filePath, String expectedHash)
            throws IOException, NoSuchAlgorithmException {
        String actualHash = getIntegrityHash(filePath);
        return actualHash.equals(expectedHash);
    }

    public static void main(String[] args) throws Exception {
        String filePath = "/path/to/your/file";
        String expectedHash = "your_expected_hash_value";
        if (verifyIntegrity(filePath, expectedHash)) {
            System.out.println("File integrity is valid!");
        } else {
            System.out.println("File integrity is compromised!");
        }
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sensitive Data Stored in External Storage | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sensitive-data-external-storage)
