# [事件] Apple Platform Security《Trust caches》：静态信任缓存与SIP强绑定机理，揭示诱导关闭SIP导致全链路代码签名防线失效

* **攻击类型**：高危系统机制降级诱导（通过社工话术诱导关闭系统完整性保护 `SIP` 或将安全启动降级为宽松模式，致使静态信任缓存 `Static Trust Cache` 强制执行防线失效）
* **活跃时间与地区**：Apple Platform Security 官方技术规范持续维护（原档案归档时间 2024 年 12 月），适用搭载 Apple Silicon 芯片与 Intel/T2 芯片的全球 macOS 设备；原文为系统安全架构说明，未披露具体在野感染量、发案数或涉案金额
* **涉事软件与样本**：核心安全机制与工具涉及 `Static Trust Cache`（静态信任缓存）、`Loadable Trust Caches`（可加载信任缓存）、`System Integrity Protection (SIP)`、`Signed System Volume (SSV)`、`Secure Boot`（含 `Permissive Security` 宽松安全策略）、`codesign(1)` 代码签名目录（code directory）及 `platform identifier`（平台标识符）；无特定恶意软件家族、钓鱼域名、C2 或本地 SHA-256/MD5 样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：默认安全启动链中的静态信任缓存强校验基线

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方《Apple Platform Security — Trust caches》安全规范并结合 macOS 降级诱导威胁模型梳理，原文未披露具体在野受害者案件或特定欺诈话术。
  2. 在未遭篡改的默认启动链中，`Static Trust Cache` 是 `Secure Boot` 启动链的关键组成部分，完整记录了组装进签名系统宗卷（`Signed System Volume, SSV`）内的全部 `Mach-O` 可执行文件。
  3. 每个 `Mach-O` 二进制文件均由 `codesign(1)` 签名操作生成的代码目录哈希（code directory hash）加以表征，所有哈希按序排列存入静态信任缓存以供高速检索，且静态信任缓存唯一并会在内核早期初始化完成后被锁定至只读内存区间。
  4. 所有随 macOS 系统分发的二进制均带有 `platform identifier`：在 Apple Silicon Mac 上，即便二进制已由 Apple 签名，其代码目录哈希仍**必须存在于信任缓存中**方可执行；在 Intel Mac 上，该标识符则用于对旧版 macOS 二进制实施定向吊销，防止攻击者将旧版合法 Apple 签名二进制回引入新系统以谋取漏洞优势。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导用户在 `recoveryOS` 关闭 `SIP` 或降级安全启动策略

* **行为序列与强迫交互**：
  1. 静态信任缓存的高速免复验特权机制存在严格前提：Apple 官方文档明确指出，**要强制执行信任缓存，`SIP` 必须保持启用状态（To enforce the trust cache, SIP must remain active）**；在搭载 Apple Silicon 芯片的 Mac 上，若要停用信任缓存强制执行，还必须将 `Secure Boot` 配置为 **宽松安全性（`Permissive Security`）**。
  2. 既有安全分析归档指出，由于正常运行时用户及 `root` 进程均无法修改受保护系统路径与信任缓存约束，攻击者常在盗版软件激活补丁、游戏外挂、系统美化包或未签名内核/驱动安装教程中隐瞒安全后果，以“解除系统限制”“允许加载补丁或第三方驱动”为由，诱导受害者重启进入 `recoveryOS` 恢复环境关闭 `SIP` 或将启动安全性下调至宽松模式。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：信任缓存校验失效与平台特权（Platform Privileges）边界瓦解

* **行为序列与强迫交互**：
  1. 正常情况下，每当二进制运行（无论是拉起新进程还是将可执行代码映射至现有进程），内核会提取并计算其代码目录哈希：
     - 仅当哈希命中信任缓存时，为该二进制创建的可执行内存映射才会被授予**平台特权（platform privileges）**——即允许携带任意权利（entitlement）且无需进一步验证签名真实性即可执行；
     - 相对地，非平台二进制（如经过公证的第三方代码）必须具备有效证书链，且其可持有的权利严格受限于 Apple Developer Program 签发的签名描述文件（signing profile）；
     - 此外，随系统外部独立分发的平台工具栈（如 `Xcode` 及开发工具链）虽不带 `platform identifier`，但在 Apple Silicon Mac 与 T2 Mac 上仍获准以平台特权运行，不受静态信任缓存版本吊销限制；而诊断磁盘镜像等个性化镜像与软件更新中的 `update brain` 则通过经固件个性化签名或全局签名验证的**可加载信任缓存（`loadable trust caches`）**在运行时获得平台特权。
  2. 一旦受害者受社工诱导关闭 `SIP` 并切入宽松安全启动策略，静态信任缓存对 `SSV` 内系统二进制哈希的硬性强制执行即告失效，不仅文件系统只读完整性防护崩溃，连带阻断未签名/篡改系统 `Mach-O` 注入及旧版合法签名二进制回滚利用的底层信任根亦同步瓦解。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高权限二进制替换、任意 Entitlements 越权与端侧防线失守

* **行为序列与强迫交互**：
  1. 在 `SIP` 与信任缓存双重防线被受害者手动解除后，恶意程序或攻击载荷得以注入系统级进程、替换高权限系统二进制或加载未经约束的可执行映射，规避常规代码签名与版本锁定核验。
  2. 这使攻击者无需攻破内核即可在持久层获得高权限驻留与敏感数据访问能力，并将单一权限诱导的后果扩大至全系统信任链崩塌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trust caches - Apple Support](https://support.apple.com/guide/security-pdf/trust-caches-sec7d38fbf97/web)
