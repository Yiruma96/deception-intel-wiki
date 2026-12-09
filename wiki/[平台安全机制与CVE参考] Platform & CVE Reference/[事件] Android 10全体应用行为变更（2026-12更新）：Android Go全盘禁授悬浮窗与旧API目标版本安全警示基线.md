# [事件] Android 10全体应用行为变更（2026-12更新）：Android Go全盘禁授悬浮窗与旧API目标版本安全警示基线

* **攻击类型**：高危权限诱导与权限模型规避（`SYSTEM_ALERT_WINDOW` 悬浮窗覆盖层攻击、低 `targetSdkVersion` 遗留目标版本降级规避及 NDK 内存探测对抗）
* **活跃时间与地区**：2026 年 12 月 1 日更新（对应 Android 10 / API Level 29 平台行为基线）· 全球（重点波及搭载 Android Go 入门级设备的新兴市场及多渠道侧载分发环境）
* **涉事软件与样本**：平台机制与防御基线文档（未指向单一恶意样本包名或家族）；涉及关键系统接口与权限包括 `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`Settings.canDrawOverlays()`、`mprotect()`、`ptrace`、`KeyChain.choosePrivateKeyAlias()`、`WifiAwareNetworkSpecifier`、`UsageStats`；受限组件路径涉及 `/system/lib/libc.so` -> `/apex/com.android.runtime/lib/bionic/libc.so` 等 Bionic 运行时符号链接及 `/data/tombstones/` 崩溃转储文件。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低端机型投递与旧目标 API 版本兼容伪装

* **行为序列与强迫交互**：
  1. 面向低内存入门机型（Android Go 版本）或绕过应用商店分发渠道的恶意应用，往往采用两类规避策略投递：其一是在应用清单中声明常规覆盖层能力以准备后续银行或支付界面劫持；其二是刻意将 `targetSdkVersion` 锁定在 Android 5.1（API Level 22）或更低版本，试图沿用早期安装时即自动授予敏感权限的旧模型。
  2. Android Developers《Behavior changes: all apps (Android 10)》明确指出，该页面所列行为变更对运行在 Android 10 上的**全体应用**生效，无论应用自身的 `targetSdkVersion` 为何值（若应用 `targetSdkVersion` 设为 29 及以上，还须额外遵守面向 API 29 的专项行为变更）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导申请悬浮窗权限触发 Android Go 系统级自动拒绝

* **行为序列与强迫交互**：
  1. 当运行在 Android 10（Go edition）设备上的应用尝试申请悬浮窗权限并发送携带 `ACTION_MANAGE_OVERLAY_PERMISSION` 动作的 Intent 时，由于绘制悬浮覆盖窗口会消耗过多内存、严重损害低内存设备性能，系统会**自动拒绝**该请求。
  2. 系统不会提供开启开关，而是将用户引导至系统“设置”界面，并在该页面向用户明确说明该权限因会拖慢设备运行而不被允许（the permission isn't allowed because it slows the device）。
  3. 应用在 Android 10（Go edition）设备上调用 `Settings.canDrawOverlays()` 时，返回值恒为 `false`。
  4. 例外边界：若应用在设备升级至 Android 10 之前已在 Android 9 或更低版本的 Go 设备上获得了 `SYSTEM_ALERT_WINDOW` 权限，升级后该权限仍可保留；但升级前未获该权限的应用，在设备升级后无法再被授予。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：低目标 API 版本应用首次启动触发系统安全警告与权限复核

* **行为序列与强迫交互**：
  1. 对于针对 Android 5.1（API Level 22）或更低版本构建的旧版应用或降级打包样本，当用户在 Android 10 及更高版本设备上**首次运行**该应用时，系统会强制弹出兼容性与权限安全警告。
  2. 若该应用需要授予权限，系统会在允许应用首次正式运行之前，为用户提供调整和收回应用权限的操作入口，压缩恶意应用借低 `targetSdkVersion` 静默获取高危权限的空间。
  3. 配合 Google Play 的目标 API 级别强制要求，用户仅在运行长期未更新的遗留应用时才会看到该警告；针对通过第三方应用商店分发的应用，类似的目标 API 级别要求亦自 2019 年起逐步生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统底层加固、边界交互收紧与攻击面转移

* **行为序列与强迫交互**：
  1. 在悬浮窗权限于 Android 10（Go edition）被系统彻底封堵后，依赖覆盖层窗口实施界面钓鱼的木马被迫放弃 `SYSTEM_ALERT_WINDOW` 路线，转而尝试利用全屏交互界面、无障碍服务或绕过系统边缘手势导航等方式维持前后台控制。
  2. Android 10 同时对全部应用落地手势导航兼容（边缘侧滑默认由系统解释为返回操作，除非应用针对屏幕局部区域显式覆写）及 NDK 底层安全硬化（包括可执行代码段仅执行不可读映射、Bionic 动态库路径迁移至 `/apex/`、禁止共享对象包含文本重定位），并同步强制 TLS 1.3 默认启用、拒绝信任 SHA-1 证书及移除多组 SHA-2 CBC 密码套件，压缩原生层注入探测与弱加密通信空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

基于 Android Developers 官方文档《Behavior changes: all apps (Android 10)》披露的平台限制接口、系统异常特征与相关机制：

* **悬浮窗判定与授权阻断机制**：
  * 授权请求 Intent：`ACTION_MANAGE_OVERLAY_PERMISSION`（在 Android 10 Go 设备上被系统自动拒绝，跳转设置提示权限不被允许）。
  * 运行时能力检测：`Settings.canDrawOverlays()`（在 Android 10 Go 设备上恒返回 `false`，仅升级前已获 `SYSTEM_ALERT_WINDOW` 的存量应用除外）。
* **NDK 与反篡改检查对抗特征**：
  * **Bionic 符号链接路径变更**：`/system/lib/libc.so`、`/system/lib/libm.so`、`/system/lib/libdl.so` 与 `/system/bin/linker`（含 `lib64/` 变体）均变为指向 `/apex/com.android.runtime/lib/bionic/...` 与 `/apex/com.android.runtime/bin/linker` 的符号链接；通过读取 `/proc/self/maps` 进行反篡改校验的应用需将 `/apex/` 纳入合法路径白名单。
  * **只执行内存（Execute-Only Memory）异常信号**：系统二进制与库的可执行段映射为只执行（不可读）内存以防御代码复用攻击；任何读取操作会触发 `SIGSEGV`，在 `/data/tombstones/` 生成包含如下中止信息的转储记录：
    ```text
    Cause: execute-only (no-read) memory access error; likely due to data in .text.
    ```
  * 如需进行合法内存检查，须先调用 `mprotect()` 临时标记为可读+可执行并在事后恢复为只执行（`ptrace` 调用不受此限制）。
* **TLS / 密码学与网络行为硬化**：
  * 默认启用 TLS 1.3，调用 `setEnabledCipherSuites()` 无法关闭 TLS 1.3 套件；可通过 `SSLContext.getInstance("TLSv1.2")` 或 `setEnabledProtocols()` 按连接配置。
  * 移除的 SHA-2 CBC 密码套件包括：`TLS_RSA_WITH_AES_128_CBC_SHA256`、`TLS_RSA_WITH_AES_256_CBC_SHA256`、`TLS_ECDHE_ECDSA_WITH_AES_128_CBC_SHA256`、`TLS_ECDHE_ECDSA_WITH_AES_256_CBC_SHA384`、`TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256`、`TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384`。
  * 向 `setSSLSocketFactory()` 传入 `null` 将抛出 `IllegalArgumentException`；使用 SHA-1 签名的 TLS 证书与含尾部点号（trailing dots）的 SNI 主机名均不被信任或视为无效；`KeyChain.choosePrivateKeyAlias()` 严格遵循服务端签发者与密钥规格参数并在 Android 10+ 上允许无锁屏状态下导入密钥/CA 证书至 `KeyChain`。
* **Wi-Fi Direct / Wi-Fi Aware 与运行状态变更**：
  * `WIFI_P2P_CONNECTION_CHANGED_ACTION` 与 `WIFI_P2P_THIS_DEVICE_CHANGED_ACTION` 不再为粘性广播（non-sticky）。
  * Wi-Fi Aware 通过 `WifiAwareNetworkSpecifier.Builder`（`setPskPassphrase`、`setPort`）与 `ConnectivityManager.NetworkCallback`（读取 `WifiAwareNetworkInfo` 中的 `peerIpv6Addr` 与 `port`）建立 TCP/UDP 通道。
  * 处于暂停（suspended）状态的应用在 Android 10 中无法播放音频；`UsageStats` 新增对分屏、画中画及免安装应用（Instant Apps）使用记录的精确追踪，并支持单应用灰度显示与“干扰状态（distraction state）”通知抑制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: all apps (Android 10) - Android Developers](https://developer.android.com/about/versions/10/behavior-changes-all)
