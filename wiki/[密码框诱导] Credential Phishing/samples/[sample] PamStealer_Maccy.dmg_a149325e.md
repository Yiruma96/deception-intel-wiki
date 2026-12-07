---
sha256: a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44
family: "PamStealer"
package: "Maccy.dmg / Maccy"
app_name: "Maccy (spoofed)"
track: 密码框诱导
source: Objective-See / Jamf Threat Labs
first_seen: "2026-07"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者从高仿网站下载伪装为知名 macOS 剪贴板工具 Maccy 的恶意 DMG 并按引导放行后，进程内直接用原生 NSAlert 渲染假系统认证密码框，并调用 libpam（pam_authenticate）在进程内校验开机密码真伪，彻底绕过 osascript 与 dscl 子进程监控。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\PamStealer.zip"
sample_on_disk: true
platform: macOS
source_pool: local_objective_see
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 滥用TestFlight与企业签名分发假Web3钱包及macOS_PamStealer双弹窗窃密.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 滥用TestFlight与企业签名分发假Web3钱包及macOS_PamStealer双弹窗窃密.md"
deception_subtype: ui_fake_password_modal
attack_surface: ["macos_spoofed_app_dmg_distribution", "security_framework_linkage"]
coercion_mechanisms: ["spoofed_maccy_clipboard_app_lure", "unverified_fake_password_prompt"]
evasion_techniques: ["nested_zlib_compressed_payload", "minimal_imported_symbols"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [深度样本剖析] PamStealer / `Maccy.dmg`（`a149325ec777` · 原生 `NSAlert` × `libpam` 无子进程口令校验实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[PamStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/PamStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PamStealer.zip`)

> **§4.4 界面诱骗一句话自检**：受害者误入仿冒开源剪贴板工具 `Maccy` 的钓鱼下载站并安装恶意磁盘映像 `Maccy.dmg` 后，木马主程序绕过 `osascript`，在自身进程内直接调用原生 AppKit `NSAlert` 渲染高仿系统密码弹窗，并通过动态链接 `libpam`（`pam_authenticate`）完成零子进程（无 `dscl` / `sudo` 派生）的本机口令真伪校验，校验通过后静默提取钥匙串与加密资产。

## 一、基础身份与静态指纹（实测 Objective-See 标杆 `M1A-04`）

- **归档 SHA-256**：`a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44`（[Objective-See](https://objective-see.org/malware.html)）
- **载体结构**：
  - `PamStealer/Maccy.dmg`（`307,332` B，UDIF 解压后 `1,525,760` B，伪装 macOS 热门开源剪贴板软件 `Maccy`）
  - `PamStealer/Maccy`（`942,880` B，ad-hoc 自签名 Rust Mach-O 可执行体）
- **核心对抗创新（双“零子进程”隐匿）**：
  1. **零 `osascript` 弹窗**：直接通过 AppKit `NSAlert` 渲染系统风格认证框，规避一切监控 `osascript` 命令行参数的传统规则；
  2. **零 `dscl` 进程口令校验**：实测符号表命中 **`libpam`**、**`pam_authenticate`** 与 **`SecItemCopyMatching`**——相比 AMOS / Banshee / MacSync 必须派生 `dscl . authonly` 子进程暴露在进程审计日志中，`PamStealer` 直接在当前进程内存里调用 macOS 原生 Pluggable Authentication Modules（`libpam`）做本地密码真伪测试，输错立即原位重弹，直至拿到真实管理员开机口令！

## 二、端侧四阶段交互行为链

1. **高仿开源工具下载站投毒**：借搜索引擎广告伪造 `maccyapp.com` 等高仿站诱导下载 `Maccy.dmg`（无正规 Apple 公证签名）。
2. **DMG 视觉向导绕过 Gatekeeper**：打开 `Maccy.dmg` 呈现伪装安装引导（含编译型 `.scpt` / JXA 二段变体），诱导用户右键打开或经隐私设置“仍要打开”放行。
3. **进程内原生 `NSAlert` + `libpam` 死循环逼密**：冷启动无主业务功能或极简占位，直接拉起高仿系统设置密码框，以 `pam_authenticate` 在进程内校验输入密码，输错或取消即在 1 秒内循环重弹。
4. **钥匙串与加密钱包收割**：密码验真后调用 `SecItemCopyMatching` 解锁读取 `login.keychain-db`、浏览器密码及桌面钱包数据。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据与防误报红线

- **同时突破 `osascript` 与 `dscl` 双盲区**：证明端侧检测绝不能绑定单一命令行特征（`osascript` 或 `dscl`）；必须将 **「非系统 `UserIAM`/`SecurityAgent` 进程弹出密码输入框 + 无取消按钮/输错循环重弹」** 与 **「非授权三方 ad-hoc 二进制链接调用 `libpam` / `pam_authenticate`」** 联合作为高敏阻断判据。
- **良性对照防误报红线（对照 `KeePassXC` / `Cryptomator`）**：合法密码管理器或加密盘只在用户主动打开 `.kdbx` 密码库时弹出**标注自身应用名与库路径的自有主密码框**，绝不冒充系统密码认证，也绝不调用 `libpam` 去验证用户的操作系统开机登录口令！

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可执行体仅暴露 Security[.]framework 路径与 pthread 符号，内层 DMG 为 zlib 压缩流，均无假弹窗文案等明文 UI 文本，SG 文本层缺乏可判定证据，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//PamStealer.zip)

**实证复核摘要**：归档以 PamStealer.zip 命名，内含名为 Maccy 的 942,880 字节 64 位 Mach-O 与 307,332 字节 zlib 压缩成员；可执行体仅可见 Security[.]framework 与 pthread 互斥符号，原报告宣称的 `libpam`/`pam_authenticate`/`SecItemCopyMatching` 命中在 ground_truth 中并不存在，需回撤或降级。内层 `Maccy.dmg` 为压缩流，无法静态验证 UDIF 结构及所谓 1,525,760 字节解压体积。样本确为以 Maccy 命名的可疑分发归档，但其进程内假密码框与钥匙串收割链路目前只能作为家族归因，不能作为字节实证。

**本地磁盘实测证据锚点**：
- 归档 `PamStealer.zip` 834,233 字节，SHA-256 `a149325e...` 与 MD 一致；解包共 3 个成员（Maccy、Maccy.dmg、readme.txt）。
- 内层 `PamStealer/Maccy` 为 942,880 字节 64 位 Mach-O（magic `cffaedfe`），行为命中仅 `Security[.]framework` 路径与 `pthread_mutexattr_*` 符号，未见 `pam_authenticate`/`SecItemCopyMatching` 字样。
- `PamStealer/Maccy.dmg` 307,332 字节，magic `78da6360` 为 zlib 压缩流，未解包，无 URL、证书或行为命中。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称符号表命中 `libpam`、`pam_authenticate`、`SecItemCopyMatching`，ground_truth 行为命中仅 `Security[.]framework` 路径与 `pthread_mutexattr_*` 符号，前述关键符号均不存在。
- 原报告称 `Maccy.dmg` 为 UDIF 且解压后 1,525,760 字节，实测该成员 magic `78da6360` 为 zlib 压缩流且未被解包，UDIF 结构与体积无法验证。
- 原报告称 `Maccy` 为 ad-hoc 自签名 Rust 可执行体，ground_truth 证书列表为空，签名/公证状态与实现语言归因均无法由字节确认。
<!-- CLAUDE_AUDIT_END -->
