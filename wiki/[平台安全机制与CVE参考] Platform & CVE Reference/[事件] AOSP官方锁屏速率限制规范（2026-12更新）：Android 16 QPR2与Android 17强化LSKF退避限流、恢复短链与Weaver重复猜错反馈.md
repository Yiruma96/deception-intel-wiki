# [事件] AOSP官方锁屏速率限制规范（2026-12更新）：Android 16 QPR2与Android 17强化LSKF退避限流、恢复短链与Weaver重复猜错反馈

* **攻击类型**：高危权限诱导 / 锁屏速率限制机制与伪造“设备已锁定”勒索及凭证钓鱼界面的对照边界（AOSP 官方安全规范）
* **活跃时间与地区**：2026-12（文档涵盖 Android 6 CDD 9.11、Android 16 QPR2 强化策略与 Android 17 用户反馈升级；页面标注 2026 年 Q2/Q4 trunk stable AOSP 源码发布节奏，抓取时间 2026-12-08） · 全球 · 覆盖全生态 Android 设备；关键量化指标：研究论文《This PIN Can Be Easily Guessed》显示按频率顺序猜测现实世界 PIN 与图案在 100 次尝试后的成功率分别达 **16.2%** 与 **35.5%**；旧版 Android 16 最低政策允许前 1 分钟 **10** 次、6 分钟 **20** 次、25 分钟 **50** 次、24 小时 **110** 次、5 年 **1,800** 次猜测；Android 16 QPR2+ 强化默认策略收紧为前 1 分钟 **6** 次、6 分钟 **7** 次、25 分钟 **8** 次、24 小时 **12** 次、5 年 **19** 次，并在 **20 次及以上错误尝试后永久禁止继续猜测**。
* **涉事软件与样本**：本篇源自 AOSP 官方技术规范文档，未涉及特定在野恶意软件样本、包名或签名哈希；涉及的系统核心组件、接口与配置项包括：`LockSettingsService`、主限流器 `Gatekeeper` 或 `Weaver`（TEE/SE）、次级软件限流器 `SoftwareRateLimiter`（通过 `config_softwareLskfRateLimiterEnforcing` 配置）、`LockPatternUtils#getLockoutEndTime(int)`（由原 `getLockoutAttemptDeadline(int)` 更名）、恢复短链配置项 `config_lockscreenLockoutShortlink`（默认 `g.co/android/unlock`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：硬件与系统服务层速率限制触发——LSKF 连续错误后的指数级退避锁死

* **行为序列与强迫交互**：
  1. 用户配置低熵锁屏知识因子（LSKF，常见为 4 位或 6 位 PIN、图案或密码）保护凭据加密（CE）存储及 Keystore 认证绑定密钥；`LockSettingsService` 负责存储与校验当前唯一激活的 LSKF（设置新 LSKF 会立即作废旧凭据并重置限流计数），并优先调用 TEE/SE 中的 `Weaver`（其次为 `Gatekeeper`）执行主速率限制。
  2. 在 Android 16 QPR2 及更高版本中，系统全面收紧默认退避策略：前 1–4 次错误等待 0 秒；第 5 次错误锁定 1 分钟，第 6 次 5 分钟，第 7 次 15 分钟，第 8 次 30 分钟，第 9 次 90 分钟，第 10 次 4 小时，第 11 次 12 小时，第 12 次 36 小时，第 13 次 4 天，第 14 次 13 天，第 15 次 41 天，第 16 次 123 天，第 17 次 1 年，第 18 次 3 年，第 19 次 9 年；达到 **20 次及以上**错误尝试后系统将彻底禁止后续任何猜测。
  3. 当底层 TEE 或 SE 固件无法更新时，Android 16 QPR2+ 可通过配置 `config_softwareLskfRateLimiterEnforcing` 启用系统服务层可选次级限流器 `SoftwareRateLimiter`（强制模式下取主限流器与 `SoftwareRateLimiter` 二者更长超时时间）。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露具体在野施害方话术。

#### 阶段 2：Android 17+ 原生锁屏反馈特征——端侧鉴别“假锁定钓鱼页”的官方基准

* **行为序列与强迫交互**：
  1. 为应对更严格策略下偶发的长锁定等待，Android 17 及更高版本在真实系统锁屏界面落地了四项标准化交互特征，为识别第三方恶意软件伪造的“锁屏锁定/账号冻结”界面提供明确 UI 对照依据：
     - **标准化时间单位格式**：当锁定时间不少于 1 分钟时，系统界面采用更大时间单位提示（例如原生提示为 `"Try again in 30 minutes"`，而非 `"Try again in 1800 seconds"`）。
     - **固定官方恢复短链**：原生锁屏展示通过 `config_lockscreenLockoutShortlink` 配置的恢复短链（默认为 `g.co/android/unlock`），引导用户通过另一台设备查找恢复选项，而不会在第三方应用窗口中要求付费解冻或跳往外部钓鱼域名。
     - **Weaver 重复猜错专属反馈**：在部署 Weaver 的设备上，系统会在用户重复输入同一错误 LSKF 时展示专属提示；而在仅部署 Gatekeeper 的设备上无此提示（因 Gatekeeper 无法区分密码错误与其他验证失败）。
     - **统一输入面板禁用与跨实例缓存同步**：Android 17 起锁屏在锁定期间对 PIN 键盘同样执行与密码、图案一致的禁用逻辑；同时将 `LockPatternUtils#getLockoutAttemptDeadline(int)` 更名为 `LockPatternUtils#getLockoutEndTime(int)` 并改用系统统一管理的缓存，修复此前按 `LockPatternUtils` 实例单独缓存导致锁屏与设置页面超时状态不一致的缺陷。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露具体在野施害方话术。

#### 阶段 3：重复猜测检测与内存态防误锁——合法用户与自动化攻击者的交互分流

* **行为序列与强迫交互**：
  1. 在 Android 16 QPR2+ 设备上，当同时满足部署 `Weaver` 且 `SoftwareRateLimiter` 处于强制模式时，系统支持重复猜测检测：合法用户连续误输同一错误 LSKF 时，系统在请求送达 Weaver 前即拦截并拒绝该重复值，不计入错误尝试次数（用户需输入 5 个**不同**错误值才会触发首次 1 分钟锁定，而非包含重复项的 5 次错误）。
  2. 系统在内存中最多追踪 5 个不重复的错误猜测值（满额后按最近最少使用顺序淘汰），并在最后一次未追踪错误猜测发生 5 分钟后清空全部记录；该机制在以 Gatekeeper 为主限流器时不支持。
  3. 对端侧诱骗对抗而言，合法用户即使在真实锁屏短暂受限，也不会出现第三方窗口拦截解锁并索要“云账号密码/解冻费用”的流程；任何非系统进程绘制的倒计时锁定覆盖层或非 `g.co/android/unlock` 恢复引导均偏离原生规范。
* **真实诱骗原话 / 界面文案**：原文为 AOSP 官方安全规范，未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 16 QPR2+ 默认 LSKF 退避限流阶梯表（AOSP 官方披露全量参数）**：

| 错误猜测次数 | 触发后的锁定等待时长 |
| :--- | :--- |
| `0` | 不适用（Not applicable） |
| `1-4` | `0 seconds` |
| `5` | `1 minute` |
| `6` | `5 minutes` |
| `7` | `15 minutes` |
| `8` | `30 minutes` |
| `9` | `90 minutes` |
| `10` | `4 hours` |
| `11` | `12 hours` |
| `12` | `36 hours` |
| `13` | `4 days` |
| `14` | `13 days` |
| `15` | `41 days` |
| `16` | `123 days` |
| `17` | `1 year` |
| `18` | `3 years` |
| `19` | `9 years` |
| `20+` | 禁止继续猜测（No more guesses allowed） |

* **关键系统 API、资源配置项与原生 UI 文案对照**：
  * 超时查询方法变更：`LockPatternUtils#getLockoutAttemptDeadline(int)` → `LockPatternUtils#getLockoutEndTime(int)`（由系统管理全局缓存，要求系统凭证提示如锁屏和设置 Activity 在允许下一次输入前统一核验现有超时）。
  * 资源配置项：`config_lockscreenLockoutShortlink`（默认值 `g.co/android/unlock`）、`config_softwareLskfRateLimiterEnforcing`（控制 `SoftwareRateLimiter` 强制/非强制模式）。
  * 原生 UI 时间格式化规范示例：满 1 分钟使用较大时间单位（如 `Try again in 30 minutes` 替代 `Try again in 1800 seconds`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rate-limiting | Security - Android Open Source Project](https://source.android.com/docs/security/features/authentication/rate-limiting)
