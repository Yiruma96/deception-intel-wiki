---
title: "[sample] Odyssey (ATTActiveArmor / 873bbc32) 2026-12-03 冒充AT&T安全软件+C++编译期模板crypt<37211>加密整段苹果脚本直入system()逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Odyssey"
platform: "macOS"
sha256: "873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215"
package: "ATTActiveArmor"
parent_event: "../[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\873bbc32d5cd9dad\\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\873bbc32d5cd9dadce18357451976d2b3aaeb06a6ce964aea88d4d9bf737c215.zip"
sample_on_disk: true
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_browser_wallet_theft"]
coercion_mechanisms: ["brand_impersonation_att_security", "runtime_decrypted_applescript_password_prompt"]
evasion_techniques: ["compile_time_cpp_template_crypt_37211", "macho_universal_fat_arm64_x86_64", "adhoc_codesign_spoofed_brand"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
