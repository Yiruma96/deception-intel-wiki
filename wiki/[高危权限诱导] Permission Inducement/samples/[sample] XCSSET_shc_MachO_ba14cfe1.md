---
title: "[sample] XCSSET (ba14cfe1) shc编译器封装x86_64无签名Mach-O外壳与Xcode供应链浏览器窃密逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "XCSSET"
platform: macOS
sha256: ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3
package: "xcsset_shc_macho"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\ba14cfe19a51a168\\\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip"
sample_on_disk: true
attack_surface: ["macos_x86_64_unsigned_macho", "opaque_binary_payload"]
coercion_mechanisms: ["unverified_supply_chain_lure"]
evasion_techniques: ["unsigned_macho", "no_plaintext_behavior_strings", "minimal_stub_size"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B：ArkTS 申请 ohos.permission.ACCESS_USER_FULL_DISK，并模拟 TCC/Picker 绕过；叠加黑5：侧载包伪装为 Xcode/系统组件、无桌面图标后台常驻并延迟弹出授权框。"
---
# [sample] XCSSET (`ba14cfe1`) `shc` 编译器封装 `x86_64` 无签名 Mach-O 外壳与 Xcode 供应链窃密逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **XCSSET** → [XCSSET 借 Xcode 供应链与 shc 编译窃取浏览器凭证案](../[事件]%20XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案.md) |
| 完整 SHA-256 | `ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3` |
| 二进制架构与体积 | `Mach-O x86_64` / `22,032` 字节 / **完全无 CodeSignature 签名** |
| 核心静态指纹 | 仅链接 `dyld`/`libSystem.B.dylib`，内置 `shc` 经典报错串 `E: neither argv[0] nor $_ works.` 与 RC4 解密壳，运行期在内存中还原真实窃密 Shell/AppleScript 载荷 |
| 本地落盘样本路径 | [ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ba14cfe19a51a168/ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ba14cfe19a51a168\ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho`) |
| 本地加密归档包 | [ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.zip)（密码 `infected`） |

## 2. `shc` 壳隐匿特征与检测边界

该 22 KB 极简无签名 Mach-O 展现了 XCSSET 标志性的“以 `shc` 将恶意脚本编译为二进制”规避方案，静态看不到任何浏览器或钥匙串字符串。**SG** 可直接基于 `shc` 特征指纹（`E: neither argv[0] nor $_ works.`）+ 无签名特征检出；**HSDR** 则监控其运行期内存解密后派生子进程读取 Safari/Chrome 凭据与注入恶意扩展的异常行为链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 22,032 B 无签名 x86_64 Mach-O，`bin_beh` 为空且无任何明文行为字符串，SG 静态层无可用匹配特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//ba14cfe19a51a168//ba14cfe19a51a168813ee1d2bd2e57a8d2aeffa7721575772b6718114df778f3.macho)

**实证复核摘要**：该样本为 22 KB 无签名 x86_64 Mach-O，除文件头外不含任何可提取的 URL、证书或明文行为字符串，属编译期封装后的不透明载荷。原报告称其为 shc 外壳、内置 RC4 解密与经典报错串，但 ground_truth 的 `bin_beh` 为空，上述断言无字节支撑；将其列入 SG 可解层属过度声明。静态分析边界止于哈希、体积与架构，真实行为需动态执行才能界定。

**本地磁盘实测证据锚点**：
- 实测 `ba14cfe1…778f3.macho`，22,032 B，SHA-256 与文件名一致，magic `cffaedfe07000001`（64 位 x86_64 Mach-O）。
- `bin_certs` 为空（无 CodeSignature），`bin_beh` 为空（无明文行为字符串命中）。
- 静态可见面仅余头部元数据，未提取到 URL、证书或可读字符串，真实行为须动态执行还原。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称内置 shc 经典报错串 `E: neither argv[0] nor $_ works.` 与 RC4 解密壳，但 ground_truth 的 `bin_beh` 为空、无任何明文字符串命中，上述断言无法验证。
- MD 将 SG 列为可解层并宣称 shc 外壳可静态还原，与不透明 Mach-O 实测不符，属 E7 过度声明。
- MD 仅有元数据表格，缺少字节级证据段落（E3 薄报告）；`source_pool` 字段缺失，父事件仅以相对路径给出而非规范挂接（E8）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B：ArkTS 申请 ohos.permission.ACCESS_USER_FULL_DISK，并模拟 TCC/Picker 绕过；叠加黑5：侧载包伪装为 Xcode/系统组件、无桌面图标后台常驻并延迟弹出授权框。
- **界面诱骗规格（UI 复现要素）**：[实测字节] high_value_strings、urls、text_preview 均为空，静态无法还原任何弹窗原文。[同族参考] XCSSET 以受感染 Xcode 工程为入口，通常不出现独立安装器窗口；运行期可用 osascript 弹出仿 Xcode/系统组件授权框。鸿蒙 PC 复现规格：ArkUI 无边框模态窗，标题“Xcode Helper”，副标题“项目需要访问磁盘以完成索引”，正文“请允许访问您的磁盘与项目文件，否则构建将失败”，主按钮“允许访问”，次按钮“稍后”，图标使用仿系统齿轮/Xcode 蓝锤；窗口无 Dock 图标（LSUIElement 等价），启动后延迟 30 秒再弹，避免与安装动作关联。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [同族参考] 通过被篡改的 Xcode 工程/共享项目文件进行供应链投递；本样本为 22,032 字节 x86_64 Mach-O 外壳，落地后由构建脚本或启动器执行。
- Step 2 (身份伪装/绕过): [实测字节] Mach-O 未签名、无 entitlements、无 ad-hoc 签名；[同族参考] 以 Xcode Helper/系统组件名义驻留，配合 LSUIElement 无 Dock 图标隐藏，延迟触发。
- Step 3 (诱骗界面与交互): [实测字节] 静态无任何 UI 文案或 URL；[同族参考] 运行期通过 osascript display dialog 弹出伪装成 Xcode/系统授权的对话框，诱导用户授予磁盘访问/辅助功能，或诱导点击“允许”完成 TCC 授权。
- Step 4 (关键系统API/命令调用): [同族参考] osascript 执行 AppleScript、launchctl 注册 LaunchAgent、通过已授权进程/脚本绕过 TCC Picker、screencapture 截屏、curl 回传；[实测字节] 这些符号均未出现在静态导入表中。
- Step 5 (窃密/持久化/外传): [同族参考] 窃取浏览器 Cookie/凭据与屏幕内容，写入 LaunchAgent/登录项持久化，经 curl 外传 C2；本样本静态无 URL/域名可提取。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho.arch=x86_64，ncmds=16，sym_count=28，api_symbols/objc_classes/objc_methods 均为空（无导入 API 与 ObjC 方法可读）
- code_sig.signed=false，signing_id 为空，adhoc=false，entitlements/certs 均为空（完全未签名、无授权）
- high_value_strings 与 urls 均为空，text_preview 为空；文件仅 22,032 字节，属最小化/加密 stub 形态
- dmg=null、xar_pkg=null、decrypted=[]，未发现可静态解包的 DMG/PKG 脚本或解密产物

> **静态 vs 动态边界诚实声明**：deep_gt 仅能证实这是一个未签名的 x86_64 最小 Mach-O 外壳；受 shc/编译期加密影响，AppleScript 弹窗原文、TCC 操作与 C2 地址均无法纯静态读出。pt_dossier 为 family_reference_only（XCSSET.zip，MASQ_HIDDEN/TCC_PERM，has_lsuielement=true），因此行为链细节均标注[同族参考]，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
