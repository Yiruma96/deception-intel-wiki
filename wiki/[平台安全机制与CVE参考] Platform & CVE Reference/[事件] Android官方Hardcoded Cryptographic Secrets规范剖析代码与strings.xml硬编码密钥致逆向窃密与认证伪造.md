# [事件] Android官方Hardcoded Cryptographic Secrets规范剖析代码与strings.xml硬编码密钥致逆向窃密与认证伪造

* **攻击类型**：密码学存储与凭据管理缺陷（OWASP MASVS-CRYPTO / CWE-321: Use of Hard-coded Cryptographic Key）—— 代码及资源文件硬编码密钥致静态逆向提取与敏感数据访问
* **活跃时间与地区**：2024-09 收录（Android Developers 官方安全风险规范，原文未标注具体发布日期） · 全球 · 适用于所有使用对称加密或硬编码凭据的 Android 应用（原文未披露具体发案数、感染量或涉案金额；官方明确注释本规范不针对 API Key 保护）
* **涉事软件与样本**：将密钥以明文字符串或字节数组形式硬编码于源码或 `strings.xml` 等资产文件（Asset File）中的 Android 应用；涉及系统机制包括 `strings.xml`、`KeyChain` API、`AndroidKeyStore`、`KeyGenParameterSpec`、`KeyGenerator` 与 `AES/GCM/NoPadding`；无特定恶意家族、包名、域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用开发期硬编码密钥（违背 Kerckhoffs 原则）

* **行为序列与强迫交互**：
  1. 应用开发者虽采用健壮的加密算法保护数据机密性与完整性，但忽视了密钥安全存储机制，未调用系统 `KeyChain` API 或 `AndroidKeyStore` 提供程序。
  2. 开发者直接将加密密钥（Secret）作为字符串或字节数组硬编码在应用代码（Java/Kotlin）中，或明文存入 `strings.xml` 等应用资源/资产文件内，从根源上违背 Kerckhoffs 原则（Kerchoff's principle），导致安全模型失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：获取 APK 并实施静态逆向工程

* **行为序列与强迫交互**：
  1. 攻击者获取目标 Android 应用安装包（APK），并使用常规逆向工程工具（Reverse Engineering Tools）对安装包进行解包与反编译。
  2. 攻击者直接检索反编译代码中的常量字符串、字节数组以及解包后的 `strings.xml` 等资源文件，以极低成本定位并提取出硬编码的加密密钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：解密与越权访问敏感数据

* **行为序列与强迫交互**：
  1. 攻击者利用提取到的硬编码密钥，结合具体运行条件对应用所保护的密文数据实施解密或破坏完整性校验。
  2. 攻击者成功读取或访问本应受密码学保护的用户敏感数据，造成重大安全事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：规范化缓解与硬件级密钥托管（官方修复路径）

* **行为序列与强迫交互**：
  1. 对于系统级共享凭据，应用应迁移至 `KeyChain` API 进行统一托管与访问控制。
  2. 对于应用自身专用的密钥，应通过 `AndroidKeyStore` 提供程序配合 `KeyGenParameterSpec` 在安全容器内生成并存储 256 位 `AES/GCM/NoPadding` 随机化加密密钥，确保仅应用自身可使用而无法从静态资产中导出明文密钥。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **风险定位特征（CWE-321 / OWASP MASVS-CRYPTO）**：
  * 硬编码缺陷常见位置：应用源码中的字符串（String）或字节数组（Byte Array）常量、以及 `strings.xml` 等应用资产文件（Asset File）。
* **官方推荐的安全密钥生成与加解密实现（`AndroidKeyStore`）**：

```kotlin
private val ANDROID_KEY_STORE_PROVIDER = "AndroidKeyStore"
private val ANDROID_KEY_STORE_ALIAS = "AES_KEY_DEMO"

@Throws(
    KeyStoreException::class,
    NoSuchAlgorithmException::class,
    NoSuchProviderException::class,
    InvalidAlgorithmParameterException::class
)
private fun createAndStoreSecretKey() {
    val builder: KeyGenParameterSpec.Builder = KeyGenParameterSpec.Builder(
        ANDROID_KEY_STORE_ALIAS,
        KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT
    )
    val keySpec: KeyGenParameterSpec = builder
        .setKeySize(256)
        .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
        .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
        .setRandomizedEncryptionRequired(true)
        .build()

    val aesKeyGenerator: KeyGenerator = KeyGenerator.getInstance(
        KeyProperties.KEY_ALGORITHM_AES,
        ANDROID_KEY_STORE_PROVIDER
    )
    aesKeyGenerator.init(keySpec)
    val key: SecretKey = aesKeyGenerator.generateKey()
}

@Throws(
    KeyStoreException::class,
    UnrecoverableEntryException::class,
    NoSuchAlgorithmException::class,
    CertificateException::class,
    IOException::class,
    NoSuchPaddingException::class,
    InvalidKeyException::class,
    IllegalBlockSizeException::class,
    BadPaddingException::class
)
private fun encryptWithKeyStore(plainText: String): ByteArray? {
    // Initialize KeyStore
    val keyStore: KeyStore = KeyStore.getInstance(ANDROID_KEY_STORE_PROVIDER)
    keyStore.load(null)

    // Retrieve the key with alias androidKeyStoreAlias created before
    val keyEntry: KeyStore.SecretKeyEntry = keyStore.getEntry(
        ANDROID_KEY_STORE_ALIAS,
        null
    ) as KeyStore.SecretKeyEntry
    val key: SecretKey = keyEntry.secretKey

    // Use the secret key at your convenience
    val cipher: Cipher = Cipher.getInstance("AES/GCM/NoPadding")
    cipher.init(Cipher.ENCRYPT_MODE, key)
    return cipher.doFinal(plainText.toByteArray())
}
```

```java
static private final String ANDROID_KEY_STORE_PROVIDER = "AndroidKeyStore";
static private final String ANDROID_KEY_STORE_ALIAS = "AES_KEY_DEMO";

private void createAndStoreSecretKey()
        throws KeyStoreException, NoSuchAlgorithmException, NoSuchProviderException, InvalidAlgorithmParameterException {
    KeyGenParameterSpec.Builder builder = new KeyGenParameterSpec.Builder(
            ANDROID_KEY_STORE_ALIAS,
            KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT
    );
    KeyGenParameterSpec keySpec = builder
            .setKeySize(256)
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setRandomizedEncryptionRequired(true)
            .build();

    KeyGenerator aesKeyGenerator = KeyGenerator.getInstance(
            KeyProperties.KEY_ALGORITHM_AES,
            ANDROID_KEY_STORE_PROVIDER
    );
    aesKeyGenerator.init(keySpec);
    SecretKey key = aesKeyGenerator.generateKey();
}

private byte[] encryptWithKeyStore(final String plainText)
        throws KeyStoreException, UnrecoverableEntryException, NoSuchAlgorithmException,
        CertificateException, IOException, NoSuchPaddingException, InvalidKeyException,
        IllegalBlockSizeException, BadPaddingException {
    // Initialize KeyStore
    KeyStore keyStore = KeyStore.getInstance(ANDROID_KEY_STORE_PROVIDER);
    keyStore.load(null);

    // Retrieve the key with alias ANDROID_KEY_STORE_ALIAS created before
    KeyStore.SecretKeyEntry keyEntry = (KeyStore.SecretKeyEntry) keyStore.getEntry(
            ANDROID_KEY_STORE_ALIAS,
            null
    );
    SecretKey key = keyEntry.getSecretKey();

    // Use the secret key at your convenience
    final Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, key);
    return cipher.doFinal(plainText.getBytes());
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hardcoded Cryptographic Secrets | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/hardcoded-cryptographic-secrets)
