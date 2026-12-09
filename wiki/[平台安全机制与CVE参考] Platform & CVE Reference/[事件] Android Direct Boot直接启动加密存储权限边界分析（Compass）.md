# [事件] Android Direct Boot直接启动加密存储权限边界分析（Compass）

* **攻击类型**：系统加密存储权限边界误用与未解锁态信息暴露风险（应用在适配 Direct Boot 时错误将敏感凭据写入设备加密存储 `DE`，导致设备重启停留在锁屏界面期间提前暴露数据，涉及 `OWASP M1 Improper Platform Usage` 与 `OWASP M2 Insecure Data Storage`）
* **活跃时间与地区**：全球范围（自 Android 7.0 Nougat 引入文件级加密 FBE 与 Direct Boot 架构起适用）。技术分析发布时间：`2016-10-18`（Compass Security Blog，作者 Mateusz Khalil）。
* **涉事软件与样本**：
  * **系统机制与硬件边界**：Android 7.0+ Direct Boot、文件级加密（File-Based Encryption，基于 ext4）、Trusted Execution Environment（TEE / ARM TrustZone）、`KeyMaster`、Android `Keyguard`。
  * **存储隔离路径**：设备加密存储（DE，`/data/user_de/`）、凭据加密存储（CE，`/data/user/`），以及 `/data/misc` 与 `/data/system` 目录隔离。
  * **官方示例验证应用**：`android-DirectBoot` 闹钟示例应用（`DirectBoot` 通知）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备重启直达锁屏与未解锁窗口期的形成

* **行为序列与强迫交互**：
  1. 在 Android 7.0 之前，全盘加密（FDE）依赖硬件绑定密钥与用户口令（passphrase），设备夜间崩溃重启后会卡在解密提示界面，导致闹钟等必需服务无法运行。
  2. Android 7.0 引入 Direct Boot 与文件级加密（FBE）后，加密设备可在重启后直接启动至锁屏界面（Direct Boot 感知的 `Keyguard`），使闹钟等支持 Direct Boot 的应用在用户输入锁屏口令前即可执行（如下方实测通知所示）。
* **真实诱骗原话 / 界面文案**：原文未披露欺诈诱骗话术（系统锁屏状态栏界面展示应用通知 `"DirectBoot · 11:30 AM: Alarm went off at 11:30"` 与 `"Android System: USB debugging connected"`）。

![阶段 1 实景（报告原图）：Android 7.0 Direct Boot 设备重启后未解锁状态下已触发闹钟通知与 USB 调试状态提示](../assets/report_screenshots/p1_perm/blog-compass-security-co-d4482eba5d_69db9324.png)

#### 阶段 2：应用误将敏感凭据写入设备加密存储（DE）

* **行为序列与强迫交互**：
  1. Direct Boot 将存储划分为两类：凭据加密存储（CE，`/data/user/`，需结合用户口令解密，在 DE 上下文中不可读取）与设备加密存储（DE，`/data/user_de/`，仅由 TEE 中的硬件绑定密钥保护，`KeyMaster` 在 TrustZone TEE 内执行密钥管理与密码运算）。
  2. 若应用开发者未将机密数据严格限定于 CE 存储，而是错误将敏感凭据或用户专属数据迁移至 DE 存储，或设置过宽的文件权限，则数据在首次解锁前即已处于可解密读取状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Rich Execution Environment (REE) 与 Trusted Execution Environment (TEE) 隔离架构示意图](../assets/report_screenshots/p1_perm/blog-compass-security-co-d4482eba5d_b6f4db61.png)

#### 阶段 3：未解锁期或共享设备多用户场景下的敏感数据泄露

* **行为序列与强迫交互**：
  1. 用户默认设备重启未解锁前全部应用数据均受锁屏口令保护，但处于共享设备多用户环境或未解锁窗口期时，恶意应用或物理接触方可通过宽松文件权限或 DE 目录误存漏洞读取本应受锁屏保护的数据（对应 OWASP Mobile Top Ten 2016 `M1 – Improper Platform Usage` 与 `M2 – Insecure Data Storage`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **CE 与 DE 存储边界对照（Compass Security 分析摘要）**：

| 存储类型 | 系统目录路径 | 密钥保护机制 | 解锁前可用性 | 安全使用边界 |
| :--- | :--- | :--- | :--- | :--- |
| 凭据加密存储（CE） | `/data/user/` | 硬件绑定 TEE 密钥 + 用户锁屏口令 | 不可访问（DE 上下文无法派生解密密钥） | 必须用于存放机密与用户专属敏感数据 |
| 设备加密存储（DE） | `/data/user_de/` | 仅由 TEE 硬件绑定密钥保护 | 重启至锁屏界面后立即可读取 | 严禁存放机密与用户专属数据；迁移需严格审计并收紧文件权限 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Compass Security (2016-10-18) — Android 7.0 Security Features: Direct Boot](https://blog.compass-security.com/2016/10/android-7-0-security-features-direct-boot)
