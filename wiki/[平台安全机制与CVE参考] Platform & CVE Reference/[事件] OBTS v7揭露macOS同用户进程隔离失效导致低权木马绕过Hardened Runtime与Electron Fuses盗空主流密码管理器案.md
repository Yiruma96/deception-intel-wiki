# [事件] OBTS v7揭露macOS同用户进程隔离失效导致低权木马绕过Hardened Runtime与Electron Fuses盗空主流密码管理器案

* **攻击类型**：macOS 同用户进程边界突破与凭据窃取（运行时代码注入、签名加固例外滥用、Electron Fuses 与浏览器扩展隔离绕过）
* **活跃时间与地区**：2024 年 10 月（Objective by the Sea v7 披露）· 全球；报告未披露真实受害统计规模或涉案金额，实测覆盖 5 款主流 macOS 密码管理器（`MacPass`、`Bitwarden`、`NordPass`、`KeePassXC`、`ProtonPass`）。
* **涉事软件与样本**：受测密码管理器包括 `MacPass`（原生 Objective-C 开源客户端，GitHub 6.7k+ Stars，携带 `disable-library-validation` 例外）、`Bitwarden`（Electron 实现，Mac App Store 版本未开启 Hardened Runtime）、`NordPass`（Electron 实现，保留允许注入的高危 Electron Fuses）、`KeePassXC`（原生 Qt 开源实现，依赖浏览器扩展非对称加密通信）与 `ProtonPass`（纯浏览器扩展形态）；涉事系统机制与权限项含 `task_for_pid()`、`taskgated`、AMFI、`SIP`、`Hardened Runtime`、`App Protection`、`TCC`、`com.apple.security.get-task-allow`、`com.apple.system-task-ports`、`disable-library-validation`、`DYLD_INSERT_LIBRARIES` 及 Firefox / Selenium 自动化接口。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：普通用户态落地与目标加固状态测绘

* **行为序列与强迫交互**：
  1. 恶意程序在无需 Root 权限的普通用户上下文落地 macOS 终端，扫描本机部署的主流密码管理器及其分发渠道。
  2. 利用系统内置代码签名审计工具（如 `/usr/bin/codesign`）核验目标应用的 Hardened Runtime 启用状态、运行时例外权限（Entitlements）以及 Electron 应用的 Fuses 编译配置，定位隔离边界薄弱的目标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：同用户隔离边界突破与跨组件逻辑控制

* **行为序列与强迫交互**：
  1. **本地进程与例外机制突破（`MacPass`、`Bitwarden`）**：尽管 `App Protection` 阻止非同证书进程在首次启动后篡改应用主目录，但 `MacPass` 为支持第三方插件启用了 `disable-library-validation` 例外，且插件目录 `~/Library/Application Support/MacPass` 位于用户可写且未受保护区域，低权进程可借合法插件加载机制植入恶意逻辑；`Bitwarden` 经 Mac App Store 分发时因商店未强制公证，完全未启用 Hardened Runtime，低权进程可直接利用动态库插入机制（`DYLD_INSERT_LIBRARIES`）介入其运行内存。
  2. **Electron Fuses 与浏览器隔离失守（`NordPass`、`KeePassXC`、`ProtonPass`）**：`NordPass` 虽直接由网络分发并公证，但保留了允许代码注入的危险 Electron Fuses；`KeePassXC` 本体防护完整，但其浏览器插件通过本地存储与日志交换非对称会话密钥，由于 macOS 下浏览器进程隔离薄弱，同用户低权进程可盗取本地私钥并伪造连接；`ProtonPass` 全部加解密均在浏览器 JS 运行时完成，攻击载荷可直接借助 Selenium 等浏览器自动化框架操纵 Firefox 读取解锁后的明文密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免主密码交互抽干托管凭据

* **行为序列与强迫交互**：
  1. 当低权载荷成功进入密码管理器进程上下文或仿冒可信扩展通信端后，可直接沿用目标进程原有的 TCC 隐私权限，在用户解锁保险库后静默导出全部托管账密与密钥，全程不触发额外授权确认或主密码二次输入弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：应用签名加固与沙箱隔离修复

* **行为序列与强迫交互**：
  1. 针对上述同用户越权路径，开发者需在全分发渠道（含 Mac App Store）统一开启并验证 Hardened Runtime 与应用公证，收敛高危例外、启用应用沙箱并锁定 Electron 安全熔丝。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **macOS 同用户进程隔离与任务端口约束**：与 Linux 不同，macOS 在开启 SIP 时禁止同用户普通进程通过 `ptrace` 随意注入他方应用，核心控制面依赖 `task_for_pid()` 并由 `taskgated` 与 AMFI 共同仲裁。仅当被调试方携带公开权限 `com.apple.security.get-task-allow`、未开启 Hardened Runtime（需 Root），或调用方持有苹果私有权限 `com.apple.system-task-ports` 时，方可获取目标任务端口执行内存控制。
* **公证通道与安全属性差异**：面向互联网直发的软件受公证策略约束必须开启 Hardened Runtime，而经 Mac App Store 上架的沙箱应用却未强制公证校验，形成“商店版本缺失 Hardened Runtime”的反直觉暴露面；此外 `disable-library-validation` 与宽松 Electron Fuses 均会从应用层主动瓦解系统提供的进程完整性保护。
* **开发与端侧防御核心措施**：
  1. **全渠道强制加固与公证**：对主程序及配套组件统一启用 Hardened Runtime 并实施完整公证，严格审查并剥离 `disable-library-validation` 等放行例外。
  2. **沙箱容器与框架熔丝锁定**：开启 App Sandbox 以借助现代 macOS TCC 机制隔离保护沙箱容器数据，在 Electron 打包阶段禁用允许任意代码注入的危险 Fuses。
  3. **跨进程信任边界隔离**：对浏览器与本地客户端间的密钥交换通道及自动化控制面进行独立鉴权与定期渗透审计，阻断同用户凭据侧漏。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Broken isolation - draining your credentials from popular macOS password managers - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_wRegula.pdf)
