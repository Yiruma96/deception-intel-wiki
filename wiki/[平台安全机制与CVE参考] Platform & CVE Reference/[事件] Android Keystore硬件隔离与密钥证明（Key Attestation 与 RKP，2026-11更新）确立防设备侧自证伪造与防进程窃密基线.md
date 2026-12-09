# [事件] Android Keystore硬件隔离与密钥证明（Key Attestation 与 RKP，2026-11更新）确立防设备侧自证伪造与防进程窃密基线

* **攻击类型**：高危权限诱导与设备端信任对抗基线 · 防应用进程失陷密钥导出与防失陷终端伪造硬件密钥证明（Key Attestation + RKP）
* **活跃时间与地区**：Android 4.0/4.3 引入系统架构、Android 7.0/8.0 引入并强制硬件密钥证明、Android 9 引入 StrongBox、Android 15 引入可选 RKP、Android 16 起全面强制仅支持 RKP 并于 2026-02-01 起启用新硬件证明根证书 · 全球范围（覆盖支持 Google Play 服务的 Android 生态设备）
* **涉事软件与样本**：涉及 Android 系统安全基础设施 `AndroidKeyStore` 提供者、`KeyChain` API、TEE / StrongBox KeyMint（Keymaster 4+）、远程密钥配置 RKP（Remote Key Provisioning）、Google 硬件证明根证书链与证书吊销状态列表（`https://android.googleapis.com/attestation/status`）；非单一恶意软件事件，无恶意样本 SHA-256

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用进程失陷后的密钥导出与无授权调用企图

* **行为序列与强迫交互**：
  1. 攻击者通过进程注入、恶意原生库、运行期 Hook 或利用系统内部存储读取权限，试图从高敏应用（如金融或企业认证 App）进程内存中提取长期认证私钥，以便在外部设备上离线复刻身份签名。
  2. 若应用密钥未绑定用户认证约束或未受硬件保护，即使进程仅被短暂攻陷，攻击者也可在无用户指纹/锁屏认证介入下持续滥用签名或解密能力。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方硬件安全与密钥证明规范，未披露具体施害方诱骗话术。

#### 阶段 2：失陷设备尝试伪造端侧本地自检或延伸证书链欺骗信任

* **行为序列与强迫交互**：
  1. 当操作系统本身遭到 Root 或高危恶意软件攻陷时，攻击者试图在终端本地劫持应用发起的证明验证逻辑，使本机校验误以为不可信密钥来自安全硬件。
  2. 攻击者还可能利用以下三类手段伪造硬件可信状态：在合法硬件证明证书链末端自行延伸追加伪造的叶证书及 Key Attestation 扩展；在启动版本低于 Android 7.0 的设备上利用硬编码于 AOSP 源码中的软件证明签名密钥生成伪造证书；或利用在野泄露的旧版出厂静态证明密钥签发虚假证明。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方硬件安全与密钥证明规范，未披露具体施害方诱骗话术。

#### 阶段 3：Android Keystore 进程隔离与 TEE / StrongBox 硬件强绑定阻断

* **行为序列与强迫交互**：
  1. **密钥材料永不进入应用进程**：应用调用 `AndroidKeyStore` 执行签名、验签或加解密时，明文、密文及待签消息由系统隔离进程或安全硬件执行，即使应用进程完全失陷，攻击者也无法读取或导出底层密钥字节；Android 9+（Keymaster 4+）还支持通过 `WrappedKeyEntry` 与 `PURPOSE_WRAP_KEY` 将加密 ASN.1 密钥直接导入安全硬件解密，全程不以明文形式现身主机内存。
  2. **TEE 与 StrongBox KeyMint 硬件边界**：当密钥算法、分组模式、填充与摘要受硬件支持时，密钥永久驻留于 TEE 或嵌入式安全元件（StrongBox KeyMint，配备独立 CPU、安全存储、真随机数生成器 TRNG、防篡改/防未授权侧载机制、安全时钟及重启通知引脚），其不可更改的密码学用途授权与用户认证授权（`setUserAuthenticationParameters()` 绑定 `BiometricPrompt.authenticate()`）由安全硬件直接强制执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：独立可信服务端解析首个硬件证明扩展、核验 CRL 与 RKP 状态

* **行为序列与强迫交互**：
  1. **严禁本地自检，强制回传独立可信服务端**：客户端仅通过 `KeyStore.getCertificateChain()` 提取 X.509 证书链并发送至独立可信服务端验证（禁止在终端本机完成验签判断）。
  2. **核验 Google 根证书与首个硬件扩展**：服务端校验根证书是否匹配 Google 官方硬件证明根证书（包括 2026-02-01 起启用签名的新 CA 根证书），确认 `attestationSecurityLevel` 为 `TrustedEnvironment` 或 `StrongBox`；先查找最靠近根证书的 CBOR 配置信息扩展（如有），再取**最靠近根证书的首个 Key Attestation ASN.1 扩展**（绝不盲信叶证书，防止攻击者在链尾追加伪造扩展）。
  3. **查验 CRL 吊销与 RKP 有效期**：服务端按 `X509Certificate.getSerialNumber()` 的小写去前导零十六进制字符串比对 Google CRL（`https://android.googleapis.com/attestation/status`）排查 `REVOKED` / `SUSPENDED` 状态（覆盖 `KEY_COMPROMISE`、`SOFTWARE_FLAW` 等原因）。同时，自 Android 15 引入、Android 16 全面强制的远程密钥配置（RKP）彻底淘汰预置出厂静态密钥，支持按单台设备精准吊销，且服务端必须严格校验证书有效期（注：2021 年前出厂设备中链至 `SERIALNUMBER=f92009e853b6b045` 根证书的旧出厂密钥若未列入 CRL 仍视为可信）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **硬件安全等级与认证强制核验 API**
   * API 29+ 校验密钥驻留级别：通过 `KeyInfo.getSecurityLevel()` 确认返回 `KeyProperties.SecurityLevelEnum.TRUSTED_ENVIRONMENT` 或 `KeyProperties.SecurityLevelEnum.STRONGBOX`（API 28 及以下检查 `KeyInfo.isInsideSecurityHardware()`）。
   * 硬件用户认证强制状态检查：调用 `KeyInfo.isUserAuthenticationRequirementEnforcedBySecureHardware()` 确认认证约束由安全硬件而非仅由软件系统进程执行；注：安全硬件通常不具备独立安全实时时钟，因此不负责强制执行时间有效期（Temporal validity interval）授权。
   * StrongBox 硬件支持能力探测与绑定：通过 `FEATURE_STRONGBOX_KEYSTORE` 检测可用性，并在构建时调用 `KeyGenParameterSpec.Builder.setIsStrongBoxBacked(true)`（仅支持 RSA 2048、AES 128/256、ECDSA/ECDH P-256、HMAC-SHA256 [8–64 字节]、Triple DES 及扩展长度 APDU，不支持时抛出 `StrongBoxUnavailableException`）。

2. **Keystore 非对称密钥生成与签名规范（Kotlin）**
   ```kotlin
   val kpg: KeyPairGenerator = KeyPairGenerator.getInstance(
       KeyProperties.KEY_ALGORITHM_EC,
       "AndroidKeyStore"
   )
   val parameterSpec: KeyGenParameterSpec = KeyGenParameterSpec.Builder(
       alias,
       KeyProperties.PURPOSE_SIGN or KeyProperties.PURPOSE_VERIFY
   ).run {
       setDigests(KeyProperties.DIGEST_SHA256, KeyProperties.DIGEST_SHA512)
       build()
   }
   kpg.initialize(parameterSpec)
   val kp = kpg.generateKeyPair()
   ```

3. **加密密钥安全导入结构（ASN.1 `SecureKeyWrapper`）**
   ```asn1
   KeyDescription ::= SEQUENCE {
       keyFormat INTEGER,
       authorizationList AuthorizationList
   }

   SecureKeyWrapper ::= SEQUENCE {
       wrapperFormatVersion INTEGER,
       encryptedTransportKey OCTET_STRING,
       initializationVector OCTET_STRING,
       keyDescription KeyDescription,
       secureKey OCTET_STRING,
       tag OCTET_STRING
   }
   ```

4. **Google Key Attestation CRL（`https://android.googleapis.com/attestation/status`）JSON Schema 关键约束**
   ```json
   {
     "entries": {
       "2c8cdddfd5e03bfc": {
         "status": "REVOKED",
         "expires": "2020-11-13",
         "reason": "KEY_COMPROMISE",
         "comment": "Key stored on unsecure system"
       },
       "c8966fcb2fbb0d7a": {
         "status": "SUSPENDED",
         "reason": "SOFTWARE_FLAW",
         "comment": "Bug in keystore causes this key malfunction b/555555"
       }
     }
   }
   ```
   * 服务端匹配键必须通过证书顶层 `X509Certificate.getSerialNumber()` 调用 `BigInteger.toString(16)` 转为小写十六进制并去除前导零（严禁使用主体属性中的 `SERIALNUMBER`，亦不可将全数字出厂序列号误按十进制解析）。官方推荐直接使用 Google 维护的 `attestation verification Kotlin library` 完成证书链、首扩展定位、RKP 有效期及 CRL 校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Keystore system | Security - Android Developers](https://developer.android.com/privacy-and-security/keystore)
  * [Verify hardware-backed key pairs with key attestation | Security - Android Developers](https://developer.android.com/privacy-and-security/security-key-attestation)
