# [事件] AOSP官方Metadata Encryption元数据加密规范：Android 9+引导密钥对目录结构与权限属性的底层隔离

* **攻击类型**：高危权限诱导 · 假隐私加固/假系统加密恐吓诱权（基于 Android 9+ Metadata Encryption 底层保护基线揭穿“系统目录裸奔”诱导授予全盘存储与无障碍权限话术）
* **活跃时间与地区**：Android 9 引入、Android 11+ 内部存储强制启用（AOSP 文档于 2026-12 检索核验） · 全球范围（对照在野假清理/假隐私保险箱类恶意 App 诱导路径，无单一事件发案数或涉案金额统计）
* **涉事软件与样本**：AOSP 原生元数据加密组件（`dm-default-key`、`blk-crypto`、`vold`、`/metadata` 分区、`KeyMint`/Verified Boot）；在野对照威胁形态为诱导授予 `MANAGE_EXTERNAL_STORAGE`（`ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION`）与无障碍权限的假安全清理/假隐私加密应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪安全检测渲染与“目录元数据未加密”恐吓接触

* **行为序列与强迫交互**：
  1. 根据 AOSP《Metadata encryption》规范，FBE 仅加密文件内容与文件名，而目录布局（directory layouts）、文件大小、权限位（permissions）及创建/修改时间戳等文件系统元数据并不受 FBE 自身覆盖；为此 Android 9 引入了 Metadata Encryption，在启动阶段由受 KeyMint（原 Keymaster）与 Verified Boot 保护的单一引导密钥，对未被 FBE 加密的全部内容实施块级加密（Adoptable Storage 只要开启 FBE 即始终启用元数据加密；Android 11 及以上出厂设备内部存储必须启用）。
  2. 依据旧档案梳理的诱导手法，伪装为隐私加密保险箱或深度安全清理工具的恶意应用在首次启动后，立即渲染高危红色仪表盘或伪造扫描动画，虚构系统目录元数据暴露风险以制造用户恐慌。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 旧档案记载的在野假安全清理与假加密应用通常在扫描页宣称用户的系统目录结构、文件元数据或敏感照片路径处于未加密暴露状态，以此施压用户立即开启保护。

#### 阶段 2：分步高亮卡片引导全盘文件访问与无障碍连环授权

* **行为序列与强迫交互**：
  1. 在合法 Android 系统机制中，元数据加密由内核 `dm-default-key`（Android 11+ 通过 Android 通用内核 4.14+ 的 `blk-crypto` 框架实现；Android 10 及更早由厂商自研 `dm-default-key`，且 Adoptable Storage 旧版使用 `dm-crypt`）与 `vold` 在 `userdata` 首次格式化时底层透明完成，绝不可通过 OTA 后期开关，更无需也无法由第三方用户态应用开启。
  2. 依据旧档案梳理的诱骗流程，恶意应用在恐吓界面弹出分步高亮教学卡片，引导用户点击一键底层加密按钮并跳转至系统设置，连续诱导授予全盘存储管理权限（`MANAGE_EXTERNAL_STORAGE`）以及无障碍服务（Accessibility Service）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 旧档案记载的诱骗弹窗会以启用一键底层加密或自动隐私防护为由，要求用户依次打开所有文件访问权限与无障碍自动保护开关。

#### 阶段 3：静默遍历外部存储与敏感资产外传

* **行为序列与强迫交互**：
  1. 用户受恐吓话术驱动完成 `MANAGE_EXTERNAL_STORAGE` 与无障碍权限授权后，恶意应用并不执行任何系统级元数据加密操作。
  2. 依据旧档案梳理的窃密阶段行为，恶意应用立即利用全盘读写权限静默遍历外部存储目录，扫描并筛选相册截图、文档、加密货币钱包助记词及财务账单等敏感文件，打包回传至远程服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借助无障碍权限防卸载阻断与持续变现/二次诱权

* **行为序列与强迫交互**：
  1. 依据旧档案梳理的持久化阶段行为，恶意应用依托已获得的无障碍服务权限隐藏桌面图标、监听并拦截用户进入系统应用详情或卸载设置页以阻止移除。
  2. 在持久化驻留期间，恶意应用还会周期性弹窗诱导付费订阅，或继续拉起其他高危系统权限授权页扩大控制面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **AOSP 内核配置与硬件加速降级机制**：
  * Android 11+ 内核（4.14 及以上）启用 `dm-default-key` 所需配置项：
    ```text
    CONFIG_BLK_INLINE_ENCRYPTION=y
    CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y
    CONFIG_DM_DEFAULT_KEY=y
    ```
  * 若设备不具备内联加密硬件，必须启用内核密码学 API 回退选项（`CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y`）并开启对应 CPU 加速选项。
* **独立 `/metadata` 分区、`init` 时序与 `fstab` 配置规范**：
  * 因为在元数据加密密钥就绪前无法读取 `userdata` 分区中的任何内容，必须在分区表中划出建议 16MB 的独立 `metadata` 分区（因 `f2fs` 不适用于极小分区，AOSP 建议使用 `ext4` 并附带 `formattable` 标志）用于存放保护该密钥的 KeyMint 数据块：
    ```text
    /dev/block/bootdevice/by-name/metadata              /metadata          ext4        noatime,nosuid,nodev,discard                          wait,check,formattable
    ```
  * 在 `BoardConfig-common.mk` 中配置 `BOARD_USES_METADATA_PARTITION := true` 确保 `/metadata` 挂载点存在。
  * 在 `init.hardware.rc` 中提前拉起 `vold`，且必须在 `on late-fs` 的 `mount_all` 之前执行 `wait_for_keymaster`，否则 `init` 在调用 `vdc` 挂载 `/data` 期间阻塞属性读写，而尚未就绪的 KeyMint 若需读取 `init` 属性将引发死锁：
    ```text
    # We need vold early for metadata encryption
    on early-fs
        start vold
    ```
    ```text
    on late-fs
        …
        # Wait for Keymaster
        exec_start wait_for_keymaster
        # Mount RW partitions which need run fsck
        mount_all /vendor/etc/fstab.${ro.boot.hardware.platform} --late
    ```
  * `userdata` 的 `fstab` 配置通过 `keydirectory=/metadata/vold/metadata_encryption` 开启元数据加密（默认算法 `AES-256-XTS`，无 AES 加速设备可用 `metadata_encryption=adiantum`，支持硬件封装密钥的设备可设为 `metadata_encryption=aes-256-xts:wrappedkey` 或 `:wrappedkey_v0`）：
    ```text
    /dev/block/bootdevice/by-name/userdata              /data              f2fs        noatime,nosuid,nodev,discard,inlinecrypt latemount,wait,check,fileencryption=aes-256-xts:aes-256-cts:inlinecrypt_optimized,keydirectory=/metadata/vold/metadata_encryption,quota,formattable
    ```
* **API 级别属性与 Adoptable Storage 差异**：
  * Android 11（API level 30）起 `dm-default-key` 内核接口变更，需在 `device.mk` 设置 `PRODUCT_SHIPPING_API_LEVEL := 30` 或通过 `PRODUCT_PROPERTY_OVERRIDES` 设置 `ro.crypto.dm_default_key.options_format.version=2`（Adoptable Storage 可强制设为 `ro.crypto.volume.metadata.method=dm-default-key` 与 `ro.crypto.volume.options=::v2`，算法由 `ro.crypto.volume.metadata.encryption` 指定）。
  * Android 10 及更早设备的 Adoptable Storage 采用旧版 `CONFIG_DM_CRYPT=y`（`dm-crypt`，默认 `aes-128-cbc` + ESSIV + 512 字节扇区，可通过 `ro.crypto.fde_algorithm`、`ro.crypto.fde_sector_size` 与厂商自定义 `ro.crypto.allow_encrypt_override=true` 调整），会导致文件内容被 FBE 与元数据密钥双重加密。
* **系统校验命令**：
  * `adb root` 后执行 `adb shell dmctl table userdata` 验证是否出现 `default-key, aes-xts-plain64`（Adiantum 为 `xchacha12,aes-adiantum-plain64`）映射；并通过 `atest vts_kernel_encryption_test` 或 `vts-tradefed run vts -m vts_kernel_encryption_test` 执行功能正确性校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Metadata encryption | Android Open Source Project](https://source.android.com/docs/security/features/encryption/metadata)
