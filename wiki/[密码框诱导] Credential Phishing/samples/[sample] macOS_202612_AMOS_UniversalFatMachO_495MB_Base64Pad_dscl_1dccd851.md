---
title: "macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀载荷 + dscl/TCC/curl 全架构窃密实样）"
type: sample-analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS-Universal-MachO"
sha256: "1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dccd851525dce9c\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip"
parent_page: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
attack_surface: ["macOS-Universal-MachO-Stealer", "macOS-Keychain-Credential-Theft", "macOS-TCC-Privacy-Access"]
coercion_mechanisms: ["fake-dmg-gatekeeper-bypass-execution", "dscl-verified-system-password-prompt"]
evasion_techniques: ["universal-fat-macho-cafebabe-dual-arch", "495mb-base64-payload-padding", "unsigned-adhoc-binary"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀载荷 + dscl/TCC/curl 全架构窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61` |
| **归档 SHA-256（MalwareBazaar）** | `1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61` |
| **原始文件名 / 类型** | `macho_1dccd851525d.bin` / `macho`（`4,956,672` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AMOS-Universal-MachO` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `AMOS, ClickFix, Foxveil, Mach-O, macho, macOS` |
| **本地解包实样路径** | [1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1dccd851525dce9c/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dccd851525dce9c\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho`) |
| **本地原始加密归档路径** | [1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 4.95 MB **`AMOS` macOS 通用胖二进制（Universal Fat Mach-O，魔数 `0xcafebabe`，同时兼容 Intel x86_64 与 Apple Silicon ARM64）** 实样。二进制内嵌超大体积 Base64 编码混淆数据段以稀释静态分析并绕过部分云沙箱大小限制，核心交互接口命中 `dscl`（本地密码校验）、`tcc`、`curl`、`bash` 与 `zsh`，代表 2026 年底最新 C++/Go 化 `AMOS` 的双架构统一分发形态。

## 3. 二进制 / 静态结构硬证据

- **文件类型与大小**：`macho` / `4,956,672` 字节（Magic: `0xcafebabe`）
- **关键静态/行为命中**：`dscl, tcc, curl, bash, zsh`
- 双架构通用胖二进制：`magic=cafebabe`（4,956,672 字节），单文件通吃老款 Intel Mac 与新款 M 系列芯片，无需受害者区分 CPU 版本。
- 高频 Base64 数据膨胀与凭据校验原语：静态字符串包含海量高熵 Base64 载荷块及 `dscl`/`tcc`/`curl`/`bash`/`zsh` 调用面。

## 4. 真实诱导与攻击链还原

以热门生产力工具/破解 DMG 诱导拖拽终端或右键打开 -> 执行通用胖二进制 AMOS -> 弹假密码框经 `dscl` 验证开机密码 -> 搜刮钥匙串、浏览器与加密货币钱包并通过 `curl` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 `0xcafebabe` 胖二进制含超大 Base64 段 + `dscl` + `curl` 组合静态标黑；`HSDR` 在未签名二进制尝试调用 `dscl` 校验用户密码或读取 `login.keychain-db` 时立即拦截。
