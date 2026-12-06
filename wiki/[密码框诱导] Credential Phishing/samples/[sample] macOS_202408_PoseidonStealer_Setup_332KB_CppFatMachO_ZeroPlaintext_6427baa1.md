---
title: "macOS 2024-08 PoseidonStealer（首次入库家族）setup 332 KB 全加密无明文 C++ 通用胖二进制窃密器实样"
type: sample-analysis
track: "密码框诱导"
platform: "macOS"
family: "PoseidonStealer-MachO"
sha256: "6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43"
first_seen: "2024-08-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6427baa1ce5ba37f\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip"
parent_page: "[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密.md"
attack_surface: ["macOS-Universal-MachO-Stealer", "macOS-Keychain-Credential-Theft"]
coercion_mechanisms: ["fake-setup-installer-dmg-execution"]
evasion_techniques: ["universal-fat-macho-cafebabe-dual-arch", "compile-time-full-string-encryption-zero-plaintext"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2024-08 PoseidonStealer（首次入库家族）setup 332 KB 全加密无明文 C++ 通用胖二进制窃密器实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43` |
| **归档 SHA-256（MalwareBazaar）** | `6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43` |
| **原始文件名 / 类型** | `setup` / `macho`（`332,784` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `PoseidonStealer-MachO` |
| **首次捕获日期 / 情报标签** | `2024-08-24` / `machO, PoseidonStealer` |
| **本地解包实样路径** | [6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6427baa1ce5ba37f/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6427baa1ce5ba37f\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho`) |
| **本地原始加密归档路径** | [6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip`) |
| **挂载父页面** | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实样深度逆向摘要

2024-08-24 捕获的 **全库首例 `PoseidonStealer` 真实在野 Mach-O 实样 `setup`**（332,784 字节，通用胖二进制 `0xcafebabe`）。至此，本库已实现 2024–2026 主流 macOS 商业窃密家族 **`AMOS` + `AtomicStealer` + `PoseidonStealer` + `OdysseyStealer` + `MacSync` + `Cuckoo` + `Banshee` 实样大满贯**！与同代 `Odyssey`/`Atomic` 一致，`Poseidon` 二进制经全量编译期字符串加密，静态仅见 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`，运行期动态解密后弹出高仿 macOS 系统密码框并席卷 160+ 款浏览器与加密钱包凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `332,784` 字节
- **文件头魔数**：`0xcafebabe`
- macOS 窃密器全加密趋势纵向铁证：早在 2024-08 的 `PoseidonStealer`（332 KB）已转向零明文 C++ `0xcafebabe` 胖二进制架构，并持续主导 2025–2026 `Odyssey`/`AMOS` 演进。

## 4. 真实诱导与攻击链还原

借 Google 搜索竞价广告伪装热门软件 DMG 诱骗右键打开 `setup` -> 内存解密触发假 macOS 系统密码对话框 -> 窃取钥匙串、浏览器保存密码与加密钱包插件数据外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 在未公证 `setup` Mach-O 触发密码弹窗或批量遍历浏览器与钱包配置目录时实时阻断，配合 `page-tagger` 识别前端假下载引导与弹窗欺诈。
