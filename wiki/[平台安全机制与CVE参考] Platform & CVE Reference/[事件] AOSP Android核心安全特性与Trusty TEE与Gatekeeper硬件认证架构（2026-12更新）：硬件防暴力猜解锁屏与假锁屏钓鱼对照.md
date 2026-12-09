# [事件] AOSP Android核心安全特性与Trusty TEE与Gatekeeper硬件认证架构（2026-12更新）：硬件防暴力猜解锁屏与假锁屏钓鱼对照

* **攻击类型**：锁屏凭据提取与暴力猜解对抗（AOSP 硬件级认证隔离底座 vs. 用户态假锁屏覆盖钓鱼风险对照）
* **活跃时间与地区**：2026 年（AOSP 2026 年 Q2/Q4 `android-latest-release` 主干发布周期；`BiometricPrompt` 自 Android 9+ 起引入） · 全球 Android 设备生态 · 定量指标：原文为 AOSP 官方安全架构文档，未披露具体发案数或感染量统计。
* **涉事软件与样本**：Android 开源项目（AOSP）核心安全架构组件——`Gatekeeper` 子系统、`Trusty TEE`（可信执行环境）、可选 `Weaver` 安全元件组件、`BiometricPrompt`（Android 9+）、`Android Keystore`、Linux UID 应用沙箱（Application Sandbox）、应用签名（App signing）、全盘/文件加密（Encryption）、`SELinux`（强制访问控制 MAC）及 `Verified Boot`；未关联具体在野恶意样本或哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：进程隔离与强制访问控制（阻断普通或提权进程直接读取系统安全域）

* **行为序列与强迫交互**：
  1. 在 Android 运行时底座上，系统利用 Linux 基于用户的保护机制为每个 Android 应用分配唯一用户 ID（UID）并在独立进程中运行，从而建立内核级的 **应用沙箱（Application Sandbox）** 隔离各应用资源；同时**每个在 Android 平台运行的应用必须由开发者签名**（App signing），用于标识作者并支持安全更新。
  2. 在此基础上，Android 通过 **SELinux（Security-Enhanced Linux）** 对所有进程实施强制访问控制（MAC）——**即便运行在 root 或超级用户权限（Linux capabilities）下的进程，同样受 SELinux 策略严格约束**，阻断恶意进程在标准内核层越权访问受保护凭据。
  3. 配合设备加密机制，所有用户创建数据在落盘前自动加密、读取时自动解密，确保未授权方即使接触存储介质也无法读取明文。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全架构文档，未披露具体攻击者诱骗话术或涉诈界面文案。

#### 阶段 2：Trusty TEE 与 Gatekeeper/Weaver 硬件认证隔离（封堵锁屏凭据离线窃取与暴力试错）

* **行为序列与强迫交互**：
  1. Android 将设备锁屏 PIN、图案（pattern）或密码的认证逻辑从主 Android OS 中剥离：由 **Gatekeeper 子系统** 在 **Trusted Execution Environment（TEE）** 内执行校验，并可配合可选的 **Weaver** 组件在独立安全元件（secure element）或 TEE 中完成凭据核验。
  2. 其中 **Trusty** 作为提供 TEE 的安全操作系统，虽与 Android OS 运行在同一颗处理器上，但在**硬件与软件双重层面与主系统完全隔离**。
  3. 针对锁屏 PIN、图案与密码的**认证速率限制（rate-limiting）策略**主要由 Gatekeeper 与 Weaver 在安全元件或 TEE 内部强制执行（同时支持可选的二级软件限速器），使得攻击者无法绕过退避限制对锁屏凭据实施离线或高频暴力猜解。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全架构文档，未披露具体攻击者诱骗话术或涉诈界面文案。

#### 阶段 3：强生物特征绑定与硬件托管密钥门控（防止弱生物特征与未授权密钥调用）

* **行为序列与强迫交互**：
  1. 在指纹传感器与人脸认证之外，**Android 9 及更高版本**提供 `BiometricPrompt` 类供开发者以设备无关、模态无关的方式集成生物认证，且系统规定**仅强生物特征（strong biometrics）可接入 `BiometricPrompt`**。
  2. **Android Keystore** 在安全环境内生成、导入并保管对称与非对称密钥材料（支持加密、解密、签名与密钥协商原语），且 Android 支持**硬件支撑的加密密钥仅在用户通过上述受信任认证机制完成身份核验后方可使用**。
  3. 同时 **Verified Boot** 从硬件受保护信任根到 Bootloader、`boot` 及其他已验证分区建立完整启动信任链，保证上述底层认证环境所依赖的系统固件未被篡改。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全架构文档，未披露具体攻击者诱骗话术或涉诈界面文案。

#### 阶段 4：硬件隔离防线下的攻击面转移对照（为何诱导交出锁屏凭据成为主要绕过路径）

* **行为序列与强迫交互**：
  1. 正如上述架构所确立的安全边界：Gatekeeper、Weaver 与 Trusty TEE 从硬件与执行环境层面阻断了恶意软件直接读取锁屏密钥或无限制暴力猜解 PIN/图案/密码的可能，Keystore 与 `BiometricPrompt` 也要求必须经过真实用户认证才能解锁高敏密钥。
  2. 因此，在攻击者无法于技术层攻破 TEE/SE 隔离与限速的情况下，针对锁屏凭据的攻击面在端侧交互中显著向**用户层界面诱骗（如渲染高仿系统锁屏界面覆盖层或利用辅助功能记录输入轨迹）**转移，以诱使受害者主动输入原本受硬件保护的锁屏 PIN 或图案（本安全架构对照详见 AOSP 官方安全特性总览与系列实战银行木马案例）。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全架构文档，未披露具体攻击者诱骗话术或涉诈界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android security features - Android Open Source Project](https://source.android.com/docs/security/features)
