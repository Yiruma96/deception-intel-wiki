# [事件] Android官方Dynamic Code Loading（DCL）风险规范（2026-10更新）剖析远端热加载DEX与原生载荷绕过商店审核与静态权限审查

* **攻击类型**：动态代码加载（DCL）与安全边界规避 · 远端/外部存储未校验代码热加载、载荷篡改替换及 Google Play 政策违规（`OWASP MASVS-CODE`）
* **活跃时间与地区**：规范追踪更新至 2026-10 · 全球 · 适用于所有在运行期动态加载本地外部存储或远端 URL 可执行代码（含 DEX、APK 与原生库）的 Android 应用（官方规范未披露具体发案数或涉案金额）
* **涉事软件与样本**：涉事风险归类为 `OWASP MASVS-CODE: Code Quality` 中的 Dynamic Code Loading（DCL）；涉及存储位置包括应用内部存储（internal storage）、分区存储（scoped storage，Android 10 及以上）、外部存储（external storage）及远端 URL；官方规范同时指出多种动态代码加载形式（尤其是使用远端源的 DCL）违反 Google Play 政策并可能导致应用被下架/封禁（suspension）；无具体恶意样本包名、C2 域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用引入动态代码加载接口或依赖外部/远端代码源

* **行为序列与强迫交互**：
  1. 应用在未具备不可替代业务需求的情况下，未将完整功能直接编译打包进应用本体，而是在运行期引入动态代码加载（Dynamic Code Loading）机制。
  2. 待加载代码若存放在外部存储（而非应用内部存储或 Android 10+ 分区存储），或通过不受信任的第三方远端 URL 获取，即暴露于其他应用或外部攻击者的修改路径之下；在对抗场景下，宿主外壳应用也可通过先安装洁净主体、后动态拉取远端代码的模式规避安装前的静态代码与权限审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：篡改、替换或损毁待加载载荷

* **行为序列与强迫交互**：
  1. 若应用在加载前未实施完整性校验（Integrity Checks）或代码签名验证（Code Signing Verification），且哈希校验值未安全加密保存在应用内部存储中，攻击者一旦触及外部存储或远端分发链路上的待加载代码文件，即可对其实施篡改或替换。
  2. 即使攻击者无法直接注入自定义恶意逻辑，也可通过破坏或删除外部待加载代码文件来影响目标应用的可用性（DoS / 拒绝服务）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：在宿主权限上下文中执行被篡改逻辑并窃密或违规封禁

* **行为序列与强迫交互**：
  1. 目标应用在运行期无校验地将已被篡改或来自不可信远端源的代码加载进自身进程执行，从而在宿主应用既有权限上下文中触发数据外泄（Data Exfiltration）及任意代码执行利用（Code Execution Exploits）。
  2. 对于主动使用远端动态代码加载的发布者，该行为亦直接触犯 Google Play 政策，官方明确提示此类行为可导致应用遭到 Google Play 封禁处理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **规范风险定性与四重防线要求**：
  * **避免 DCL**：除非存在明确业务必要，否则应禁止动态代码加载，将全部功能直接内置于应用安装包内。
  * **限定可信源**：本地待加载代码应置于应用内部存储或分区存储（Android 10 及以上），防止其他应用与用户直接访问；远端代码应部署于自有基础设施并遵循安全实践，避免使用不可信第三方源。
  * **强制完整性校验**：加载远端资源时应使用子资源完整性校验（Subresource Integrity）；从外部存储加载资源时，必须在加载前校验文件哈希，且预期哈希值本身应加密保存于应用内部存储中。
  * **代码签名校验**：在加载前对代码进行数字签名并验证签名完整性，以同时防护代码本体与哈希校验逻辑免遭篡改。
* **官方 SHA-256 完整性校验参考实现（`FileIntegrityChecker`，Kotlin / Java）**：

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
        val buffer = ByteArray(8192)
        var bytesRead: Int
        BufferedInputStream(FileInputStream(filePath)).use { fis ->
            while (fis.read(buffer).also { bytesRead = it } != -1) {
                md.update(buffer, 0, bytesRead)
            }
        }
        return bytesToHex(md.digest())
    }

    private fun bytesToHex(bytes: ByteArray): String {
        val sb = StringBuilder(bytes.size * 2)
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
        byte[] buffer = new byte[8192];
        int bytesRead;
        try (BufferedInputStream fis = new BufferedInputStream(new FileInputStream(filePath))) {
            while ((bytesRead = fis.read(buffer)) != -1) {
                md.update(buffer, 0, bytesRead);
            }
        }
        byte[] digest = md.digest();
        return bytesToHex(digest);
    }

    private static String bytesToHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder(bytes.length * 2);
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
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dynamic Code Loading | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/dynamic-code-loading)
