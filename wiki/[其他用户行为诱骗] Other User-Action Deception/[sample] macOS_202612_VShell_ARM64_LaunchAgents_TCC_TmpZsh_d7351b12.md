# [sample] macOS_202612_VShell_ARM64_LaunchAgents_TCC_TmpZsh_d7351b12（macOS ARM64 VShell Go 远控后门：LaunchAgents 双持久化、调试探测与 /tmp/zsh 隐匿实样）

* **攻击类型**：远控木马与持久化后门（macOS Backdoor / RAT） · 基于 Go 语言构建的 Apple Silicon `ARM64` 远控植入体（`LaunchAgents`/`LaunchDaemons` 持久化配置、`/tmp/zsh` 交互式 Shell 与调试环境探测）
* **活跃时间与地区**：2026-12-06 首次捕获（MalwareBazaar 实时样本池入库，情报标签 `arm64, Mach-O, macho, macOS, op-2026-023, VShell`） · 具体受害地区、感染数量与涉案损失未在公开样本档案中披露
* **涉事软件与样本**：
  * **伪装载体**：独立裸 ARM64 Mach-O 可执行文件（原始交付文件名 `vshell_47_100_183_95_m64_d7351b123902.macho`，实测体积 `7,495,858` 字节，无 `.dmg`/`.pkg`/`.app` 包装壳）
  * **恶意家族**：`VShell-macOS-Backdoor`
  * **代码签名**：`Ad-Hoc` 临时签名（`signing_id = a.out`，无 Apple 开发者证书链，`entitlements = []`）
  * **关联网络与路径指标**：原始文件名指示回连节点 IP `47[.]100[.]183[.]95`；二进制内嵌持久化路径 `/Library/LaunchAgents/`、`/Library/LaunchDaemons/` 及临时载荷/Shell 路径 `/tmp/.%s`、`/tmp/zsh`、`/tmp/bash`、`/tmp/sh`、`DYLD_INSERT_LIBRARIES=%s`
  * **SHA-256 哈希**：
    * 解包 Mach-O 实样：`d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell-macOS-Backdoor_d7351b123902_d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell-macOS-Backdoor_d7351b123902f7fc.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部渠道投放与裸 ARM64 二进制落地

* **行为序列与强迫交互**：
  1. 本样本为直接落盘的 7.49 MB Apple Silicon `ARM64` Mach-O 可执行文件（`vshell_47_100_183_95_m64_d7351b123902.macho`），包内不含诱饵文档、浏览器引导页或安装器界面。
  2. 根据原样本档案记录，此类 `VShell` 远控植入体在野通常借助钓鱼下载、终端命令诱骗（ClickFix）或前置轻量加载器投放至目标 Mac，并在剥离隔离属性后启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本独立载荷对应的外部投递诱骗话术（二进制自身无 GUI、无 `NSAlert`/`osascript` 弹窗代码面）。

#### 阶段 2：Ad-Hoc 临时签名、符号混淆与运行环境探测

* **行为序列与强迫交互**：
  1. 二进制采用 `Ad-Hoc` 签名且保留默认标识符 `a.out`（无合法开发者身份），满足 Apple Silicon 对 Mach-O 可执行文件的基本代码签名格式要求。
  2. 编译期对 Go 业务符号实施随机化命名混淆（共 11,199 条符号，如 `_HkppQ3m7XG.rk9gtcC5`、`_Sn6U1S8AoU.(*oXbbPTK).SystemLogger`、`_zO_Gr3On.(*JDlXKCRU).SystemTime`），且全文件可打印字符率仅 `0.151`，无明文 C2 域名或端口配置。
  3. 导入 `_ptrace`、`_sysctl` 与 `_sysctlbyname` 接口，用于在执行初期探测调试器/注入环境及采集宿主机系统属性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台无界面执行）。

#### 阶段 3：双自启动目录持久化与 `/tmp` 隐匿 Shell 派生

* **行为序列与强迫交互**：
  1. 二进制明文包含 `/Library/LaunchAgents/` 与 `/Library/LaunchDaemons/` 两条系统持久化目录路径，并伴随 `"Service Install Success"` 状态字符串，对应配置用户态代理或系统级守护进程开机自启。
  2. 同时在二进制字符串段保留 `/tmp/.%s` 隐藏状态/临时文件模板及 `/tmp/zsh`、`/tmp/bash`、`/tmp/sh`、`/tmp/busybox` 路径，配合 `_execve` 系统调用派生交互式 Shell 或子进程任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密信道远控通信（家族行为边界与实证界定）

* **行为序列与强迫交互**：
  1. 样本链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`（含 `kSecTrustSettingsPolicy` / `kSecTrustSettingsResult`）及 `/usr/lib/libresolv.9.dylib`，结合原始文件名 `vshell_47_100_183_95_m64...`，印证其具备依托加密传输与云端中转节点建立远控信道的能力。
  2. **静态核验边界说明**：原旧档案中曾提及 `TCC` 探测与浏览器 `Cookies` 窃取及 `hxxp://nginx[.]com/` 等指标；经对本地落盘二进制字节核验，`TCC` 字串未在样本中出现，`Cookies`/`SetCookies` 实为 Go `net/http` 标准库符号，`nginx[.]com`/`nginx[.]org` 为内置测试/库字符串噪声，真实 C2 载荷配置在静态条件下经加密/混淆隐藏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ARM64 Mach-O 结构与签名特征（实样 `7,495,858` 字节）**：
  * 头部魔数 `cffaedfe 0c000001`（64 位 `arm64` `MH_EXECUTE`，`ncmds=16`），采用 `Ad-Hoc` 签名，未声明任何 `Entitlements` 与开发者证书：
    ```text
    CodeDirectory signing_id: a.out (adhoc=true, certs=[], entitlements=[])
    Linked Libraries:
      /usr/lib/dyld
      /usr/lib/libSystem.B.dylib
      /usr/lib/libresolv.9.dylib
      /System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation
      /System/Library/Frameworks/Security.framework/Versions/A/Security
    ```
* **关键系统调用、混淆 Go 符号与持久化/Shell 路径锚点**：
  * 从符号表及二进制字符串段直接提取以下核心对抗与持久化指标：
    ```text
    // 系统进程与环境探测符号
    _execve    _ptrace    _sysctl    _sysctlbyname

    // 混淆后的 Go 符号示例（全量 11,199 符号）
    _HkppQ3m7XG.rk9gtcC5
    _Sn6U1S8AoU.(*oXbbPTK).SystemLogger
    _zO_Gr3On.(*JDlXKCRU).SystemTime

    // 持久化与 /tmp 隐藏路径明文锚点
    /Library/LaunchAgents/
    /Library/LaunchDaemons/
    /tmp/.%s
    /tmp/zsh
    /tmp/bash
    /tmp/sh
    DYLD_INSERT_LIBRARIES=%s
    Service Install Success
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案依据原样本分析档案及本地落盘 Mach-O 实样静态核验整理）。
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（原始文件名：`vshell_47_100_183_95_m64_d7351b123902.macho`，标签：`arm64, Mach-O, macho, macOS, op-2026-023, VShell`）
  * 完整 SHA-256：`d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell-macOS-Backdoor_d7351b123902_d7351b123902f7fc11a8823e2847707b199f5ae915f24a774cdb3d4a4b9a5ffe.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell-macOS-Backdoor_d7351b123902f7fc.macho`
