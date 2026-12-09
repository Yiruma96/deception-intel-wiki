# [事件] AOSP官方Gatekeeper TEE认证架构：硬件密钥保护与连续试错限流对抗假锁屏凭证窃取

* **攻击类型**：高危权限诱导 · 仿冒系统锁屏凭证窃取（基于 AOSP Gatekeeper TEE 硬件隔离认证架构的假锁屏 PIN/图案界面识别基线）
* **活跃时间与地区**：Android 原生 TEE 认证架构（AOSP 文档于 2026-12 检索核验） · 全球范围（对照在野银行木马与高危权限诱导假锁屏攻击面，无单一事件发案数或涉案金额统计）
* **涉事软件与样本**：AOSP 原生认证子系统组件（`LockSettingsService`、`gatekeeperd`、`IGateKeeperService` AIDL、`IGatekeeper` HAL、Trusty Gatekeeper TA、KeyMint/Keystore）；在野对照威胁形态为滥用无障碍或悬浮窗权限自绘假系统锁屏的 Android 银行木马（如 Anatsa、SharkBot、Hook 等家族形态）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：原生 Gatekeeper 封闭认证边界与恶意前置权限获取

* **行为序列与强迫交互**：
  1. 根据 AOSP《Gatekeeper》规范，Android 设备锁屏图案、PIN 与密码的注册（enroll）和校验（verify）完全在可信执行环境（TEE）中完成，使用永不离开 TEE 的硬件衍生密钥进行签名与比对，不向第三方应用暴露任何明文锁屏凭证接口。
  2. 原生认证链路严格限定在 `LockSettingsService`（通过 Binder）→ 独立于 `system_server` 运行的 C++ 守护进程 `gatekeeperd`（实现 `IGateKeeperService`）→ 厂商实现的 `IGatekeeper` HAL 服务 → TEE 内的 Gatekeeper Trusted Application（TA）之间流转。
  3. 依据旧档案梳理的在野攻击前置阶段，恶意银行木马首先诱导用户授予无障碍服务（Accessibility Service）或悬浮窗（`SYSTEM_ALERT_WINDOW`）权限，随后在后台静默监听屏幕点亮、应用切换或支付前夕等高敏感交互时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：AOSP Gatekeeper 跨 LockSettingsService、gatekeeperd、Gatekeeper HAL 与 TEE 的分层认证数据流图](../../assets/report_screenshots/p1_perm/source-android-com-32e5284fb0_0fc7e014.png)

#### 阶段 2：非 SystemUI 进程自绘高仿真假锁屏校验界面

* **行为序列与强迫交互**：
  1. 在正常设备解锁流程中，只有系统锁屏组件与 `LockSettingsService` 协同发起 `gatekeeperd` 验证请求，第三方应用无法读取用户密码句柄，也无法绕过 TEE 校验流程。
  2. 依据旧档案梳理的界面劫持行为，获取高危权限后的恶意软件会在目标时刻突然弹出全屏高仿真覆盖层，模仿原生 `SystemUI` 数字 PIN 键盘或九宫格图案锁样式，伪装为系统安全中心或锁屏二次核验窗口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 旧档案记载的在野假锁屏木马通常弹出包含要求用户输入设备解锁密码或绘制图案以验证身份的伪系统锁屏浮层，并配合输入错误重试提示诱导用户反复输入完整凭证。

#### 阶段 3：明文 LSKF 窃取与绕过/对抗硬件限流机制的本质差异

* **行为序列与强迫交互**：
  1. 在 AOSP Gatekeeper 机制下，TEE 会在执行 `verify` 前先将失败计数器写入安全存储（或在不支持 FBE/安全存储较慢时直接写入 Replay Protected Memory Block, RPMB），仅在校验通过后清零；若发生连续失败尝试，Gatekeeper 通过 `GatekeeperVerifyResponse.aidl` 返回毫秒级超时等待窗口（timeout），并在超时未满前拒绝服务一切请求，防止通过禁用 eMMC 等方式绕过暴力破解限流（`enroll` 若携带旧密码校验也受同等限流保护）。
  2. 受害者在恶意程序自绘的假键盘界面输入真实锁屏 PIN 或绘制解锁图案后，明文凭证未经过 `gatekeeperd` 与 TEE 校验，而是直接被木马截获并回传至远程控制端；由于恶意浮层处于应用层，任何非 `com.android.systemui` 进程拉起的锁屏 PIN/图案输入框均违背 AOSP 原生调用链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用窃取凭证在夜间黑屏远控中解锁并接管账户

* **行为序列与强迫交互**：
  1. 在合法场景下，Gatekeeper 校验成功后会生成遵循 `HardwareAuthToken.aidl` 标准格式的硬件认证令牌（`HardwareAuthToken`），使用仅安全组件可访问的每次启动协商（`ISharedSecret` HAL）或 TEE 内部 IPC 从 KeyMint 获取的 HMAC 密钥签名，并将包含 User SID 的令牌递交 Keystore 以解锁绑定认证的密钥。
  2. 注意：即使攻击者控制了 Android OS 层并调用 `untrusted` `enroll()`（未提供合法旧密码），Gatekeeper 也会通过加密 PRNG 生成全新的 User SID，导致绑定原 SID 的全部 Keystore 敏感密钥作废；唯有携带合法旧密码的 `trusted` `enroll()` 才会迁移原 User SID。
  3. 因此，在野银行木马在阶段 3 诱骗获取受害者明文锁屏 PIN/图案后，可在夜间借助无障碍服务与远控链路唤醒屏幕，以真实凭证正常通过 Gatekeeper 锁屏校验并保留原 User SID 与 Keystore 绑定密钥，进而接管设备内全部金融应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **AOSP Gatekeeper 组件与接口架构**：
  * **用户态服务与守护进程**：`LockSettingsService` 通过 Binder 调用运行于独立进程的 C++ 服务 `gatekeeperd`（实现 `IGateKeeperService` AIDL），`gatekeeperd` 再通过 `IGatekeeper` AIDL HAL 与底层厂商 HAL 及 TEE 内的 Gatekeeper TA 通信，并向 Keystore 上报认证事件。
  * **核心 HAL 方法与句柄结构**：
    * `enroll`：接收密码数据块，使用永不离开 TEE 且每次启动可重新派生的硬件绑定 HMAC 密钥进行签名，返回符合 `system/gatekeeper/include/gatekeeper/password_handle.h` 结构的密码句柄（包含密码与 User SID 的 HMAC 认证信息）。
    * `verify`：重新计算提供密码的签名并与已注册句柄比对，成功则返回包含 User SID 的标准 `HardwareAuthToken`；通用 C++ 参考实现与注释位于 `system/gatekeeper/include/gatekeeper/gatekeeper.h`。
* **Trusty Gatekeeper 与 KeyMint 密钥共享模式**：
  * Trusty OS（Google 开源 TEE 系统）要求 TEE 具备持久化硬件保护密钥与在休眠（suspend）期间仍持续计时的安全单调时钟（secure monotonic clock）。
  * Trusty Gatekeeper 通过 TEE 内部 IPC 按需向 KeyMint 请求共享 HMAC 密钥来签发 `HardwareAuthToken`，且不在 Gatekeeper 内持久化或缓存该共享密钥；其他 TEE 实现则可通过 `ISharedSecret` HAL 在每次启动时与 KeyMint 协商共享密钥，或通过 TEE 内部 IPC 按需/首次获取。
* **User SID 与防降级/防篡改约束**：
  * User SID 是在 TEE 中代表用户的密码学伪随机标识符（与 Android 用户 ID 无强绑定）。`untrusted re-enroll` 会重置 User SID 并使受认证绑定的 Keystore 密钥失效；`trusted re-enroll`（修改密码且提供正确旧密码）才会迁移保留 User SID。
  * 持久化防暴力破解计数器必须在 `verify` 执行前写入安全存储或 RPMB，防止掉电或禁写攻击逃逸限流。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gatekeeper | Android Open Source Project](https://source.android.com/docs/security/features/authentication/gatekeeper)
