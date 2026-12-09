# [事件] OBTS v7剖析macOS PackageKit框架（system_installd）继承特权与PKShoveInstallOperation缺陷致Root提权及全量TCC绕过案

* **攻击类型**：macOS 系统安装框架提权与保护绕过（Root LPE / SIP Bypass / Full TCC Bypass） / `PackageKit` 可继承特权滥用与 `PKCoreShove` 路径竞态及文件标志位篡改
* **活跃时间与地区**：2022–2024 年多轮攻防演化（2024 年 10 月 Objective by the Sea v7 演讲《Endless Exploits: The Saga of a macOS Vulnerability Struck Nine Times》全面披露，作者 Mickey Jin `@patch1t`，覆盖 macOS 12.3 至 14.4+ 连续九次绕过与修补历程） · 全球 macOS 终端 · 定量指标：单一机制缺陷累计触发 9 个关联 CVE 修复（`CVE-2022-26688`、`CVE-2022-32900`、`CVE-2022-23497`、`CVE-2023-27962`、`CVE-2023-35864`（大纲处亦记为 `CVE-2023-38564`）、`CVE-2023-42853`、`CVE-2024-23275`、`CVE-2024-27885`、`CVE-2024-44178`，并提及 1 项演讲时仍未公开的在研变体；研究者个人累计向 Apple 上报逾 40 个 `PackageKit` 漏洞）；原文未披露在野实际感染数量
* **涉事软件与样本**：受影响系统框架与服务：`PackageKit.framework`、`system_installd`（专职处理 Apple 签名 PKG，持有 `com.apple.rootless.install.heritable` 可继承特权，赋予服务及全部子进程更新 SIP 保护路径的 `CS_INSTALLER` 能力）、`installd`（处理第三方与未签名 PKG，以 `root` 运行）、`shove` 工具（`PKShoveInstallOperation` / `PKCoreShove`）、`PKInstallSandboxManager`；关联安装载体与演示应用：Apple 官方签名安装包（如演示中提及的 `PageEndNotes.pkg`）、用户可控挂载 DMG 磁盘映像；涉及保护配置与文件标志：SIP（`/System/Library/Sandbox/rootless.conf`、`SF_RESTRICTED`、`SF_NOUNLINK`）、全局 TCC（`/Library/Application Support/com.apple.TCC/TCC.db`）；无关联本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助可控安装包与磁盘映像激活 `system_installd` 安装流

* **行为序列与强迫交互**：
  1. `PackageKit` 框架中的 `installd` 与 `system_installd` 均以 `root` 权限运行；其中处理 Apple 签名 PKG 的 `system_installd` 携带高危可继承权限 `com.apple.rootless.install.heritable`，会向自身及其派生的 `shove` 等子进程下放修改系统完整性保护（SIP）路径的 `CS_INSTALLER` 能力。
  2. 本地低权限进程通过创建并挂载可控 DMG 磁盘映像作为安装目标卷，并调用合法 Apple 签名 PKG 启动安装，诱使高特权服务进入 `PKRunPackageScriptInstallOperation` → `PKExtractInstallOperation` → `PKShoveInstallOperation` 核心处理路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用非根卷镜像隔离缺失与信任校验缺陷保留 `CS_INSTALLER` 权限

* **行为序列与强迫交互**：
  1. 当安装目标指向外部挂载的 DMG 卷时，受限于磁盘映像上的受限文件标志（restricted flags）无法提供与系统根卷同等的 SIP 强保护，安装沙箱仓库（`.PKInstallSandboxManager-SystemSoftware`）面临被低权进程操控或替换的风险。
  2. 围绕沙箱及载荷可信性校验，研究人员连续发现多轮补丁绕过路径：包括早期直接利用 `PKCoreShove` 文件重链接（`CVE-2022-26688`）、利用中间非受限路径符号链接越权覆盖（`CVE-2022-32900`）、在调用 `rootless_check_trusted` 之前完成沙箱路径替换与同设备标识伪造（`CVE-2022-23497`）、官方误将受 SIP 保护的 `shove` 二进制自身路径作为受信任判据导致条件恒真（`CVE-2023-27962`），以及利用先挂载创建目录再卸载并重挂 DMG 切换底层卷属的竞态（`CVE-2023-35864`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：符号链接中间节点竞态清除系统核心目录保护标志

* **行为序列与强迫交互**：
  1. 在 Apple 收紧直接写入路径后，研究揭示仍可针对 `PKCoreShove` 解析目标路径后的打开方式展开攻击（`CVE-2023-42853`、`CVE-2024-23275`）：由于服务端在验证或打开解析后的目标路径时仅配置了不跟随末端符号链接的 `O_NOFOLLOW`，而未阻止中间父目录存在符号链接（缺少 `O_NOFOLLOW_ANY`），攻击者可在 `shove` 运行瞬间切换中间目录符号链接指向受保护的系统目录。
  2. 具备 `CS_INSTALLER` 特权的 `shove` 在执行文件迁移与属性清理时，可被间接引导清除 `/Library/Apple` 的 `SF_RESTRICTED` 标志或 `/Library/Application Support` 的 `SF_NOUNLINK` 不可删除/挂载限制标志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：覆盖全局 TCC 数据库实现全量绕过与 Apple 纵深修补

* **行为序列与强迫交互**：
  1. 一旦 `/Library/Application Support` 的 `SF_NOUNLINK` 系统标志被剥离，攻击者即可向该关键路径挂载自定义 DMG 映像并在其中放置伪造的 `com.apple.TCC/TCC.db`，在不触发任何系统授权弹窗的情况下瓦解全机隐私隔离并达成 Root 级持久化修改。
  2. 面对连续绕过，Apple 于 macOS 13.5 采纳建议将非根卷的安装路由回不具备 SIP 特权的 `installd` 处理，并于 macOS 14.4 为 `PKCoreShove` 增补可信路径验证与全路径无符号链接打开标志，但研究者指出静默修补与复杂路径边界仍存在潜在变体风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`PKCoreShove` 递归覆盖机制与安装沙箱分布**：`PKShoveInstallOperation` 并非简单的文件系统移动，而是通过 `-[PKCoreShove shoveOneLevel:dest:]` 递归调用 `_relinkFile` 与 `_propagateFileModification` 处理文件、目录与符号链接属性；同时 `-[PKInstallSandboxManager _sandboxRepositoryForDestination:forSystemSoftware:create:error:]` 在系统根卷与外部目标卷上分别采用不同的沙箱仓库位置，构成多轮卷挂载与路径切换漏洞的核心根因。
* **macOS 14.4 防御性修补实现（`CVE-2024-23275` 补丁核心）**：Apple 在 `-[PKCoreShove shoveOneLevel:dest:]` 中引入 `PKSIPTrustedPath` 与 `PKSIPFullyProtected` 双重验证，当检测到当前进程具备 SIP 修改能力且原始目标符号链接不受信任时，强制向 `open()` 传入 `O_NOFOLLOW_ANY`（`0x20020004`）以彻底禁止路径中任意层级出现符号链接：
```objc
if (PKSIPCurrentProcessCanModifySystemIntegrityProtectionFiles()) {
    if (!PKSIPTrustedPath(orig_dest, 5) || !PKSIPFullyProtected(orig_dest_fd)) {
        open_flags = 0x20020004; // O_NOFOLLOW_ANY, no symlinks allowed in the path
    }
}
resolved_dst_fd = open(resolved_dst, open_flags);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Endless Exploits: PackageKit Framework SIP & TCC Bypass - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_mJin.pdf)
