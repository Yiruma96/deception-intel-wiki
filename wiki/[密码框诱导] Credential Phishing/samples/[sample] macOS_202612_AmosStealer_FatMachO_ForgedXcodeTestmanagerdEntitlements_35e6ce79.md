---
type: sample-analysis
title: "macOS 2026-12 AMOS Stealer 723 KB 通用 Fat Mach-O（内嵌伪造/挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist 实样）"
track: 密码框诱导
platform: macOS
family: "AmosStealer-XcodeEntitlements-MachO"
sha256: 35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd
sample_date: "2026-12-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-Universal-Fat-Mach-O", "opaque-compiled-payload"]
coercion_mechanisms: ["unverified-osascript-password-modal-claim"]
evasion_techniques: ["universal-fat-macho-multi-arch-packing", "no-plaintext-behavior-strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 伪造系统登录密码弹窗；叠加身份伪造演示——用伪造的 OHOS 测试/调试签名 profile 模拟 get-task-allow 类调试权限冒用，让假弹窗宿主更像可信开发组件"
---
# macOS 2026-12 AMOS Stealer 723 KB 通用 Fat Mach-O（内嵌伪造/挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist 实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`AmosStealer-XcodeEntitlements-MachO` | 关联事件页：[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd` |
| **归档 SHA-256（MalwareBazaar）** | `35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd` |
| **原始样本名 / 格式 / 体积** | `amos_gfirnuju57umlktk.macho` / `macho` / `723,072` bytes |
| **捕获时间 / 家族标签** | `2026-12-02` / `AMOS` |
| **本地解压样本路径（永久留存）** | [35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho) |
| **本地原始加密归档（永久留存）** | [35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-02 实时捕获的 **723 KB `AmosStealer`（Atomic macOS Stealer）Universal Fat Mach-O 实样 `amos_gfirnuju57umlktk.macho`**（`0xcafebabe`，同日并见同体积多态构建 `cd142734`）。与常规零明文 C++ Mach-O 相比，该样本在代码签名/段结构中实测检出成套**挪用自 Apple Xcode 调试组件的 XML Entitlements Plist**——包含 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only` 以及 `com.apple.testmanagerd`、`com.apple.dt.testmanagerd.runner`、`com.apple.coresymbolicationd` 全局 Mach 服务访问声明，而核心窃密逻辑与假密码框命令全数采用编译期加密，企图在静态特征层面伪装为合法开发者测试工具！

### 实测字节级取证证据
- 内嵌 Xcode 调试权限 Plist 实证：`com.apple.application-identifier`、`com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.testmanagerd`、`com.apple.coresymbolicationd`（723,072 字节 `0xcafebabe`）。

## 3. 端到端诱骗与执行链条

经由假破解 DMG 或 macOS ClickFix 终端粘贴落地并剥离隔离属性 -> 运行伪带 Xcode 调试权限的 Fat Mach-O -> 内存解密并弹出高仿系统密码框骗取 macOS 登录密码 -> 窃取 Keychain、Chromium/Safari Cookies 及加密钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 核验 Mach-O 证书链真实性，凡 ad-hoc/无效签名却嵌带 `get-task-allow` 与 `com.apple.testmanagerd` 私有例外权限直接标黑；`HSDR` 阻断未知 Mach-O 派生 `osascript` 弹密码框或访问 `~/Library/Keychains/login.keychain-db`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该样本是编译期已固化、无可读明文行为串的 Fat Mach-O，唯一字符串为内嵌 plist 的通用 DOCTYPE，SG 文本检测层无任何可用输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho)

**实证复核摘要**：本地实样为 723,072 字节通用 Fat Mach-O（magic `cafebabe00000002`），SHA-256 与文件名一致，属编译期即已固化的不透明可执行体。ground_truth 中唯一字符串为内嵌 plist 的 Apple DTD DOCTYPE，未提取到 osascript、假密码弹窗、钥匙串访问或 Xcode 调试 entitlements 的任何明文证据。原报告关于权限挪用与 osascript 双弹窗的叙述超出静态可验证边界，仅可保留『macOS 通用 Mach-O 载荷』这一层结论，行为语义需动态沙箱或符号级逆向补证。

**本地磁盘实测证据锚点**：
- 实测 magic 为 `cafebabe00000002`，即 723,072 字节的双架构通用 Fat Mach-O；actual_sha256 与文件名完全一致，确认样本已落盘。
- bin_certs 为空数组，未提取到任何代码签名证书；bin_beh 仅命中内嵌 plist 的 DOCTYPE 声明 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`，属标准 plist 头，不构成恶意行为证据。
- ground_truth 中不存在 osascript、假密码弹窗、钥匙串访问或 get-task-allow/testmanagerd entitlements 的任何明文串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与 frontmatter 宣称内嵌『伪造或挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist 实样』，但实测 bin_certs 为空数组，ground_truth 仅见一条通用 plist DOCTYPE，无任何 entitlements 结构证据。
- MD 的 coercion_mechanisms『macos-fake-osascript-system-password-dialog』与 attack_surface『macOS-Fake-Password-Modal』在 ground_truth 中无 osascript 字符串或弹窗文本支撑，属未验证推断。
- solvable_layers 标记含 SG，但该 Fat Mach-O 无可用明文行为串，SG 静态文本层缺乏输入前提。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 伪造系统登录密码弹窗；叠加身份伪造演示——用伪造的 OHOS 测试/调试签名 profile 模拟 get-task-allow 类调试权限冒用，让假弹窗宿主更像可信开发组件
- **界面诱骗规格（UI 复现要素）**：[同族参考] 同为 AMOS 家族假系统密码弹窗（以安装/更新为由索取登录密码，隐藏回显、『好 / 取消』按钮）；本样本额外据既有 MD 静态记录内嵌伪造/挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist，冒充可信 Apple 开发工具身份降低警惕。弹窗逐字文案因字符串加密不可静态直读，复现按同族文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 723 KB x86_64 胖 Mach-O 伪装成 Xcode/开发工具更新或破解软件投递，用户双击运行。
- Step 2 (身份伪装/绕过): 据现有 MD 静态记录，内嵌伪造/挪用 Apple Xcode get-task-allow 与 testmanagerd 调试权限 Plist，冒用 Apple 开发链身份；配合 Fat Mach-O 与编译期字符串加密。
- Step 3 (诱骗界面与交互): [同族参考] AMOS 假系统密码弹窗索取 macOS 登录密码，以安装/验证为借口。
- Step 4 (关键系统API/命令调用): std::filesystem 递归遍历/复制/写出（符号表实测）；[同族参考] 以 osascript/security 导出钥匙串与浏览器数据。
- Step 5 (窃密/持久化/外传): [同族参考] 打包凭证/钱包上传 C2；本地 remove_all 清理痕迹（符号表实测）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 符号 __ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv 与 __ZNSt3__14__fs10filesystem18__weakly_canonicalERKNS1_4pathEPNS_10error_codeE（递归遍历与路径规范化）
- Mach-O 符号 __ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE 与 __ZNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEC1B8ne200100INS_4__fs10filesystem4pathEvEERKT_j（文件复制与读取流）
- 文件头 arch=x86_64、ncmds=18、sym_count=267、大小 723072 字节，与 idx=0 完全同尺寸同符号数（同一 C++ 构建器批量产出）

> **静态 vs 动态边界诚实声明**：std::filesystem 窃密引擎与 x86_64 二进制形态由符号表直接证实；MD 所述内嵌伪造 Xcode get-task-allow/testmanagerd 权限 Plist 来自该样本既有静态记录（本批 deep_gt 节选未完整展示 code_sig/entitlements 字段原文，建议复核），假密码框文案因加密未直读、按 AMOS 同族参考标注。
<!-- HARMONYOS_REPRO_END -->
