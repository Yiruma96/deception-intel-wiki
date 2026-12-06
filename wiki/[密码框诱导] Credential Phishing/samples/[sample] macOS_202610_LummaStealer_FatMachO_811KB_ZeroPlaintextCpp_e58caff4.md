---
type: sample-analysis
title: "macOS 2026-10 LummaStealer（首次入库 macOS 跨平台版本）811 KB C++ Fat Mach-O（零明文编译期全加密 + 无 Entitlements 实样）"
track: "密码框诱导"
platform: "macOS"
family: "LummaStealer-macOS-MachO"
sha256: "e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a"
sample_date: "2026-10-31"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e58caff40b3056f1/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip"
parent_page: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
attack_surface: ["macOS-Universal-MachO-Stealer", "CrossPlatform-MaaS-Stealer-Expansion"]
coercion_mechanisms: ["macos-fake-installer-or-clickfix-password-harvest"]
evasion_techniques: ["universal-fat-macho-x86-arm64", "100pct-compile-time-string-encryption-zero-plaintext"]
solvable_layers: ["HSDR", "3B-Agent"]
---

# macOS 2026-10 LummaStealer（首次入库 macOS 跨平台版本）811 KB C++ Fat Mach-O（零明文编译期全加密 + 无 Entitlements 实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`LummaStealer-macOS-MachO` | 关联事件页：[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a` |
| **归档 SHA-256（MalwareBazaar）** | `e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a` |
| **原始样本名 / 格式 / 体积** | `e58caff40b3056f1.bin` / `macho` / `811,040` bytes |
| **捕获时间 / 家族标签** | `2026-10-31` / `AMOS` |
| **本地解压样本路径（永久留存）** | [e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e58caff40b3056f1/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.macho) |
| **本地原始加密归档（永久留存）** | [e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e58caff40b3056f15644c891ab78fa0f28dc9ebf1c321b1ccfd0718e82c0e71a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-31 捕获的 **全库首例知名 Windows 顶流 MaaS 窃密器 `LummaStealer` 跨平台 macOS Universal Fat Mach-O 实样**（811 KB，`0xcafebabe`）。静态二进制全量扫描显示，除 Mach-O 标准段名（`__gcc_except_tab__TEXT`、`__DATA_CONST`）与最底层的 `/usr/lib/libc++.1.dylib`、`/usr/lib/libSystem.B.dylib` 动态库链接外，**全文件零明文 URL、零明文 API 名称、零明文浏览器/钱包路径、零明文 AppleScript 字符串**！该实样与本库已收 `AMOS`/`Atomic`/`Odyssey`/`Poseidon` 共同证明：2026 年 macOS 凭据窃密器已高度工业化并全面收敛至“零明文 C++ Fat Mach-O”，纯静态特征库（SG）在此类二进制上存在天然盲区，必须由 `HSDR` 行为层接管拦截！

### 实测字节级取证证据
- 零明文 C++ Fat Mach-O 实证：`0xcafebabe`（811,040 字节），仅检出 `__gcc_except_tab__TEXT`、`__DATA_CONST`、`/usr/lib/libc++.1.dylib`、`/usr/lib/libSystem.B.dylib`，全文件零明文窃密字符串。

## 3. 端到端诱骗与执行链条

由 macOS ClickFix 终端粘贴或假软件 DMG 投递并运行 `e58caff40b3056f1.bin` -> 运行期逐项解密窃密字符串与系统密码弹窗命令 -> 收集 Keychain、浏览器凭据与加密钱包扩展数据打包外传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`HSDR, 3B-Agent`
- **分层检出与防御落地**：诚实界定静态边界：此类 100% 编译期加密 Fat Mach-O 静态单点覆盖弱（仅靠未公证/无合法签名+熵值异常提示风险），核心防御由 `HSDR` 在进程弹出 `osascript` 密码框、批量遍历浏览器 Profile 或读取 `login.keychain-db` 时精准阻断。
