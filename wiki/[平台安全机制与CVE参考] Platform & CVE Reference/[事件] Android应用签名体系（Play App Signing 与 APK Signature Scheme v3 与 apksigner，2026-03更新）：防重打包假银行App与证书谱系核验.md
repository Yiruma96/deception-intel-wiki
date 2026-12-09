# [事件] Android应用签名体系（Play App Signing 与 APK Signature Scheme v3 与 apksigner，2026-03更新）：防重打包假银行App与证书谱系核验

* **攻击类型**：Android 应用签名私钥窃取、重打包恶意替换与签名证书谱系校验（Play App Signing / APK Signature Scheme v2/v3/v3.1/v4）
* **活跃时间与地区**：2026 年 3 月文档规范更新（Play App Signing 自 2021 年 8 月起对 Google Play 新建应用强制要求；密钥有效期须晚于 2033 年 10 月 22 日） · 全球
* **涉事软件与样本**：Android 签名与验证基础设施（`Play App Signing`、`apksigner`、`zipalign`、`keytool`、`PEPK` 工具）；核心文件与机制：`Java Keystore`（`.jks` / `.keystore`）、`PKCS #8 DER` 私钥、X.509 `.der`/`.pem` 证书、调试密钥库 `$HOME/.android/debug.keystore`、`keystore.properties`、`build.gradle`、`signingReport`、v4 签名分离文件 `.apk.idsig`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用签名密钥托管与开发者构建凭据暴露风险
* **行为序列与强迫交互**：
  1. Android 系统要求所有 APK 在安装或更新前必须经过数字证书签名。未启用 Play App Signing 的传统自管签名应用（仅限 2021 年 8 月前创建的应用）若将私钥长期留存本地，一旦丢失无法继续更新原应用，且面临被第三方窃取的永久风险。
  2. 在工程配置环节，若开发者直接通过 Android Studio 配置 `signingConfigs`，密钥库路径、密钥别名与密码（`storePassword`、`keyPassword`、`keyAlias`、`storeFile`）会以明文形式写入模块的 `build.gradle` 文件；一旦代码提交至共享仓库或开源，签名凭据即暴露给外部攻击者。
  3. 规范做法是将应用签名密钥（App signing key）交由 Google Play 基础设施（Google Key Management Service）生成或通过 PEPK 加密上传托管——一经配置，开发者无法再次导出或取回该私钥——同时单独使用可重置的上传密钥（Upload key）签署待上传的 AAB/APK。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：第三方窃取签名私钥或伪造自签包进行恶意分发
* **行为序列与强迫交互**：
  1. **私钥泄露场景**：如 Android 官方安全警示所述，若第三方在开发者不知情或未经授权的情况下获取了应用签名私钥，攻击者即可使用同一开发者身份重新签名并分发恶意篡改的应用版本。
  2. **未获私钥的重打包场景**：在无法导出 Google Play 托管的应用签名私钥时，攻击者对正版 APK 进行解包篡改后，只能使用自建 Keystore 或命令行 `apksigner sign`（`--ks` 或 `--key`/`--cert`）以另一张未知证书重新签名，或企图在签名后修改包体内容。
  3. 若重打包者使用 Android Studio 自动生成的调试证书（`$HOME/.android/debug.keystore`，默认 30 年有效期且设计上不安全）签名，Google Play 等正规应用商店会直接拒绝上架。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端侧安装升级校验、签名冲突与同签权限滥用边界
* **行为序列与强迫交互**：
  1. **覆盖升级与恶意替换校验**：设备系统在安装应用更新时，会比对新包与已安装旧包的签名证书。只有当窃密者盗取到原应用签名私钥（或原开发者身份被冒用）时，恶意包才能在不改变包名的前提下直接覆盖替换用户设备上的正版应用并破坏其完整性。
  2. 若攻击者仅持有自签证书而非官方应用签名私钥，系统在覆盖安装同名包时会因证书不匹配而阻断升级——迫使攻击者必须更改包名作为全新应用诱导安装。
  3. **同进程与签名权限（Signature-based Permissions）连带风险**：Android 允许同一证书签名的多个 APK 运行在同一进程中，并通过基于签名的权限检查共享代码与敏感数据；一旦应用签名私钥失守，攻击者签发的恶意应用不仅能冒充原开发者身份，还能借同签权限体系直接攻击同一签名域内的其他应用或窃取其数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全包完整性验签、证书指纹核验与签名密钥轮换
* **行为序列与强迫交互**：
  1. **全包完整性不可篡改性**：使用 `apksigner` 签署后的 APK 若发生任何后续字节改动（包括未前置执行 `zipalign` 的后续对齐操作），其数字签名将立即失效并在安装或 `apksigner verify` 核验时报错。
  2. **证书指纹核验（MD5 / SHA-1 / SHA-256）**：Play Console 的 `Release > Setup > App signing` 页面提供应用签名证书与上传证书的 MD5、SHA-1 与 SHA-256 指纹及原始 `.der` 证书，供 API 服务方与安全校验端对照包名实施唯一身份绑定校验。
  3. **密钥轮换与谱系追踪（APK Signature Scheme v3 / v3.1）**：当现有签名密钥疑遭泄露或需升级更强密码学算法时，开发者可通过 Play Console 执行密钥升级（Android 13 及以上设备使用新密钥签名安装与更新，低版本仍兼容旧密钥），或使用 `apksigner rotate` 生成包含新旧证书信任链的签名证书谱系（`signing certificate lineage`），在 Android 13+（v3.1）或指定 `--rotation-min-sdk-version 28`（Android 9+）上安全迁移签名身份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **生成上传证书与签名验证命令（`keytool` 与 `apksigner`）**：
```bash
# 从上传密钥库导出 X.509 公钥证书
$ keytool -export -rfc \
  -keystore your-upload-keystore.jks \
  -alias upload-alias \
  -file output_upload_certificate.pem

# 使用 KeyStore 或独立 PKCS#8 私钥与 X.509 证书签名 APK
$ apksigner sign --ks release.jks app.apk
$ apksigner sign --key release.pk8 --cert release.x509.pem app.apk

# 校验 APK 在全支持平台及指定最低 API 级别（如 API 15）上的签名有效性并打印证书
$ apksigner verify --print-certs --min-sdk-version 15 app.apk
```

* **APK Signature Scheme v3 / v3.1 签名证书谱系轮换指令**：
```bash
# 生成初始签名证书谱系文件（lineage）
$ apksigner rotate --out /path/to/new/file \
  --old-signer --ks release.jks \
  --new-signer --ks release2.jks

# 使用轮换密钥与谱系文件签署 APK（Android 13+ 默认使用 v3.1；若兼容 Android 9+ 需显式指定 API 28）
$ apksigner sign --ks release.jks --next-signer --ks release2.jks \
  --lineage /path/to/signing/history/lineage \
  --rotation-min-sdk-version 28 app.apk
```

* **防明文凭据泄露的 Gradle 外置加载配置（`keystore.properties` + Kotlin DSL）**：
```kotlin
val keystorePropertiesFile = rootProject.file("keystore.properties")
val keystoreProperties = Properties()
keystoreProperties.load(FileInputStream(keystorePropertiesFile))

android {
    signingConfigs {
        create("config") {
            keyAlias = keystoreProperties["keyAlias"] as String
            keyPassword = keystoreProperties["keyPassword"] as String
            storeFile = file(keystoreProperties["storeFile"] as String)
            storePassword = keystoreProperties["storePassword"] as String
        }
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sign your app | Android Studio - Android Developers](https://developer.android.com/studio/publish/app-signing)
  * [apksigner | Android Studio - Android Developers](https://developer.android.com/tools/apksigner)
