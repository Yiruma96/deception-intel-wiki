# [事件] AOSP官方Weaver硬件抽象层规范（2026-12更新）：StrongBox与TEE锁屏知识因子（LSKF）硬件校验替代Gatekeeper

* **攻击类型**：高危权限诱导 / 锁屏凭证（LSKF）硬件校验机制与伪造锁屏界面的对抗边界（AOSP 官方安全规范）
* **活跃时间与地区**：2026-12（文档记录自 Android 8.1 引入至 Android 17+ 演进；页面标注 2026 年 Q2/Q4 trunk stable AOSP 源码发布节奏，抓取时间 2026-12-08） · 全球 · 覆盖所有兼容 Android 8.1+ 的生态设备（Android 9+ CDD 9.11.2 要求支持 StrongBox 的设备由独立安全硬件支撑安全用户认证；Android 14+ 全面切换为 AIDL 接口；Android 17+ 强烈推荐即使无独立安全元件的设备也部署 Weaver）
* **涉事软件与样本**：本篇源自 AOSP 官方技术规范文档，未涉及特定在野恶意软件样本、包名或签名哈希；涉及的系统核心服务、HAL 接口与硬件组件包括：`LockSettingsService`、`IWeaver.aidl`（Android 13 及以下为 HIDL）、厂商 Weaver HAL 服务、Weaver 可信应用（TA，运行于 StrongBox 安全元件 SE 或 Trusty 等可信执行环境 TEE）、`Gatekeeper` HAL（保留 `HardwareAuthToken` 签发职责）、`KeyMint`（原 `Keymaster`）、参考实现路径 `system/weaver/`（Android 17+）与 `external/libese/`（Android 8.1+ ISO/IEC7816-4 SE），以及合规测试套件 `VtsHalWeaverTargetTest`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：硬件信任根隔离——Weaver HAL 封锁应用层直接校验或暴力枚举 LSKF

* **行为序列与强迫交互**：
  1. 自 Android 8.1 起，AOSP 引入 Weaver HAL（Android 14+ 演进为 `IWeaver.aidl`），接管 Gatekeeper 原先承担的锁屏知识因子（LSKF，包括 PIN、图案与密码）核心校验与硬件级速率限制职责；Gatekeeper 仅保留在认证成功后签发 `HardwareAuthToken` 以通知 `KeyMint` 的职责。
  2. 在支持 StrongBox 的设备（Android 9+ CDD 9.11.2 要求）上，Weaver 运行于独立安全元件（SE）；在无独立 SE 的设备上，Weaver 可运行于 Trusty 等可信执行环境（TEE），且 Android 17+ 强烈推荐此类设备同样实现 Weaver。
  3. 系统服务 `LockSettingsService` 为设备上的每位用户维护一个固定大小持久化槽位（索引范围 `[0, numSlots - 1]`）：槽位键 `weaverKey` 为用户 LSKF 的哈希值（未设置锁屏时使用默认字符串），槽位值 `weaverSecret` 为高熵随机加密密钥。
  4. `LockSettingsService` 同时使用 `weaverKey` 与 `weaverSecret` 加密用户的合成密码（synthetic password），而合成密码进一步保护基于文件加密（FBE）的凭据加密（CE）存储以及 Android Keystore 中绑定认证状态的密钥。只有向 Weaver TA 提供完全匹配的 `weaverKey` 且未处于速率限制超时窗口内时，`read()` 接口才会释放 `weaverSecret`，第三方应用无法绕过该硬件通道直接读取或试探用户锁屏凭证。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体诱骗话术。

#### 阶段 2：界面层替代诱导——因硬件通道封闭而转向应用层伪造锁屏输入界面

* **行为序列与强迫交互**：
  1. 由于 LSKF 校验过程完全封闭在 StrongBox/TEE 内部的 Weaver TA 中，且外部应用既无权限调用底层 `IWeaver` HAL 服务，也无法攻破受安全环境隔离的硬件槽位，在野恶意应用无法从系统层面直接解开或窃取已锁定的 LSKF。
  2. 针对这一硬件边界，威胁行为者在攻击设计中只能转向应用层社会工程与界面遮罩路径：借助悬浮窗或无障碍等高危权限，在用户设备交互过程中伪造高仿原生锁屏数字键盘、九宫格或密码验证界面，诱导受害者在非系统锁屏进程中亲手输入明文 PIN、图案或密码。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露具体在野施害方话术或伪造界面文本。

#### 阶段 3：状态机与错误处理对抗——系统级安全擦除与原子更新防止状态回滚

* **行为序列与强迫交互**：
  1. 当用户修改锁屏 LSKF 时，基于 Weaver 的 `LockSettingsService` 以原子方式执行凭证更新：先将新凭据写入新的 Weaver 槽位，仅在确认安全后才触发 `write()` 覆盖并永久擦除旧槽位（安全删除，Secure Deletion），而传统 Gatekeeper 方案不支持原子变更且缺乏强制安全删除语义。
  2. 在错误响应方面，Weaver 提供清晰的错误码，使系统锁屏能够明确区分“LSKF 输入错误”与其他无关硬件/系统异常；而传统 Gatekeeper 错误码存在歧义，导致系统无法细粒度区分验证失败原因。
  3. 在 Android 17+ 中，用户开始输入 LSKF 时 `LockSettingsService` 会提前调用 `warmUp()`，提示安全硬件退出低功耗状态以降低随后 `read()` 校验的延迟，进一步压缩恶意界面在延迟间隙插帧伪造交互的机会。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体话术。

#### 阶段 4：明文凭证失守后的系统级解锁与密钥释放风险

* **行为序列与强迫交互**：
  1. 若受害者在前述应用层伪造界面中受骗交出明文 LSKF，攻击者即可通过远程控制或物理接触在真实系统锁屏界面输入该正确凭证，从而合法触发 `LockSettingsService` → Weaver HAL → Weaver TA 的 `read()` 验证流程。
  2. 一旦校验通过，Weaver TA 释放对应槽位的 `weaverSecret`，解开合成密码并解锁用户的 CE 存储与 Android Keystore 认证绑定密钥，同时由 Gatekeeper 签发 `HardwareAuthToken` 供 `KeyMint` 执行受保护的密码学操作。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Weaver HAL 核心组件与接口定义（`IWeaver.aidl`）**：
  * **三大架构组件**：`IWeaver` AIDL 接口（Android 13 及以下为 HIDL）、厂商实现的 Weaver HAL 服务进程、运行于安全环境（SE/TEE）内执行 LSKF 校验与速率限制的 Weaver TA（二者通过实现定义的安全通道通信）。
  * **核心接口方法**：
    * `getConfig()`：获取实现支持的槽位数量、键长度与值长度。
    * `write()`：原子覆写指定槽位 `[0, numSlots - 1]` 的键值对，确保旧数据永久不可恢复（安全删除）。
    * `read()`：仅当 TA 强制执行的速率限制未处于激活超时状态且输入键精确匹配存储键时，才返回槽位 `weaverSecret`。
    * `warmUp()`（Android 17+ 新增）：在 LSKF 输入启动时由 `LockSettingsService` 调用，提示安全硬件提前退出低功耗状态。
* **Weaver 与 Gatekeeper 机制对比（依据 AOSP 官方对照表）**：
  * **安全删除**：Weaver 依赖固定数量固定大小槽位强制实现安全删除；Gatekeeper 支持无界注册（历史上 LSKF 使用 `userId + 100000`，合成密码使用 `userId`），未强制要求且难以实现安全删除。
  * **硬件适配**：Weaver 专为 SE 优化同时兼容 TEE；Gatekeeper 实质上仅面向 TEE，迁移至 SE 无额外安全收益。
  * **原子性与错误码**：Weaver 支持 LSKF 变更原子操作并具备清晰错误码；Gatekeeper `verify()` 缺乏原子变更保障且错误码存在歧义。
* **AOSP 参考实现与合规验证命令**：
  * 参考代码路径：`system/weaver/`（Android 17+ 通用安全环境实现）、`external/libese/`（Android 8.1+ ISO/IEC7816-4 兼容 SE 实现）。
  * VTS 验证命令（需注意 VTS 受时间限制无法测试如 24 小时的长退避周期，需辅以人工代码审计与单元测试）：

```bash
atest VtsHalWeaverTargetTest
# 或
vts-tradefed run vts -m VtsHalWeaverTargetTest
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Weaver | Security | Android Open Source Project](https://source.android.com/docs/security/features/authentication/weaver)
