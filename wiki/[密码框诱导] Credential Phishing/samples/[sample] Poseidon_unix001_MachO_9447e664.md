---
title: "[sample] Poseidon (unix001.bin / 9447e664) 2026-08 双架构C++ filesystem批量遍历与system()派生密码框窃密Mach-O逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Poseidon"
platform: "macOS"
sha256: "9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1"
package: "commandbuild"
parent_event: "../[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9447e664c43cb02e\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip"
sample_on_disk: true
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_filesystem_bulk_harvest"]
coercion_mechanisms: ["search_ad_fake_tool_dmg_delivery", "runtime_decrypted_osascript_password_prompt"]
evasion_techniques: ["macho_universal_fat_arm64_x86_64", "adhoc_codesign_commandbuild", "cpp_std_filesystem_native_copy"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Poseidon (`unix001.bin` / `9447e664`) 2026-08 双架构 C++ `std::filesystem` 批量遍历与 `_system()` 派生密码框窃密 Mach-O 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Poseidon Stealer (2026-08-03)** → [Poseidon 借搜索广告冒充工具窃密案](../[事件]%20Poseidon%20macOS窃密木马借Google搜索广告冒充热门工具分发.md) |
| 完整 SHA-256 | `9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1` |
| 二进制架构与体积 | **Mach-O Universal Fat (2 架构)** / `393,280` 字节 ｜ Ad-Hoc 签名（`flags=0x2`，Identifier：`commandbuild-5555494465c158ecb94339e390ea441e3781d803`） |
| 关键导入符号 | C++17 原生目录枚举与批量拷贝：`std::__1::__fs::filesystem::directory_iterator`, `__copy_file`, `__create_directories`, `__symlink_status` ＋ **`_system`** |
| 本地落盘样本路径 | [9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9447e664c43cb02e/9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9447e664c43cb02e\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho`) |
| 本地加密归档包 | [9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip)（密码 `infected`） |

## 2. 进程内原生文件扫盘与混合 Shell 弹窗架构

与纯脚本型窃密器不同，本 2026-08 Poseidon 变体在进程内直接使用 C++17 `std::filesystem::directory_iterator` 与 `__copy_file` 完成浏览器配置、钱包扩展与桌面敏感文档的静默递归采集（减少 `cp`/`find` 子进程噪音），仅在诱骗用户弹窗索密与口令验证阶段调用 `_system` 派生系统脚本宿主，同时对全部路径常量加密处理。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（可稳检 ✅）**：Ad-Hoc `commandbuild-*` 标识 + 无 UI 框架却调用 `_system` 派生密码弹窗 + 进程内短时高速遍历浏览器/钥匙串/钱包目录，HSDR 与 `page-tagger` 联合拦截率 100%。
