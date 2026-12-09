# [事件] Android AOSP OTA升级包ZIP签名校验绕过缺陷（Quarkslab）

* **攻击类型**：高危权限诱导与系统验签边界绕过（AOSP `RecoverySystem.verifyPackage` ZIP 归档 PKCS#7 多证书逻辑缺陷致签名校验绕过）
* **活跃时间与地区**：2024 年 1 月 18 日由 Quarkslab 研究员 Jérémy Jourdois 向 Google 提交报告，2025 年 3 月 12 日 Google 定级为 Moderate，2025 年 3 月 21 日标记为 Won't Fix (Infeasible)，2025 年 4 月 8 日公开披露 · 全球 AOSP 框架及沿用 `RecoverySystem.verifyPackage` 验签的 OEM/第三方更新与资源包分发链路
* **涉事软件与样本**：受影响系统函数为 `android.os.RecoverySystem.verifyPackage` 及底层 `sun.security.pkcs.PKCS7` / `sun.security.pkcs.SignerInfo`；关联组件包括 `RecoverySystem.installPackage`、`update_engine`（`DeltaPerformer::Write`、`PayloadMetadata::ValidateMetadataSignature`、`PayloadVerifier::VerifySignature`）、`recovery`（`verify_file`）及 `GmsCore`（提取未签名的 `care_map`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造畸变多证书签名 OTA 归档包

* **行为序列与强迫交互**：
  1. 攻击者准备包含恶意修改内容（如被篡改的 APK 集合、配置文件或更新包内容）的 ZIP 归档文件，并将其签名块置于 ZIP 注释区（comment section）。
  2. 利用 `PKCS7` 结构的 ASN.1 `CertificateSet`（`SET OF`）允许包含多个无链式约束证书的特性，攻击者在签名块的证书集合中同时嵌入受信任的平台公钥证书与自己控制的签名证书（利用编码排序规则使平台证书位于 `certificates[0]`），并在无平台私钥的情况下用自有私钥为归档内容生成有效 `SignerInfo`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导调用框架层 `RecoverySystem.verifyPackage` 前置校验

* **行为序列与强迫交互**：
  1. 构造的升级包或安装包通过 OTA 客户端、OEM 自定义更新器或调用 `RecoverySystem.verifyPackage` 验证 ZIP 包完整性的第三方应用进入本地校验流程。
  2. 受害系统或应用依赖用户或更新组件对“签名 OTA ZIP 包”的默认信任，在提取与解析包内元数据前执行首次验签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用证书列表与实际签名证书错位绕过验签

* **行为序列与强迫交互**：
  1. `RecoverySystem.verifyPackage` 提取 `certificates[0]` 的公钥并与系统受信任证书集合（`DEFAULT_KEYSTORE` 或 `deviceCertsZipFile`）比对，因首个证书确为平台受信任证书而通过可信校验。
  2. 随后调用 `block.verify(signerInfo, ...)` 验证摘要与签名时，`SignerInfo.verify` 通过序列号与颁发者遍历 `CertificateSet` 查找实际签名证书，匹配到第二个攻击者证书并完成签名校验，导致整个函数返回通过。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：突破首道信任防线后的下游影响与边界

* **行为序列与强迫交互**：
  1. 若终端为常规官方 OTA 流程，后续 `recovery`（`verify_file` 仅校验首个 `SignerInfo` 且使用 `RSA_verify`/`ECDSA_verify` 对平台公钥验签）或 A/B 分区 `update_engine`（在 `ro.secure != 0` 的正式构建中强制校验 payload protobuf 签名）仍可拦截伪造固件镜像；但在 `ro.secure` 为 `0` 的非官方/调试构建中，`hash_checks_mandatory` 为假，校验失败会被忽略。
  2. 更直接的危害位于将其当作通用 ZIP 验签组件的 OEM 及第三方应用：绕过 `verifyPackage` 后，未受 `recovery`/`update_engine` 二次校验保护的 APK 捆绑包、系统配置包或扩展资源可直接被信任并落地执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`RecoverySystem.verifyPackage` 缺陷核心校验逻辑（先校首证书再全集检索签名者）**：

```java
// 1. 仅取证书集合首个元素比对受信任密钥库
X509Certificate[] certificates = block.getCertificates();
X509Certificate cert = certificates[0];
PublicKey signatureKey = cert.getPublicKey();
SignerInfo[] signerInfos = block.getSignerInfos();
SignerInfo signerInfo = signerInfos[0];

boolean verified = false;
HashSet<X509Certificate> trusted = getTrustedCerts(
    deviceCertsZipFile == null ? DEFAULT_KEYSTORE : deviceCertsZipFile);
for (X509Certificate c : trusted) {
    if (c.getPublicKey().equals(signatureKey)) {
        verified = true;
        break;
    }
}
if (!verified) {
    throw new SignatureException("signature doesn't match any trusted key");
}

// 2. block.verify 内部通过 SignerInfo.getCertificate(block) 遍历全部证书
//    并不要求签名证书与 certificates[0] 一致
SignerInfo verifyResult = block.verify(signerInfo, inputStream);
```

* **`sun.security.pkcs.PKCS7.getCertificate` 遍历匹配逻辑**：

```java
public X509Certificate getCertificate(BigInteger serial, X500Name issuerName) {
    if (certificates != null) {
        if (certIssuerNames == null)
            populateCertIssuerNames();
        for (int i = 0; i < certificates.length; i++) {
            X509Certificate cert = certificates[i];
            BigInteger thisSerial = cert.getSerialNumber();
            if (serial.equals(thisSerial) && issuerName.equals(certIssuerNames[i])) {
                return cert;
            }
        }
    }
    return null;
}
```

* **A/B 分区 `update_engine` 官方构建强制校验边界**：

```cpp
install_plan_.hash_checks_mandatory = hardware_->IsOfficialBuild();
// 若非官方构建（如 ro.secure 为 0），签名校验失败仅记录 WARNING 并置回 kSuccess
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab (2025-04-08) — A Small Bug in the Signature Verification of AOSP OTA Packages](https://blog.quarkslab.com/aosp_ota_signature_bug.html)
