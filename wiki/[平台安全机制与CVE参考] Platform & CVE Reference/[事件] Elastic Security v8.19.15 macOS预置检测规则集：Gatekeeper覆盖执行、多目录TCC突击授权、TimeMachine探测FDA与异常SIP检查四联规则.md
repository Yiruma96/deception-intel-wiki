# [事件] Elastic Security v8.19.15 macOS预置检测规则集：Gatekeeper覆盖执行、多目录TCC突击授权、TimeMachine探测FDA与异常SIP检查四联规则

* **攻击类型**：macOS 端侧防御绕过与高危权限探测/诱导（Gatekeeper 覆盖执行、多目录 TCC 连续授权诱导、TimeMachine plist 试探完全磁盘访问权 FDA、异常 `csrutil` 探测系统完整性保护 SIP）
* **活跃时间与地区**：Elastic Security `8.19` 分支 Fleet 集成 `Prebuilt Security Detection Rules` Update v8.19.15 收录发布（文档正文未标注具体发布年月日，旧档归档时间为 2026-12） · 全球 macOS 终端环境 · 原文为检测规则更新汇总，未披露单一事件感染量、发案数或涉案金额
* **涉事软件与样本**：
  * **核心四联行为规则（Elastic Security v8.19.15）**：
    1. `Gatekeeper Override and Execution`（状态：`new`，版本：`1`）
    2. `Suspicious TCC Access Granted for User Folders`（状态：`new`，版本：`2`）
    3. `Full Disk Access Permission Check`（状态：`new`，版本：`1`）
    4. `Suspicious SIP Check by macOS Application`（状态：`new`，版本：`1`）
  * **涉事系统机制、敏感路径与指令**：macOS Gatekeeper、TCC（Transparency, Consent, and Control，涵盖 `Desktop`、`Downloads`、`Documents` 用户目录）、完全磁盘访问权限（Full Disk Access / FDA）试探目标 `/Library/Preferences/com.apple.TimeMachine.plist`、系统完整性保护（System Integrity Protection / SIP）检查工具 `csrutil`（同批次关联规则亦覆盖 `osascript` 凭据弹窗 `Prompt for Credentials with Osascript`、`sshd` 本地 SCP 自动加入 FDA 列表绕过隐私控制 `Potential Privacy Control Bypass via Localhost Secure Copy` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

*(注：本篇信源为 Elastic Security v8.19.15 预置检测规则官方摘要文档，以下各阶段严格依据该四联规则所刻画的 macOS 恶意软件端侧权限绕过与诱导序列还原。)*

#### 阶段 1：诱导覆盖 Gatekeeper 拦截并从可疑目录启动执行

* **行为序列与强迫交互**：
  1. 攻击者通过互联网向 macOS 终端投递未经苹果安全控制信任或未公证的恶意软件二进制文件。
  2. 恶意程序通过社会工程学或手动放行指引促使终端用户覆盖（Override）macOS Gatekeeper 安全拦截机制。
  3. 在 Gatekeeper 被覆盖放行后，系统或用户随即将同一二进制文件从可疑目录（如下载或临时位置）直接启动执行，从而绕过苹果默认的应用签名与来源校验防线（对应规则 `Gatekeeper Override and Execution`，Status: `new`，Version: `1`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：异常调用 `csrutil` 探测系统完整性保护（SIP）环境

* **行为序列与强迫交互**：
  1. 落地执行后的 macOS 应用程序在正式展开后续恶意行为前，异常调用系统工具 `csrutil` 查询主机系统完整性保护（System Integrity Protection, SIP）的当前开启状态（对应规则 `Suspicious SIP Check by macOS Application`，Status: `new`，Version: `1`）。
  2. 根据 Elastic 规则说明，虽然检查 SIP 状态本身并非直接破坏操作，但普通应用调用 `csrutil` 高度指示恶意软件正在校验自身是否运行在虚拟机或受保护的沙箱分析环境中，以决定是否继续释放载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：访问 `com.apple.TimeMachine.plist` 探测完全磁盘访问权（FDA）

* **行为序列与强迫交互**：
  1. 恶意进程尝试探测读取系统敏感偏好设置文件 `/Library/Preferences/com.apple.TimeMachine.plist`（对应规则 `Full Disk Access Permission Check`，Status: `new`，Version: `1`）。
  2. 信息窃密类恶意软件常通过读取该文件来试探并确认自身是否已经获得了完全磁盘访问权限（Full Disk Access, FDA）——一旦具备 FDA 权限，进程即可无限制访问用户设备上的各类高敏数据（同批规则另指出恶意软件也可能滥用 `scp` 通过 `localhost` 复制文件并利用 `sshd` 自动加入 FDA 授权列表绕过隐私控制）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：短时间连续诱导授予多用户目录 TCC 访问权限以窃密外传

* **行为序列与强迫交互**：
  1. 若尚未取得全局高危磁盘访问权，恶意信息窃密软件（Information Stealers）会主动向用户连续弹出系统权限请求框，诱导受害者交互点击授权。
  2. 应用在极短时间内连续获得针对 `Desktop`（桌面）、`Downloads`（下载）与 `Documents`（文稿）等多个敏感用户目录的 TCC 访问授权（对应规则 `Suspicious TCC Access Granted for User Folders`，Status: `new`，Version: `2`），为后续批量扫描并外传本地敏感文件奠定权限基础（同批更新的 `osascript` 凭据弹窗规则 `Prompt for Credentials with Osascript` 亦覆盖恶意脚本通过标准输入弹框诱骗用户输入密码凭据的场景）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **四联高危行为检测原语与目标特征（来源：Elastic Security v8.19.15 Prebuilt Security Detection Rules）**：
  1. **Gatekeeper 覆盖与紧随执行（`Gatekeeper Override and Execution` | `new` v1）**：监测 Gatekeeper 防护状态被人为覆盖后，同一二进制紧接着从互联网下载或可疑非常规路径被拉起执行的因果链。
  2. **多目录 TCC 突击授权（`Suspicious TCC Access Granted for User Folders` | `new` v2）**：监测同一进程在短时间窗口内连续获取 `Desktop`、`Downloads`、`Documents` 等多个用户隐私目录 TCC 授权的异常聚集行为。
  3. **FDA 权限试探探针（`Full Disk Access Permission Check` | `new` v1）**：监测进程对特征文件 `/Library/Preferences/com.apple.TimeMachine.plist` 的异常访问行为，作为判断进程是否试探或利用 FDA（Full Disk Access）权限的稳定探针。
  4. **异常 SIP 状态枚举（`Suspicious SIP Check by macOS Application` | `new` v1）**：监测 macOS 应用程序异常调用 `csrutil` 检查 SIP 保护状态的反分析与环境探测行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://www.elastic.co/guide/en/security/8.19/prebuilt-rule-8-19-15-prebuilt-rules-8-19-15-summary.html](https://www.elastic.co/guide/en/security/8.19/prebuilt-rule-8-19-15-prebuilt-rules-8-19-15-summary.html)
