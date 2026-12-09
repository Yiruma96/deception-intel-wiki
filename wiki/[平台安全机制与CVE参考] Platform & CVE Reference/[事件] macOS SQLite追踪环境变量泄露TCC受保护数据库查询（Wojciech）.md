# [事件] macOS SQLite追踪环境变量泄露TCC受保护数据库查询（Wojciech）

* **攻击类型**：权限边界绕过 / macOS TCC 隐私保护侧信道泄露（滥用系统库日志追踪环境变量）
* **活跃时间与地区**：2022 年（Black Hat Europe 2022 议题《Knockout Win Against TCC - 20+ NEW Ways to Bypass Your MacOS Privacy Mechanisms》首次披露，作者于 2024-06-24 博客整理公开） · 全球受影响 macOS 终端 · 原文为安全研究复现披露，未报告在野感染规模或涉案金额
* **涉事软件与样本**：macOS 系统标准库 `libsqlite3.dylib`；涉及受 TCC 保护的原生应用与系统服务包括 `Contacts`（及 `AddressBookSourceSync`）、`Mail`、`Notes`、`iMessage`（关联 `recentsd`）；核心触发点为环境变量 `SQLITE_AUTO_TRACE` 与 `SQLITE_AUTO_PROFILE`；原文未披露特定恶意家族、哈希或 C2 基础设施

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：本地上下文立足与追踪环境变量注入

* **行为序列与强迫交互**：
  1. 攻击者在目标 macOS 当前用户会话中取得本地执行条件后，利用系统应用均以当前用户身份运行的特点，为单个受信任目标进程或整个用户会话配置 `libsqlite3.dylib` 所响应的自动追踪环境变量（`SQLITE_AUTO_TRACE`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：拉起或等待具备 TCC 权限的原生应用运行

* **行为序列与强迫交互**：
  1. 攻击者触发或等待用户正常使用已持有合法 TCC 授权的原生应用（如 `Contacts`、`Mail`、`Notes`、`iMessage`）；目标进程在启动时自动继承追踪环境变量并加载系统 SQLite 库，全程不触发任何权限审批交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免弹窗触发受保护 SQLite 查询日志侧漏

* **行为序列与强迫交互**：
  1. 当 `Contacts`、`AddressBookSourceSync` 等受信任进程操作受 TCC 保护的本地 SQLite 数据库时，未校验进程受限状态的 `libsqlite3.dylib` 自动开启查询追踪，将含明文隐私字段的 SQL 语句持续写入 `com.apple.libsqlite3` 系统日志通道，期间界面无任何 TCC 弹窗或授权变更提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Contacts 进程经 libsqlite3.dylib 日志通道泄露联系人数据库更新语句与明文姓名字段](../assets/report_screenshots/p1_perm/wojciechregula-blog-3c2ac0caa2_48683ed6.png)

#### 阶段 4：系统日志被动采集与隐私收割

* **行为序列与强迫交互**：
  1. 本地低权限进程无需直接打开受 TCC 隔离的数据库文件，仅从系统日志输出通道即可被动收割联系人记录、邮件、备忘录及 `recentsd` 中的 iMessage 通信对象等敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：recentsd 进程经 libsqlite3.dylib 日志通道泄露 iMessage 联系人显示名与通信地址](../assets/report_screenshots/p1_perm/wojciechregula-blog-3c2ac0caa2_2ff6eb55.png)

---

### 真实样本静态逆向与代码对抗特征

* **系统库修复机制逆向特征（`libsqlite3.dylib`）**：根据原文对补丁后 `libsqlite3.dylib` 二进制的逆向分析，系统库在解析 `SQLITE_AUTO_PROFILE` 与 `SQLITE_AUTO_TRACE` 环境变量（匹配 `"1"`、`"stderr"`、`"syslog"`）后，新增了 `dyld_process_is_restricted()` 进程受限状态校验：
  * 仅当进程非受限状态时才启用自动日志追踪；
  * 若目标属于受限进程，则拒绝开启追踪并通过 `sqlite3_log` 记录告警信息（`"Auto logging environment variable set, but process is restricted. Ignoring."`），从而阻断针对受保护系统进程的环境变量日志侧漏路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wojciech Reguła (2024-06-24) — Multiple TCC Bypasses via SQLite Environment Variables](https://wojciechregula.blog/post/multiple-tcc-bypasses-via-sqlite-env-vars)
