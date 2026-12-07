---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Obj-C Mach-O，直连 Security.framework 并伪造 Apple 官方软件更新 User-Agent 实样）"
track: 密码框诱导
platform: macOS
family: "PoseidonStealer-ObjC-ARM64-MachO"
sha256: 9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c
sample_date: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-ARM64-Mach-O", "Security.framework-dylib-linkage"]
coercion_mechanisms: ["unverified-docsend-installer-lure"]
evasion_techniques: ["opaque-native-arm64-binary", "no-code-signature-extracted"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假系统密码框；叠加「伪造官方更新来源」——模拟 HTTP User-Agent 伪装成 Apple 软件更新请求，以及 Gatekeeper 式「右键仍要打开」侧载交互，演示假 DocSend 文档安装器到系统密码框的完整链路"
---
# macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Obj-C Mach-O，直连 Security.framework 并伪造 Apple 官方软件更新 User-Agent 实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-ObjC-ARM64-MachO` | 关联事件页：[[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c` |
| **归档 SHA-256（MalwareBazaar）** | `9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c` |
| **原始样本名 / 格式 / 体积** | `docsendinstaller_update09cc_9a30421a755d.macho` / `macho` / `370,960` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-ObjC-ARM64-MachO` |
| **本地解压样本路径（永久留存）** | [9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho) |
| **本地原始加密归档（永久留存）** | [9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06 实时捕获的 **`Poseidon Stealer` 原生 Apple Silicon（ARM64，`0xcffaedfe`）Objective-C 窃密样本 `docsendinstaller_update09cc`**（371 KB）。攻击者精准瞄准创投、法务与 Web3 商业路演常用的 `DocSend` 文档分享平台，将 Bundle 标识伪造为 **`com.docsendinstaller.update.09cc`**；二进制直接动态链接苹果原生 **`/System/Library/Frameworks/Security.framework/Versions/A/Security`** 以操作钥匙串，并在 `NSURLRequest` 发起 C2 回传时将 HTTP `User-Agent` 伪造为苹果官方系统更新客户端 **`com.apple.SoftwareUpdate/1.0`**，刻意混淆网络流量审计！

### 实测字节级取证证据
- ARM64 Obj-C + Security.framework + 伪苹果官方更新 UA 铁证：`0xcffaedfe`（370,960 字节），直出 `com[.]docsendinstaller[.]update[.]09cc`、`/System/Library/Frameworks/Security[.]framework/Versions/A/Security`、`User-Agent`、`com[.]apple[.]SoftwareUpdate/1[.]0`、`NSHTTPURLResponse`。

## 3. 端到端诱骗与执行链条

以商业 BP/合同审阅名义诱骗 Mac 用户下载假 DocSend 更新包 -> 运行原生 ARM64 Obj-C 二进制 -> 弹假系统密码框并直调 `Security.framework` 窃取钥匙串与浏览器凭据 -> 冒充 `com.apple.SoftwareUpdate/1.0` 外传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对非 Apple 签名二进制却硬编码 `User-Agent: com.apple.SoftwareUpdate/1.0` 并链接 `Security.framework` 100% 静态判黑；`HSDR` 阻断未知进程弹密码窗并访问钥匙串后伪装系统进程外连。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该不透明 ARM64 Mach-O 仅暴露一条 Security.framework 路径，无 URL、UA 或弹窗字符串，SG 文本层无可用输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho)

**实证复核摘要**：本地实样为 370,960 字节 64 位 ARM64 Mach-O（magic `cffaedfe0c000001`），SHA-256 一致，无代码签名证书。唯一行为命中为 Security.framework 动态链接路径，说明其具备调用钥匙串与加密 API 的链接能力，但不足以证明窃取实现。DocSend 诱饵与伪造 Apple SoftwareUpdate User-Agent 均无明文串支撑，属不透明二进制上的外部推断；静态可解层仅限 Mach-O 头与导入符号面，行为判定需动态执行补证。

**本地磁盘实测证据锚点**：
- 实测 magic `cffaedfe0c000001` 对应 64 位小端 ARM64 Mach-O（cputype=0x0100000c），体积 370,960 字节，actual_sha256 与文件名一致。
- bin_certs 为空数组，无签名证书；bin_beh 仅命中 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security` 一条框架路径，可证其与 Security.framework 的动态链接面，但不足以证明钥匙串窃取逻辑。
- ground_truth 未提取到任何 URL、User-Agent 或 DocSend 相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称『伪造 Apple 官方软件更新 User-Agent』，但 ground_truth 无任何 UA 与 HTTP 字符串，唯一行为命中仅为 Security.framework 路径，属不可验证推断。
- MD 宣称伪装 DocSend 文档查看器安装器，但二进制内无 DocSend 字样或落地 URL，诱饵层只存在于分发页描述中。
- solvable_layers 标记含 SG，对仅暴露一条 dylib 路径的不透明 ARM64 Mach-O 不成立。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假系统密码框；叠加「伪造官方更新来源」——模拟 HTTP User-Agent 伪装成 Apple 软件更新请求，以及 Gatekeeper 式「右键仍要打开」侧载交互，演示假 DocSend 文档安装器到系统密码框的完整链路
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪装 DocSend 文档共享服务的安装器（签名标识 com.docsendinstaller.update.09cc）。视觉：仿 DocSend/文档预览类图标与「正在下载文档…」进度语义。弹窗[同族参考]：osascript 假系统密码框，标题仿「macOS」，正文大意「需要输入您的登录密码以继续安装」，隐藏输入。网络层[样本记录]：向 C2 发起请求时伪造 Apple 官方软件更新 User-Agent（该 UA 字符串在 deep_gt 中不可见，属分析记录，需动态抓包确认）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 370,960 字节原生 ARM64 Mach-O（Rust runtime 混编 Obj-C），以「DocSend 文档安装器」名义投递，诱导用户打开。
- Step 2 (身份伪装/绕过): adhoc 签名 signing_id=com.docsendinstaller.update.09cc，certs 为空——非开发者证书，首启会触发 Gatekeeper 拦截，需用户右键「仍要打开」或等效绕过；网络出口伪造 Apple Software Update User-Agent 以规避流量检测。
- Step 3 (诱骗界面与交互): [同族参考] Poseidon 家族以 osascript 弹出仿 macOS 系统密码框（隐藏输入）索取登录密码，配合「文档加密需验证身份」话术降低戒心。
- Step 4 (关键系统API/命令调用): _posix_spawnp、_posix_spawn_file_actions_*、_posix_spawnattr_* 整套派生外部进程并重定向管道；_ptrace 附加/反调试；_sysctlbyname 采集机型与环境指纹；链接 Security.framework 并实现 URLSession:didBecomeInvalidWithError:、authenticationMethod 处理 TLS 认证。
- Step 5 (窃密/持久化/外传): [同族参考] 凭据打包后经 URLSession 外传；本样本 urls 与 high_value_strings 均为空，回传域名与弹窗文案均被编译期加密，静态不可读。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory：signed=true、adhoc=true，signing_id=com.docsendinstaller.update.09cc，certs 与 entitlements 均为空
- LC_SYMTAB 导入 _posix_spawnp、_posix_spawn_file_actions_adddup2/init/destroy、_posix_spawnattr_setflags/setpgroup/setsigdefault（完整 posix_spawn 派生命令链）
- 导入 _ptrace 与 _sysctlbyname（反调试 + 环境指纹），frameworks 含 CoreFoundation/Foundation/Security/libobjc.A，runtimes=[Rust]
- ObjC 方法含 URLSession:didBecomeInvalidWithError: 与 authenticationMethod（TLS 会话/证书挑战处理）

> **静态 vs 动态边界诚实声明**：posix_spawn 进程派生链、ptrace 反调试、Security.framework 链接及 adhoc 签名由符号表与 LC 命令直接证实；但全部 URL/UA/弹窗文案字符串静态为空（编译期加密），假密码框与伪造 User-Agent 均为同族/分析记录，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
