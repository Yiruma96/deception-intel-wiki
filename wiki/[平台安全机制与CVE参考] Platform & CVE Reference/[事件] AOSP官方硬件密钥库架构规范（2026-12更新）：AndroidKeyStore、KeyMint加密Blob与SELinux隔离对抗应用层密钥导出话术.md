# [事件] AOSP官方硬件密钥库架构规范（2026-12更新）：AndroidKeyStore、KeyMint加密Blob与SELinux隔离对抗应用层密钥导出话术

* **攻击类型**：高危权限诱导 / 硬件级密钥隔离架构与伪造“密钥修复/证书备份”诱权边界（AOSP 官方安全规范）
* **活跃时间与地区**：2026-12（涵盖 Android 5 及以下至 Android 13 的 Keymaster/KeyMint 演进；页面标注 2026 年 Q2/Q4 trunk stable AOSP 源码发布节奏，抓取时间 2026-12-08） · 全球 · 适用于搭载 TEE（如 ARM TrustZone）及 StrongBox 安全硬件的全系 Android 生态设备
* **涉事软件与样本**：本篇源自 AOSP 官方技术规范文档，未涉及特定在野恶意软件样本、包名或签名哈希；涉及的系统核心组件与策略文件包括：`AndroidKeyStore`（Java 密码学架构 JCA 扩展，含 `KeyGenParameterSpec`）、`keystore` / `keystore2`（Android 12 起由 Rust 重写的系统守护进程）、`IKeyMintDevice` AIDL 服务与 `KeyMint` TA（原 `Keymaster`）、`LockSettingsService`、`Gatekeeper` TA、`Fingerprint` TA、`vold`、`wpa_supplicant`、`KeyPermission.aidl` 及 `keystore2_key_contexts` SELinux 策略配置。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：硬件隔离边界建立——私钥永不离开 TEE 且应用层无法访问明文 Keyblob

* **行为序列与强迫交互**：
  1. 当合法应用（如金融或身份认证 App）通过 `AndroidKeyStore`（应用进程内的框架 API，基于 `KeyGenParameterSpec` 扩展标准 JCA）生成或使用密钥时，请求经 Binder IPC 转发至系统 `keystore` 守护进程（Android 12 起重写为 Rust 实现的 `keystore2`），再由实现 `IKeyMintDevice` AIDL 接口的 `KeyMint` HAL 服务将敏感密码学操作委托给运行在安全环境（通常为 ARM SoC TrustZone）内的 `KeyMint` 可信应用（TA）。
  2. 所有原始私钥材料仅在 `KeyMint` TA 内部生成、访问并验证访问控制条件；HAL 服务在用户空间与内核空间均不执行敏感操作。
  3. 持久化存储时，`KeyMint` 将密钥封装为加密的 `keyblob` 交由 `keystore` 守护进程保管——即便 `keystore` 守护进程本身也只能存储或传递 `keyblob`，而无法解密、读取或泄露其中包含的明文私钥。
  4. 对于认证绑定密钥（authentication-bound keys），`LockSettingsService` 必须先从 `Gatekeeper` TA 或 `Fingerprint` TA 获取硬件认证令牌并提交至 `keystore` 守护进程，经 `KeyMint` TA 核验有效后方允许密钥参与运算。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体诱骗话术。

#### 阶段 2：域与 SELinux 强制隔离——跨应用及系统命名空间权限物理阻断

* **行为序列与强迫交互**：
  1. `keystore` 通过密钥描述符（key descriptor）中的域（domain）与域内标识符强制限制密钥访问权限，普通应用创建密钥时基于字符串别名映射至 `APP` 域，并强制绑定调用方 UID 进行消歧，使恶意 App 无法访问其他应用名下的硬件密钥。
  2. 即便内部加载后返回唯一数字密钥 ID（`KEY_ID` 域），或应用显式通过 `GRANT` 域向特定 UID 授权使用某密钥，访问控制仍持续生效——第三方恶意应用即使嗅探到对应的 `KEY_ID` 或 `GRANT` 标识符，在非授权 UID 上下文中也绝对无法调用该密钥。
  3. 供系统组件使用的 `BLOB` 域（如在 `/data` 分区挂载前由 `vold` 自行保存 `keyblob`）与 `SELINUX` 域（`Domain::SELINUX`，通过 `keystore2_key_context` 将数字 ID 映射至 SELinux 标签）根本不对第三方应用开放。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体诱骗话术。

#### 阶段 3：伪技术恐吓与高危权限诱导对抗面——常规权限无法“备份或修复”硬件密钥库

* **行为序列与强迫交互**：
  1. 基于上述硬件与 SELinux 隔离设计，任何第三方应用在未获得特定 UID `GRANT` 授权且未拥有对应系统级 SELinux 策略许可（如 `add_auth`、`clear_ns`、`list`、`lock`、`unlock`、`reset` 等）的情况下，均不可能“读取、导出、备份或修复”系统或银行 App 的 `KeyMint` 密钥。
  2. 因此，在诱骗攻击面分析中，若第三方弹窗或伪装安全工具以“检测/修复系统硬件密钥库”“备份加密密钥/数字证书”为名，引导用户跳转开启无障碍服务、全盘文件访问等高危权限，其技术前提在 AOSP 架构上完全不成立——该类交互实质是借伪底层技术恐吓掩盖后续对应用层可读资产（如相册截图、文档、界面内容）的窃取意图。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露具体在野施害方话术。

#### 阶段 4：版本绑定与历史演进防护——阻断系统降级与凭证回滚利用

* **行为序列与强迫交互**：
  1. 自 Android 7.0（Keymaster 2）起引入的版本绑定（Version binding）机制将密钥与操作系统版本及安全补丁级别绑定（Android 9 起 `boot.img` 与 `system.img` 分别独立绑定版本号）；设备升级后密钥同步棘轮式向前升级并作废旧版本，攻击者即使发现旧版系统或 TEE 漏洞也无法将设备降级以重新利用高版本生成的密钥。
  2. Android 10（Keymaster 4.1）增加“仅在设备解锁时可用密钥”“早期启动阶段专用密钥”以及 StrongBox 设备唯一证明；Android 12 引入 `KeyMint` HAL 与 Rust 编写的 `keystore2`，新增 ECDH 密钥协商与限次使用密钥；Android 13（KeyMint v2）进一步加入 Curve25519 签名与密钥协商支持。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Keystore 五大访问控制域（`Domain`）**：
  * `APP`：标准 JCA 字符串别名 + 调用方 UID 隔离，第三方应用默认归属此域。
  * `KEY_ID`：框架层加载密钥后获得的唯一数字 ID，仍受调用方权限校验约束。
  * `GRANT`：应用按目标 UID 授予使用权后返回的唯一授权标识，其他进程即便获知该 ID 亦无法调用。
  * `BLOB`：仅限系统组件（如 `/data` 挂载前的 `vold`）使用，密钥描述符直接携带加密 `keyblob`，不对普通 App 开放。
  * `SELINUX`（`Domain::SELINUX`）：系统组件共享密钥域，数字标识符按分区严格分段并映射至 SELinux 标签。
* **`keystore2_key_context` SELinux 标签映射与策略配置示例（AOSP 原文片段）**：

```text
# wifi_key is a keystore2_key namespace intended to be used by wpa supplicant and
# Settings to share Keystore keys.
102            u:object_r:wifi_key:s0
```

```te
allow hal_wifi_supplicant wifi_key : keystore2_key { get, use };
```

* **`Domain::SELINUX` 分区 ID 范围与系统保留命名空间**：
  * 分区范围划分：System（`0 ... 9,999`，配置文件 `/system/etc/selinux/keystore2_key_contexts`、`/plat_keystore2_key_contexts`）、Extended System（`10,000 ... 19,999`，`/system_ext/etc/selinux/system_ext_keystore2_key_contexts` 等）、Product（`20,000 ... 29,999`）、Vendor（`30,000 ... 39,999`）。
  * System 分区已定义命名空间：`0`（`su_key`，仅限 userdebug/eng 测试）、`1`（`shell_key`）、`100`（`vold_key`）、`101`（`odsign_key`）、`102`（`wifi_key`，`AID_WIFI(1010)`）、`103`（`locksettings_key`）、`120`（`resume_on_reboot_key`，`AID_SYSTEM(1000)`）。
* **系统级 SELinux 维护权限（对照普通应用不可触达边界）**：
  * `add_auth`（仅限 `Gatekeeper`、`BiometricManager` 等认证提供方添加认证令牌）、`clear_ns`（应用卸载时清理命名空间）、`list`（枚举其他属主或认证绑定密钥）、`get_info`（枚举自身命名空间）、`lock` / `unlock`（锁屏驱逐与解锁恢复超级密钥）、`reset`（恢复出厂重置 Keystore）。单密钥操作权限定义于 `KeyPermission.aidl`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hardware-backed Keystore | Security - Android Open Source Project](https://source.android.com/docs/security/features/keystore)
