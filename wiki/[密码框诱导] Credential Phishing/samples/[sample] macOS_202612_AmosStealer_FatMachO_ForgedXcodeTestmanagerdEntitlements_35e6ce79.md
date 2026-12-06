---
type: sample-analysis
title: "macOS 2026-12 AMOS Stealer 723 KB 通用 Fat Mach-O（内嵌伪造/挪用 Apple Xcode get-task-allow + testmanagerd 调试权限 Plist 实样）"
track: "密码框诱导"
platform: "macOS"
family: "AmosStealer-XcodeEntitlements-MachO"
sha256: "35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd"
sample_date: "2026-12-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/35e6ce79109d7be3/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/35e6ce79109d7be39381affdc132ca3d5ee84a486d314d3cd5cd0cb06b33cccd.zip"
parent_page: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
attack_surface: ["macOS-Universal-MachO-Stealer", "macOS-Fake-Password-Modal"]
coercion_mechanisms: ["macos-fake-osascript-system-password-dialog"]
evasion_techniques: ["universal-fat-macho-compile-time-encryption", "borrowed-apple-xcode-testmanagerd-entitlements"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
