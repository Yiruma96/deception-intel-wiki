# [事件] AOSP官方File-Based Encryption（FBE）与Direct Boot机制：锁屏前BFU状态与无障碍服务加密感知边界

* **攻击类型**：高危权限诱导 · Android Direct Boot 加密感知边界滥用（无障碍服务 `directBootAware` 锁屏前驻留与假系统解密凭证诱骗）
* **活跃时间与地区**：Android 7.0 引入、Android 10+ 强制启用（AOSP 文档于 2026-12 检索核验） · 全球范围（无特定单一案件发案数或涉案金额披露，属 AOSP 原生存储加密与启动生命周期安全基线）
* **涉事软件与样本**：AOSP 原生加密组件与系统基线包（`system/vold`、`packages/apps/Dialer`、`packages/apps/DeskClock`、`packages/inputmethods/LatinIME`、`packages/apps/Settings`、`frameworks/base/packages/SystemUI`）；在野对照威胁形态为滥用 `android:directBootAware="true"` 与 `BIND_ACCESSIBILITY_SERVICE` 的恶意无障碍远控木马/假安全工具

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：机制基线与权限诱导植入（DE/CE 双域隔离与 `directBootAware` 声明）

* **行为序列与强迫交互**：
  1. 根据 AOSP《File-based encryption》规范，Android 7.0 及以上支持基于文件的加密（FBE），允许不同文件使用可独立解锁的密钥加密；所有出厂搭载 Android 10 及以上的设备均强制启用 FBE（Android 7.0–8.1 中 FBE 与 Adoptable Storage 不兼容，Android 9 及以上起兼容）。
  2. FBE 为设备上的每位用户划分两类隔离存储空间：凭据加密存储（Credential Encrypted, CE）作为默认存储位置，仅在用户首次解锁设备后可用；设备加密存储（Device Encrypted, DE）在 Direct Boot（直接启动）模式与解锁后均可用，专用于闹钟、电话/紧急拨号、输入法与无障碍功能等加密感知组件在首次解锁前（Before First Unlock, BFU）运行。
  3. 依据旧档案梳理的在野权限诱导模式，恶意无障碍工具或伪装安全清理应用在 `AndroidManifest.xml` 中同时声明无障碍服务与 `android:directBootAware="true"`，并在首次安装后以系统加密保护或锁屏防盗为由诱导用户前往系统设置开启无障碍服务权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 旧档案记载的在野诱骗模式中，恶意无障碍或假安全工具常以保障系统加密与锁屏防盗为名，诱导用户授予无障碍服务权限。

#### 阶段 2：设备重启进入 BFU 锁屏态后的 DE 上下文抢先驻留

* **行为序列与强迫交互**：
  1. 设备重启后，FBE 结合 Direct Boot 使设备直接启动至锁屏界面（不同于旧版全盘加密 FDE 在输入启动密码前几乎阻断全部基础功能）；此时 `vold` 仅解锁受 KeyMint/Keymaster（1.0 及以上，不支持 0.3）与 TEE、硬件信任根及 Verified Boot 保护的 System DE 与 User DE 密钥，而内部存储的用户 CE 密钥处于锁定状态（在 `userdebug`/`eng` 构建中执行 `ls /data/user/0` 或 Headless System User Mode 下的 `/data/user/10` 时，文件名均显示为 Base64 编码的密文形态）。
  2. 多用户及工作资料（Work Profile）同样各自拥有独立的 DE 与 CE 密钥；即使用户 0 解锁并触发 `ACTION_USER_UNLOCKED`，或拥有 `INTERACT_ACROSS_USERS` / `INTERACT_ACROSS_USERS_FULL` 权限，应用也只能访问已解锁用户的 CE 目录，工作资料仍需通过工作挑战（work challenge）独立解锁后才能由 TEE 内 KeyMint 提供对应密钥。
  3. 依据旧档案梳理的对抗行为链，声明了 `android:directBootAware="true"` 的恶意无障碍服务在接收 `ACTION_LOCKED_BOOT_COMPLETED` 后即可在 DE 上下文中苏醒运行，绕开普通第三方应用的首次解锁后（AFU）启动限制，在 BFU 锁屏期持续监听锁屏状态与前台窗口变更。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：锁屏解锁窗口期叠加假解密浮层诱骗输入 LSKF

* **行为序列与强迫交互**：
  1. 在 AOSP 原生架构下，内部存储的 CE 密钥受到 Lock Screen Knowledge Factor（LSKF，即 PIN、图案或密码）、企业设备/工作资料专用的安全密码重置令牌（passcode reset token）或 Resume-on-Reboot 双端密钥保护；`system_server` 中的 `LockSettingsService` 将 LSKF 经 `scrypt`（目标耗时约 25 ms、内存约 2 MiB）拉伸后，通过 Secure Element/TEE 中的 Weaver HAL 或 Gatekeeper HAL 实施硬件限流，再用于解密用户的不可变高熵随机密钥 `synthetic password`，进而由 `vold` 解密 CE 密钥。
  2. 依据旧档案梳理的诱导手法，当受害者点亮屏幕准备输入锁屏凭证时，驻留于 BFU 阶段的恶意无障碍应用借口系统加密升级或需要验证锁屏密码以完成系统解密，在屏幕前端叠加仿系统加密进度条或凭证校验浮层，催促用户输入 PIN 或图案完成首次解锁并同步截获明文锁屏凭证。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 旧档案记载的在野诱骗模式中，恶意浮层会以需验证锁屏密码以完成系统解密或系统加密升级校验为名，催促用户输入锁屏 PIN 或绘制解锁图案。

#### 阶段 4：AFU 状态下 CE 存储解密后的静默凭据读取与劫持

* **行为序列与强迫交互**：
  1. 用户在锁屏界面输入正确 LSKF 并完成首次验证后，系统进入 AFU（After First Unlock）状态并广播用户解锁事件，`/data/data`（`/data/user/0` 别名）、`/data/user/${user_id}`、`/data/media/${user_id}`、`/data/misc_ce/${user_id}`、`/data/system_ce/${user_id}` 及 `/data/vendor_ce/${user_id}` 等 CE 目录随 `synthetic password` 解开而解密。
  2. 依据旧档案梳理的收割流程，恶意无障碍服务在检测到设备进入 AFU 状态且 CE 存储恢复可读后，立即启动预设的自动化点击与界面读取操作，读取金融、社交或钱包应用在 CE 目录中解封的会话状态，并利用已窃取的 LSKF 与无障碍控屏能力实施隐蔽资金转移或账户接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **AOSP Direct Boot 与存储上下文切换清单/API 规范**：
  * 应用与系统组件通过清单属性声明加密感知能力；其中 `defaultToDeviceProtectedStorage` 仅限系统应用使用（将默认存储路径重定向至 DE，敏感数据仍须显式切换回 CE），`directBootAware` 则对所有应用开放：
    ```xml
    <application
        android:directBootAware="true"
        android:defaultToDeviceProtectedStorage="true">
    ```
  * 系统应用可通过 `Context.createCredentialProtectedStorageContext()` 与 `Context.isCredentialProtectedStorage()` 显式管理由 CE 存储支撑的上下文；AOSP 源码树中可通过 `mangrep directBootAware` 检索受控的加密感知系统服务（如 `Dialer`、`DeskClock`、`LatinIME`、`Settings`、`SystemUI`）。
* **AOSP 内核 `fscrypt` 与 `fstab` 挂载参数基线**：
  * Linux 5.1+ 内核启用 `CONFIG_FS_ENCRYPTION=y`（旧内核对应 `CONFIG_EXT4_ENCRYPTION=y` 或 `CONFIG_F2FS_FS_ENCRYPTION=y`），内联加密硬件使用 `CONFIG_BLK_INLINE_ENCRYPTION=y`、`CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y` 及存储控制器选项（UFS 为 `CONFIG_SCSI_UFS_CRYPTO=y`，eMMC 为 `CONFIG_MMC_CRYPTO=y`），ARM64 平台可启用 `CONFIG_CRYPTO_AES_ARM64_CE_BLK=y` 与 `CONFIG_CRYPTO_SHA2_ARM64_CE=y`。
  * `userdata` 在 `fstab` 中的推荐配置格式（Android 11+ 默认采用 `v2` 加密策略与 `HKDF-SHA512` 密钥派生，Android 14+ 对带硬件加速设备推荐使用 `aes-256-hctr2` 文件名加密，Android 15 引入 `dusize_4k` 支持大页设备上的 4096 字节数据单元粒度，且支持 `wrappedkey`/`wrappedkey_v0` 硬件封装密钥）：
    ```text
    /dev/block/by-name/userdata /data f2fs nodev,noatime,nosuid,errors=panic,inlinecrypt wait,fileencryption=aes-256-xts:aes-256-cts:inlinecrypt_optimized
    ```
  * 校验属性与测试工具：系统属性 `ro.crypto.state` 应为 `encrypted`、`ro.crypto.type` 应为 `file`；CTS 测试套件包含 `DirectBootHostTest` 与 `EncryptionTest`，VTS 测试命令为 `atest vts_kernel_encryption_test`（或 `vts-tradefed run vts -m vts_kernel_encryption_test`）；例外未加密目录配置在 Android 11+ 由 `init` 脚本 `mkdir` 的 `encryption=<action>` 控制（Android 10 位于 `/system/extras/libfscrypt/fscrypt_init_extensions.cpp`，Android 9 及更早位于 `/system/extras/ext4_utils/ext4_crypt_init_extensions.cpp`）。
* **FBE 存储分级与密钥落盘路径映射**：
  * **System DE**（`/data/app`、`/data/misc`、`/data/system`、`/data/vendor`、`/data/apex/decompressed`、`/data/apex/ota_reserved` 等）：密钥存放于 `/data/unencrypted`（由 Metadata Encryption 或硬件绑定 Keystore AES-256-GCM 密钥保护）。
  * **Per-boot**（`/data/per_boot`）：仅存在于当次启动周期的临时系统文件，不落盘存储密钥。
  * **User CE (internal)**（`/data/data`、`/data/user/${user_id}`、`/data/media/${user_id}`、`/data/misc_ce/${user_id}`、`/data/system_ce/${user_id}`、`/data/vendor_ce/${user_id}`）：密钥存放于 `/data/misc/vold/user_keys/ce/${user_id}`，由 `synthetic password` 派生 AES-256-GCM 密钥加密，并受 `Weaver HAL` 或 `Gatekeeper` + `Keystore`（配合 `secdiscardable` 16384 字节随机数的 SHA-512 绑定 `Tag::APPLICATION_ID` 及回滚保护）双重加密约束。
  * **User DE (internal)**（`/data/misc_de/${user_id}`、`/data/system_de/${user_id}`、`/data/user_de/${user_id}`、`/data/vendor_de/${user_id}`）：密钥存放于 `/data/misc/vold/user_keys/de/${user_id}`，受不离开 TEE 的 Keystore AES-256-GCM 密钥与 Verified Boot 保护。
  * **Adoptable Storage（CE/DE）**：密钥分别存放在 `/data/misc_ce/${user_id}/vold/volume_keys/${volume_uuid}` 与 `/data/misc_de/${user_id}/vold/volume_keys/${volume_uuid}`，格式可通过 `ro.crypto.volume.options` 与 `ro.crypto.volume.metadata.encryption`（Android 11+）或 `ro.crypto.volume.contents_mode` / `ro.crypto.volume.filenames_mode`（Android 10-）配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [File-based encryption | Android Open Source Project](https://source.android.com/docs/security/features/encryption/file-based)
