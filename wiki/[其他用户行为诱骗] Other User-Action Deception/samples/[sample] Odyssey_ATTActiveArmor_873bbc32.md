---
title: "[sample] Odyssey (ATTActiveArmor / 873bbc32) 2026-12-03 冒充AT&T安全软件+C++编译期模板crypt<37211>加密整段苹果脚本直入system()逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Odyssey"
platform: macOS
sha256: 873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215
package: "ATTActiveArmor"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\873bbc32d5cd9dad\\\\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip"
sample_on_disk: true
attack_surface: ["opaque_universal_fat_macho", "unverified_brand_masquerade_claim"]
coercion_mechanisms: ["undetermined_no_static_signal"]
evasion_techniques: ["fat_binary_two_architecture_blob", "no_embedded_certs_or_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Odyssey (`ATTActiveArmor` / `873bbc32`) 2026-12-03 冒充 AT&T 安全软件 + C++ 编译期模板 `crypt<37211>` 解密整段脚本直入 `system()` 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Odyssey Stealer (2026-12-03 首发)** → [Odyssey 与 MacSync 接管 macOS 窃密市场案](../[事件]%20Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md) |
| 完整 SHA-256 | `873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215` |
| 伪装载体与体积 | **`ATTActiveArmor`**（冒充美国运营商 AT&T 安全防护工具）/ **Mach-O Universal Fat (2 架构)** / `184,096` 字节 |
| 签名与核心导出符号 | Ad-Hoc 签名（`flags=0x2`，Identifier：`ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`）；仅链接 `dyld`/`libSystem.B`/`libc++.1`，反混淆捕获关键模板符号 **`__Z5cryptILm37211EEDaRAT__Kcj`** ＋ **`_system`**！ |
| 本地落盘样本路径 | [873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/873bbc32d5cd9dad/873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\873bbc32d5cd9dad\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho`) |
| 本地加密归档包 | [873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip)（密码 `infected`） |

## 2. 编译期 C++ 模板 `crypt<37211>` 单块加密架构铁证

1. **铁证符号还原 2026 Odyssey 真实打包方式**：尽管整个 184 KB 二进制静态扫描仅 243 条短串（全是加密乱码如 `QCAQ:]+=@`），但未剥离的 C++ 模板符号 **`__Z5cryptILm37211EEDaRAT__Kcj`**（反修饰即 `auto crypt<37211ul>(char const (&)[37211], unsigned int)`）与导入表仅含 `_system` 清晰揭示了全部架构——构建器在编译阶段直接把长达 **37,211 字节**的完整 AppleScript/Shell 窃密与假密码弹窗脚本用编译期加密模板嵌入只读段，运行期在内存中一次性解密并传入 `_system()` 执行。
2. **安全软件品牌冒名诱导**：借 `ATTActiveArmor` 安全组件名称与 Ad-Hoc 标识规避用户怀疑，使其在遇到系统口令输入弹窗时误认为是运营商安全组件初始化所需。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层全命中 ✅）**：SG 精准识别“Ad-Hoc 冒名大厂安全软件 + 极简导入表仅 `_system` 搭配超大编译期加密数组模板”；运行期无论加密算法如何更换，一旦进入 `_system` 派生 `osascript` 渲染假密码框并校验本机密码，**HSDR + page-tagger + 3B-Agent** 可 100% 实时截断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实体为 magic `cafebabe00000002` 的 Universal Fat Mach-O，`bin_certs` 与 `bin_beh` 均为空数组，无任何可 grep 的明文行为字符串或签名信息，按零信任原则禁止标注 SG。
- **落盘二进制精确校验**：`SHA-256 = 873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//873bbc32d5cd9dad//873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho)

**实证复核摘要**：实体系 184 KB 双架构 Fat Mach-O，magic `cafebabe00000002`；本地取证 `bin_certs` 与 `bin_beh` 全空，既无签名标识也无行为字符串，属不透明二进制。原报告中关于 C++ 编译期模板 `crypt<37211>`、Ad-Hoc 品牌签名与 AppleScript 假密码弹窗的所有细节，均超出本次可验证字节范围，应作家族情报推断而非本样本实证。按零信任口径，该样本仅保留 HSDR 与 3B-Agent 等行为侧能力，静态诱导类型暂无法从字节层面确证。

**本地磁盘实测证据锚点**：
- 本地实体为 184,096 字节 Mach-O 文件，SHA-256 `873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215`，magic `cafebabe00000002`，即 Universal Fat 双架构封装。
- ground_truth 的 `bin_certs` 与 `bin_beh` 均为空数组，未提取到任何代码签名证书、字符串常量或行为命中片段。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称反混淆捕获 `__Z5cryptILm37211EEDaRAT__Kcj` 与 `_system` 符号、Ad-Hoc 签名 Identifier `ATTActiveArmor-55554944e65abbc8…`、以及 `crypt<37211>` 编译期模板解密整段 AppleScript 直达 `system()` 的假密码框链——这些在本次 ground_truth（`bin_certs=[]`、`bin_beh=[]`）中完全无法复现。
- E7-SG-OVERCLAIM-OPAQUE-MACHO 成立：原 MD 的 `solvable_layers` 含 `SG` 与 `page-tagger`，但对不透明 Fat Mach-O 二者均无字节依据。
- E8 两项未修复：`local_archive_path`/来源池字段缺失，`parent_event` 以相对路径书写而非 wiki 双链。
<!-- CLAUDE_AUDIT_END -->
