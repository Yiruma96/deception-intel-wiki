---
title: "macOS 2026-12 AMOS Universal Fat 实样（706KB C++ 链接器签名直接暴露 macos-stealer-v2-55554944）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS (v2)"
sha256: "6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5"
first_seen: "2026-12-02"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6cbcd5c5b3c1bdef\6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip"
attack_surface: ["macOS-Native-MachO-Infostealer", "macOS-Fake-System-Password-Dialog"]
coercion_mechanisms: ["staged-macos-stealer-payload"]
evasion_techniques: ["universal-fat-cpp-binary", "encrypted-string-table", "adhoc-linker-ident-leak"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS 2026-12 AMOS Universal Fat 实样（706KB C++ 链接器签名直接暴露 macos-stealer-v2-55554944）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5` |
| **原始交付文件名 / 归档** | `amos_d1dxajouzpz3eomc.macho` |
| **归属家族 / 赛道** | `AMOS (v2)` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-12-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `723,072` 字节 |
| **本地落盘路径（永久留存）** | [6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6cbcd5c5b3c1bdef/6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.macho) |
| **本地归档路径** | [6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip) |
| **父级事件档案** | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 核心发现摘要

2026-12-02 最新捕获的 706 KB `Universal Fat` C++ **`AMOS`** 核心窃密二进制（`amos_d1dxajouzpz3eomc.macho`）。尽管作者对其内部字符串与 C2 配置做了严密静态加密（明文区几乎只剩 C++ STL 符号 `__ZNSt3__13map...`），却在 Mach-O ad-hoc 链接器签名标识符中直接泄露原始工程编译名 **`macos-stealer-v2-55554944`**，实证 2026 年 12 月最新一轮 AMOS 仍在持续采用“无公证 ad-hoc 签名 + C++ 字符串加密”模式大规模投放。

## 3. 逆向与静态结构实证

- 链接器标识符直证家族与代次：CodeDirectory ad-hoc ident 原文为 **`macos-stealer-v2-55554944`**（`-55554944` 为 Xcode/ld64 自动 ad-hoc 签名后缀），无任何 Apple 商业签名。
- 全量字符串加密：706 KB 双架构 C++20/libc++ 二进制（覆盖 Intel + ARM64）对核心 AppleScript 弹窗与 C2 实施静态加密，与同波明文 Go 版 `08cd5eae` 形成高对抗对照。

## 4. 完整诱导与攻击链还原

通过 2026-12 最新 ClickFix 终端粘贴或无签名 DMG 落地 -> 运行期解密内存中的假密码框指令与 C2 地址 -> 诱导输入系统密码并窃取钥匙串、浏览器与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Fake-System-Password-Dialog`
- **诱导心理机制**：`staged-macos-stealer-payload`
- **对抗逃逸特征**：`universal-fat-cpp-binary`, `encrypted-string-table`, `adhoc-linker-ident-leak`
- **分层落地判定**：`SG` 针对 ad-hoc `macos-stealer-*-55554944` 等链接器编译指纹直接秒杀；`HSDR` 与 `page-tagger` 不受 C++ 静态加密影响，在其运行期解密唤起 `osascript` 假密码框及遍历敏感目录时实时拦截；`3B-Agent` 联动溯源阻断。
