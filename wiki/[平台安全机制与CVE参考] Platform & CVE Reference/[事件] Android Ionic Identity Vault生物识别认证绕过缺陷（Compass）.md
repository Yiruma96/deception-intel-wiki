# [事件] Android Ionic Identity Vault生物识别认证绕过缺陷（Compass）

* **攻击类型**：高危权限诱导与认证机制绕过 · Android KeyStore 未绑定用户认证致生物识别（指纹）校验绕过
* **活跃时间与地区**：2021-09-08（Compass Security 公开披露安全公告 CSNC-2021-001 及技术复现博客）· 全球范围（影响使用受影响版本 Ionic Identity Vault SDK 的 Android 金融及企业应用，官方已于 Identity Vault 5 修复；CVSS v3.1 基础评分为 4.1 中危）
* **涉事软件与样本**：受影响组件为 Ionic Identity Vault（`com.ionicframework.auth.IonicKeychainAuthenticatedStorage`、`com.ionicframework.auth.IonicNativeAuth`、`com.ionicframework.auth.IonicCombinedVault`、`com.ionicframework.auth.IdentityVault`、`com.bottlerocketstudios.vault.StandardSharedPreferenceVault`）；复现测试设备为运行受测演示应用 `org.example.app`（前台界面显示 `Login Demo`）的 Pixel 3；利用工具涉及 `objection` 与 `Frida`；原文未披露恶意软件 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用初始化阶段创建未绑定认证的 KeyStore 密钥

* **行为序列与强迫交互**：
  1. 集成受影响版本 Ionic Identity Vault 的 Android 应用在用户开启生物识别保护后，调用 `IonicKeychainAuthenticatedStorage.automaticallyCreateKey()` 生成用于保护敏感会话信息（如访问令牌）的 Android KeyStore 密钥。
  2. 该方法通过 `KeyGenParameterSpec.Builder` 构建密钥参数时，仅设置了分组模式、填充方式及认证有效期字段，但**未调用 `setUserAuthenticationRequired(true)`**，导致底层 Android KeyStore 密钥条目在密码学层面无需任何指纹或锁屏 PIN 认证即可被调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用前台展示生物识别验证提示界面

* **行为序列与强迫交互**：
  1. 当用户或处于本地 Root 环境下的攻击者打开受保护应用尝试访问敏感会话数据时，应用在前台弹出生物识别验证界面（`Verify it's you` / `Use PIN`），在交互表象上要求用户提供有效指纹。
  2. 该验证弹窗仅由应用层库 `IonicNativeAuth` 控制流程分支，底层硬件 KeyStore 并未参与强制密码学绑定。
* **真实诱骗原话 / 界面文案**：原文为正常应用认证缺陷分析，未披露独立施害方诱导话术；受测演示应用 `Login Demo` 前台触发系统标准生物识别提示框（`"Verify it's you"` / `"Use PIN"`）。

![阶段 2 实景（报告原图）：测试机运行 Login Demo 应用时在前台展示生物识别验证提示界面（Verify it's you / Use PIN）](../assets/report_screenshots/p1_perm/blog-compass-security-co-3c544cba03_72bf356d.png)

#### 阶段 3：取消前台验证弹窗并运行期篡改认证回调参数

* **行为序列与强迫交互**：
  1. 具备设备 Root 权限的本地攻击者通过动态插桩框架（Frida）附加至目标应用进程，对 `com.ionicframework.auth.IonicNativeAuth.onBiometricActivityResult(int, android.content.Intent)` 实施运行期 Hook。
  2. 当生物识别弹窗出现时，攻击者直接点击弹窗外部区域取消验证，此时系统原本传入回调的 `resultCode` 为 `0`（认证失败/取消）。
  3. 运行期 Hook 拦截该回调并将第一个参数 `resultCode` 强制改写为 `-1`（代表认证成功），在无需受害者交互及真实指纹的情况下欺骗应用层校验逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免指纹强制解锁 Vault 并提取明文会话凭据

* **行为序列与强迫交互**：
  1. `IonicNativeAuth.onBiometricActivityResult` 接收到被篡改的 `resultCode == -1` 后，直接进入认证成功分支并调用 `identityVault.forceUnlock()` 及 `success(this.mLastCallbackContext)`。
  2. 调用链依次经 `IonicCombinedVault.unlock()`、`StandardSharedPreferenceVault.getString()` 最终调用 `IonicKeychainAuthenticatedStorage.loadKey(Context)` 加载 KeyStore 密钥；由于该密钥未启用 `setUserAuthenticationRequired(true)`，Android KeyStore 直接放行密钥加载并完成本地凭据解密，攻击者无需受害者参与即完成静默登录与敏感令牌提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **KeyStore 密钥生成缺陷代码（`IonicKeychainAuthenticatedStorage.automaticallyCreateKey`）**
   ```java
   @TargetApi(23)
   private boolean automaticallyCreateKey() {
       synchronized ("keyLock") {
           boolean z = false;
           try {
               KeyStore.getInstance(EncryptionConstants.ANDROID_KEY_STORE).load(null);
               KeyGenerator keyGenerator = KeyGenerator.getInstance(this.mAlgorithm, EncryptionConstants.ANDROID_KEY_STORE);
               keyGenerator.init(new KeyGenParameterSpec.Builder(this.mKeyAlias, 3)
                   .setBlockModes(this.mBlockMode)
                   .setUserAuthenticationValidityDurationSeconds(this.mAuthDurationSeconds)
                   .setEncryptionPaddings(this.mPadding)
                   .build());
               this.mSecretKey = keyGenerator.generateKey();
               if (this.mSecretKey != null) {
                   z = true;
               }
               return z;
           } catch (KeyStoreException e) {
               // ...
           }
       }
   }
   ```
   * 关键缺陷：未在 `KeyGenParameterSpec.Builder` 中调用 `setUserAuthenticationRequired(true)`；此外在 Android 11（API 30）及以上版本中，`setUserAuthenticationValidityDurationSeconds` 已弃用，应改用 `setUserAuthenticationParameters(0, KeyProperties.AUTH_BIOMETRIC_STRONG)`（对应原报告建议的 `(0, 1)`）以强制单次生物识别校验（若无需设备 PIN 降级则禁止回落到设备凭据）。

2. **应用层可被 Hook 的认证结果分支（`IonicNativeAuth.onBiometricActivityResult`）**
   ```java
   private void onBiometricActivityResult(int resultCode, Intent intent) {
       IdentityVault identityVault = this.mCurrentVault;
       identityVault.doTheLifecycles = true;
       this.mLockedOutOfBiometrics = false;

       if (resultCode == -1) {
           try {
               identityVault.forceUnlock();
               success(this.mLastCallbackContext);
           } catch (VaultError e) {
               error(this.mLastCallbackContext, e);
           }
       } else if (intent != null) {
           // Authentication Failed
       }
   }
   ```

3. **运行时调用栈回溯证据（`objection` 监控输出）**
   ```text
   Called com.ionicframework.auth.IonicKeychainAuthenticatedStorage.loadKey(android.content.Context)
   Backtrace:
       com.ionicframework.auth.IonicKeychainAuthenticatedStorage.loadKey(Native Method)
       com.bottlerocketstudios.vault.StandardSharedPreferenceVault.getString(StandardSharedPreferenceVault.java:212)
       com.ionicframework.auth.IonicCombinedVault.unlock(IonicCombinedVault.java:322)
       com.ionicframework.auth.IdentityVault.forceUnlock(IdentityVault.java:265)
       com.ionicframework.auth.IonicNativeAuth.onBiometricActivityResult(IonicNativeAuth.java:482)
       com.ionicframework.auth.IonicNativeAuth.onActivityResult(IonicNativeAuth.java:472)
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Compass Security (2021-09-08) — Ionic Identity Vault Biometric Authentication Bypass](https://blog.compass-security.com/2021/09/ionic-identity-vault-biometric-authentication-bypass)
  * [Compass Security Advisory CSNC-2021-001](https://www.compass-security.com/fileadmin/Research/Advisories/2021-13_CSNC-2021-001_Ionic_Identity_Vault_Biometric_Authentication_Bypass.txt)
