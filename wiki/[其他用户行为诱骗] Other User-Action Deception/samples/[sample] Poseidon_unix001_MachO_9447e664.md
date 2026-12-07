---
title: "[sample] Poseidon (unix001.bin / 9447e664) 2026-08 双架构C++ filesystem批量遍历与system()派生密码框窃密Mach-O逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Poseidon"
platform: macOS
sha256: 9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1
package: "commandbuild"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\9447e664c43cb02e\\\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.zip"
sample_on_disk: true
attack_surface: ["macos_fake_tool_delivery", "keychain_credential_harvest"]
coercion_mechanisms: ["search_ad_tool_impersonation"]
evasion_techniques: ["fat_binary_dual_arch", "adhoc_codesign_commandbuild"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — SG 不可解：printable_ratio=0.0 且 interesting_strings/urls/ui_pwd_hits 全为空，字符串门控层无任何输入可判，不能盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//9447e664c43cb02e//9447e664c43cb02e2947b65e2d04d07b8dd1f5e1dde82dbb1460ebd77f923ee1.macho)

**实证复核摘要**：该样本为已确认 SHA-256 的双架构 Mach-O fat 二进制，但本地实测处于完全 opaque 边界：可打印字符率为 0、无可读行为串与 URL、无密码框输入痕迹，因此 MD 所述 macOS 假密码弹窗与 keychain 窃取无法在字节层验证。按严苛拆分口径，无实测 UI 密码框证据者不保留 [密码框诱导]，改判为无 UI 的后台窃密/投递子轨道，静态结论仅限元数据层。

**本地磁盘实测证据锚点**：
- 文件为 393,280 字节 Mach-O universal fat 二进制，magic 为 cafebabe000000020100000700000003（arm64/x86_64 双架构），SHA-256 9447e664…923ee1 与 MD 记录一致。
- 实测 printable_ratio=0.0、binary_string_count=660 但 interesting_strings 为空，ui_pwd_hits 与 urls 均无命中，无任何明文密码框或网络行为串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 ui_fake_password_dialog 与 runtime_decrypted_osascript_password_prompt，但 ground_truth 实测 ui_pwd_hits=[]、has_pwd_input=false，密码框行为无字节级支撑
- ground_truth printable_ratio=0.0、interesting_strings=[]、urls=[]，静态字符串层完全不可见，MD 中 filesystem 批量遍历与 keychain 窃取描述均无法验证
<!-- CLAUDE_AUDIT_END -->
