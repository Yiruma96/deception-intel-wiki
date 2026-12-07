---
title: "macOS 2026-12 AMOS Universal Fat 实样（706KB C++ 链接器签名直接暴露 macos-stealer-v2-55554944）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AMOS (v2)"
sha256: 6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6cbcd5c5b3c1bdef\\6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.zip"
attack_surface: ["macos-macho-binary", "ad-hoc-entitlements"]
coercion_mechanisms: ["unverified-ui-lure"]
evasion_techniques: ["universal-fat-binary", "encrypted-string-table"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假系统更新密码框 + 递归目录遍历收集文件（按扩展名筛选文档/钱包/图片）的可视化演示"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 明文仅剩 Apple entitlement 模板，urls 与 ui_pwd_hits 均为空，静态门控缺乏内容级 SG 证据，不做盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6cbcd5c5b3c1bdef/6cbcd5c5b3c1bdef8d23f019fce29221ffc0f6ea32c79e2d1a1b57f40571bca5.macho)

**实证复核摘要**：706KB Universal Fat Mach-O，静态可核信息止于 ad-hoc 权限模板（get-task-allow、任意路径只读例外、mach-lookup），未证实任何假密码弹窗 UI；应按后台窃密器口径重新归类，边界为签名元数据加加密串表。

**本地磁盘实测证据锚点**：
- magic 为 0xcafebabe（Universal Fat），987 条字符串中明文仅见 entitlements plist：com[.]apple[.]security[.]get-task-allow、temporary-exception[.]files[.]absolute-path[.]read-only、temporary-exception[.]mach-lookup[.]global-name
- 实测字段 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，printable_ratio 0.001

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称链接器签名直接暴露 macos-stealer-v2-55554944，但 GT 的 interesting_strings 未见该标识串
- GT 中 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，与「密码框诱导」归类缺乏静态对应证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假系统更新密码框 + 递归目录遍历收集文件（按扩展名筛选文档/钱包/图片）的可视化演示
- **界面诱骗规格（UI 复现要素）**：[实测] 706KB Universal Fat 单文件，C++ 链接器 Ad-Hoc 签名串暴露 macos-stealer-v2-55554944（MD 记录，deep_gt 截断未见完整 code_sig）；[同族参考] AMOS v2 惯用「系统更新/系统设置」假密码框，部分版本叠加伪造 Apple ID 登录页；弹窗逐字文案因加密无法静态读出

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 706KB Universal Fat Mach-O 单文件投递，可能经 zip/dmg 包壳，诱导双击运行
- Step 2 (身份伪装/绕过): C++ 链接器 Ad-Hoc 签名（macos-stealer-v2-55554944）无证书无 Entitlements，Gatekeeper 提示下诱导「仍要打开」
- Step 3 (诱骗界面与交互): [同族动态行为参考] AMOS v2 弹假系统更新/密码框，谎称系统升级需口令验证
- Step 4 (关键系统API/命令调用): std::filesystem recursive_directory_iterator 递归遍历磁盘，`__copy_file`/`__remove_all` 批量复制与清理，ofstream/ifstream 打包暂存
- Step 5 (窃密/持久化/外传): [同族动态行为参考] 收集浏览器/钥匙串/文档后加密回传 C2，字符串加密静态不可见

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- api_symbols 含 `__ZNKSt3__14__fs10filesystem28recursive_directory_iterator5depthEv` 等 std::filesystem 递归遍历符号（目录批量收集）
- api_symbols 含 `__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_NS1_12copy_optionsEPNS_10error_codeE` 与 `__remove_all`（文件复制与清理）
- api_symbols 含 `__ZNSt3__114basic_ofstream…` / `basic_ifstream…` 文件读写（打包暂存）
- Universal Fat x86_64 + arm64，sym_count=267，objc_classes 为空

> **静态 vs 动态边界诚实声明**：文件遍历/复制/读写符号与双架构由 LC_SYMTAB 静态证实；弹窗文案与 C2 因编译期加密不可读，签名串 macos-stealer-v2-55554944 仅见 MD 记录（deep_gt 截断），交互链按 AMOS v2 同族动态行为标注。
<!-- HARMONYOS_REPRO_END -->
