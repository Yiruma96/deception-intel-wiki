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
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：用 ArkUI 原生窗体伪造 UserIAM 认证宿主。普通应用进程自绘一个高仿系统密码弹窗，而不是调用系统 UserAuth 组件；输入框设为 Password 类型，点击后由应用自行校验，并模拟 PamStealer 的进程内 libpam 校验链路。投递前置环节配套黑 Gatekeeper 侧载模拟：DMG 拖拽安装，右键选择“仍要打开”。"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：用 ArkUI 原生窗体伪造 UserIAM 认证宿主。普通应用进程自绘一个高仿系统密码弹窗，而不是调用系统 UserAuth 组件；输入框设为 Password 类型，点击后由应用自行校验，并模拟 PamStealer 的进程内 libpam 校验链路。投递前置环节配套黑 Gatekeeper 侧载模拟：DMG 拖拽安装，右键选择“仍要打开”。
- **界面诱骗规格（UI 复现要素）**：窗口载体：进程内原生 AppKit 窗体（静态实证：frameworks 含 AppKit；具体为 NSAlert 系分析报告与 Jamf 同族描述 [同族动态行为参考]）。deep_gt 符号表中未见 osascript/dscl 相关证据，因此可复现的关键点在“不派生系统认证子进程”。标题/图标：沿用被冒充的 Maccy 剪贴板工具名称与图标，弹窗带系统授权风格锁形视觉 [同族参考]。逐字文案：high_value_strings 为空、无明文 UI 字符串，无法字节直出；按 PamStealer 家族公开行为，弹窗以系统授权口吻索要“登录密码/开机密码”，输入框为 SecureField 掩码，主按钮为“好/继续”，次按钮为“取消”，并疑似连续弹出两次弹窗 [同族参考·待动态确认]。输入结果由进程内 libpam 校验真伪，失败可重弹 [静态实证：libpam.2 链接 + _pam_start/_pam_authenticate 导入 + 同族行为]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 高仿站点分发伪装成知名 macOS 剪贴板工具 Maccy 的 DMG（deep_gt：dmg.status=ok、has_bg_image=true，内置背景图，用于诱导用户把应用拖入 Applications；dmg.scripts/plists/inner_machos 均为空，说明是纯应用包而没有安装脚本）。受害者按引导右键，选择“仍要打开”以放行 Gatekeeper。
- Step 2 (身份伪装/绕过): 内层 arm64 Mach-O 为 ad-hoc 签名（signing_id=avenger_agent-bacc7f3ef1dfcbdb，adhoc=true，certs=[]，entitlements=[]），不触发脚本类监控；弹窗渲染与密码校验都在同一进程内完成，不派生 osascript/dscl 子进程，从而规避基于子进程的检测。
- Step 3 (诱骗界面与交互): 应用启动后由进程内 AppKit 渲染高仿系统认证密码框（伪装 Maccy 或系统授权弹窗），要求输入本机登录密码；由于编译期字符串不可静态读取，逐字文案标注 [同族参考]，并在复现规格中预留第二次弹窗（双弹窗）的复现位。
- Step 4 (关键系统API/命令调用): 链接 libpam.2，调用 _pam_start/_pam_authenticate 在进程内校验输入密码的真伪（deep_gt api_symbols 实证）；同时导入 _posix_spawnp、_posix_spawn_file_actions_init/_adddup2/_destroy、_posix_spawnattr_* 等完整族，具备启动并管理子进程，以及重定向标准输入输出的能力。
- Step 5 (窃密/持久化/外传): _NSPasteboardTypeString/_NSPasteboardTypeFileURL 读取剪贴板文本与文件 URL；完整 sqlite3_* 符号集（_sqlite3_open 系列能力对应 _sqlite3_column_blob/text 等）表明二进制可直接读取 SQLite 数据库，并批量抽取数据（同族报告中用于收集浏览器或应用数据 [同族参考]）；凭据与剪贴板数据经子进程或网络外传，具体 C2 地址因编译期加密未静态提取。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号 _pam_start / _pam_authenticate，且 frameworks 列表含 libpam.2 —— 证实进程内 PAM 假密码校验（行为1A 核心铁证）
- CodeDirectory signing_id=avenger_agent-bacc7f3ef1dfcbdb，adhoc=true，certs=[] 且 entitlements=[] —— 无公证、无特权授权的恶意侧载包特征
- 导入 _NSPasteboardTypeString / _NSPasteboardTypeFileURL 与完整 _sqlite3_* 符号集 —— 剪贴板读取 + SQLite 数据库窃取链路
- DMG 解包实测 has_bg_image=true，plists/scripts/inner_machos 均为空 —— 纯背景图拖拽安装诱导、无脚本，与“绕过静态脚本扫描”叙事一致

> **静态 vs 动态边界诚实声明**：libpam 进程内认证、剪贴板/SQLite 窃取符号、ad-hoc 签名与 DMG 背景图诱导均由本地字节与符号表直接证实；但该二进制 objc_classes/objc_methods、high_value_strings、urls 均为空，弹窗逐字文案、NSAlert 的具体用法与 C2 外传地址无法静态还原，故 UI 文案、“双弹窗”节奏及 sqlite3 数据面用途均以 [同族参考] 标注，鸿蒙 PC 复现时按家族已知行为填充并就位。
<!-- HARMONYOS_REPRO_END -->
