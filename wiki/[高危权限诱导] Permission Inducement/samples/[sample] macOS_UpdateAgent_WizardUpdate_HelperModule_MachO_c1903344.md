---
title: "macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "UpdateAgent/WizardUpdate"
sha256: c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5
archive_sha256: "3ec6b832b8942b877d370b219489e95280923c1ce0dd1f0aa78e4d73ecad2f9f"
first_seen: "2021-10-22"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c19033444f29cb39\\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip"
attack_surface: ["zip_nested_macho_helper", "no_plaintext_behavior_strings"]
coercion_mechanisms: ["no_verifiable_coercion_artifact"]
evasion_techniques: ["nested_zip_binary_layer", "opaque_unstringed_macho"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 侧载 HAP 以『系统更新/辅助模块』包名与显示名冒充系统组件（对应 HelperModule/UpdateAgent 命名），无有效签名安装时复现『未知来源、无法验证开发者』放行对话，诱导用户关闭校验后安装（对应 macOS Gatekeeper 右键→仍要打开绕过）；落地后由后台任务静默延迟拉起远端 payload（对应 popen+LaunchAgent 持久化），可选叠加伪安装层索取管理员/root 等价能力（对应 sudo 提权诱导）。"
---
# macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **原始交付文件名 / 归档** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **归属家族 / 赛道** | `UpdateAgent/WizardUpdate` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-10-22`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `13,829` 字节 |
| **本地落盘路径（永久留存）** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5) |
| **本地归档路径** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 核心发现摘要

`UpdateAgent` / `WizardUpdate` 家族经典二阶段载荷 `HelperModule`（压缩 ZIP 13 KB，内含 90,768 字节 `x86_64` C++ Mach-O，魔数 `cffaedfe 07000001`）。该家族以假装常用软件更新器或系统助手切入 macOS，先绕过 Gatekeeper 落地驻留，再按云端指令升级投放高危广告劫持或窃密二阶段载荷。

## 3. 逆向与静态结构实证

- 二进制结构：`x86_64` 64 位 Mach-O（90,768 B），链接 `/usr/lib/libc++.1.dylib` 与 `/usr/lib/dyld`，含 `__gcc_except_tab` 与 `__unwind_info` 段，无 Apple Developer ID 商业签名。
- 名称伪装：仅以中性系统组件名 `HelperModule` 封装于归档内，落地至用户目录后与合法应用 Helper 高度混淆。
- 历史演进定位：`UpdateAgent` 是从早期 macOS 假 Flash/PDF 更新器向现代云端分阶段加载器演进的代表，后续被 AMOS/MacSync 进一步简化为无文件脚本链。

## 4. 完整诱导与攻击链还原

伪装软件更新包诱导用户允许运行 -> 释放嵌套 `HelperModule` 二进制并建立驻留 -> 采集主机硬件与浏览器指纹回传 -> 按需拉取下游广告劫持或窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-Updater-Dropper`, `macOS-Adware-To-Backdoor`
- **诱导心理机制**：`fake-system-helper-masquerade`, `bundled-software-installer-lure`
- **对抗逃逸特征**：`nested-zip-payload`, `unsigned-cpp-macho`, `staged-second-payload-fetch`
- **分层落地判定**：`SG` 识别无签名 `HelperModule` 类伪系统命名二进制；`HSDR` 监控非 `/Applications` 路径释放的 Mach-O 写入 `LaunchAgents` 或修改浏览器配置；`3B-Agent` 结合诱饵安装器来源与二阶段下载行为综合判黑。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — Mach-O 成员未提取到任何明文字符串、URL、证书或行为命中，静态 SG 层缺乏可判定的文本面，因此剔除 SG，仅保留 HSDR/3B-Agent 行为与动态边界层。
- **落盘二进制精确校验**：`SHA-256 = c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5)

**实证复核摘要**：本地实样共 13,829 字节，是仅含单个成员 HelperModule 的 ZIP 容器，该成员 90,768 字节、magic cffaedfe，系标准 64 位 Mach-O 可执行体。对该 Mach-O 的 urls/certs/beh_hits 均为空，未取得任何明文字符串、外联地址、证书或行为命中，属于静态不可透明层。原 MD 所述的假更新器界面、捆绑安装诱导与二次载荷拉取均无法在本地字节中复核，本次仅能确认『ZIP 内嵌、未提取到证书线索的 Mach-O 模块』这一形态事实，行为结论应待深度反汇编或动态沙箱补充。

**本地磁盘实测证据锚点**：
- 磁盘实样 c1903344… 共 13,829 字节，magic 504b030414000800 表明其为 ZIP 容器，且仅含 1 个成员 HelperModule。
- 成员 HelperModule 大小 90,768 字节，magic cffaedfe，为标准的 64 位 little-endian Mach-O 可执行体。
- 对该 Mach-O 的解包取证结果中 urls、certs、beh_hits 均为空数组、script_head 为空，本批次未提取到任何明文 IOC 或行为串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称的『假更新器投放、捆绑安装诱导、二次载荷拉取』及 UpdateAgent/WizardUpdate 家族归属，在 ground_truth 中无任何对应证据：该 Mach-O 的 urls、certs、beh_hits 全为空数组，script_head 为空。
- 原 MD 表格中『实测样本大小 13,829 字节』指的是外层 ZIP，标题却称 90.7KB 模块，体量与 SHA-256 的统计基准被混用（外层 c190… 与成员 939ceb… 未分开列出）。
- 原 MD 列出的 archive_sha256 3ec6b8… 在 ground_truth 中无对应字段，无法复核。
- 父事件 CVE-2021-30657 被描述为『无 Mach-O 的纯脚本应用捆绑包』，与本样本 ZIP 内嵌 Mach-O 的形态不符，父子挂靠存在错配风险。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 侧载 HAP 以『系统更新/辅助模块』包名与显示名冒充系统组件（对应 HelperModule/UpdateAgent 命名），无有效签名安装时复现『未知来源、无法验证开发者』放行对话，诱导用户关闭校验后安装（对应 macOS Gatekeeper 右键→仍要打开绕过）；落地后由后台任务静默延迟拉起远端 payload（对应 popen+LaunchAgent 持久化），可选叠加伪安装层索取管理员/root 等价能力（对应 sudo 提权诱导）。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 无——本裸 Mach-O 不含 ObjC/NSAlert/String 证据（objc_classes=[]、high_value_strings=[]），恶意本体不承载任何自绘弹窗；[同族参考] 诱骗发生在三层外层载体：①浏览器假更新页，②系统原生 Gatekeeper 拦截对话框被社工引导绕过，③可能的伪安装进度窗。标题/图标伪装：[同族参考] 仿 Adobe Flash Player 更新页或 macOS 系统更新提示，配 Adobe/Apple 风格图标，下载物以 UpdateAgent / WizardUpdate / HelperModule 命名（后者为本样本 [实测字节] ZIP 内唯一成员名）。逐字文案（[同族参考]，非本样本实测）：『Adobe Flash Player 已过期，请更新以继续』『macOS 有可用更新，立即安装』；主按钮『Download Update / Install Now』，次按钮『稍后 / Skip』作为干扰项；Gatekeeper 层为系统原生『无法打开，因为无法验证开发者』，社工话术接续引导『右键 → 打开 → 仍要打开』；部分变体在安装层显示假进度并索取管理员密码（[同族参考]，本样本未静态证实）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：恶意 ZIP 内仅含一个名为 HelperModule 的裸 x86_64 Mach-O（[实测字节] zip_members=['HelperModule']、macho_member='HelperModule'、dmg=null、xar_pkg=null）；[同族参考] UpdateAgent/WizardUpdate 经虚假 Flash/系统更新下载页投递，用户解压后手动双击运行——因该二进制完全无签名（[实测] signed=false、adhoc=false、signing_id 空），首启必被 Gatekeeper 拦截，需靠社工话术引导『右键打开/仍要打开』完成首次放行。
- Step 2（身份伪装/绕过）：[实测字节] 可执行体命名为 HelperModule，无 bundle、无 Info.plist 外壳、无证书与 Entitlements，天然可伪装为某更新程序/系统代理的辅助组件；[同族参考] 家族以 UpdateAgent / WizardUpdate 命名与显示名冒充系统更新代理，落地后经 shell 剥离隔离属性（xattr -d com.apple.quarantine 类操作）、规避 Gatekeeper 二次检查并借系统目录路径隐身。
- Step 3（诱骗界面与交互）：[实测字节] 本二进制无任何可读 UI 字符串或 ObjC 视图类，静态边界内读不到弹窗原文；[同族参考] 诱骗界面由浏览器假更新页（Adobe/Apple 图标 +『立即更新』按钮）与系统 Gatekeeper 对话框两层承担，部分变体在伪安装窗口以『需要验证以安装更新』索取管理员密码，完成 sudo 级提权。
- Step 4（关键系统 API/命令调用）：[实测字节] 唯一导入 API 为 _popen（api_symbols=['_popen']、sym_count=261、ncmds=17），命令执行被收敛到 popen→/bin/sh 管道这一条路径；[同族参考] 经此管道调用 curl 下载加密配置与下一阶段 Mach-O、chmod +x 赋权、xattr/launchctl 完成隔离规避与驻留、plutil/defaults 校验配置。
- Step 5（窃密/持久化/外传）：[实测字节] 无明文 C2/URL（urls=[]、high_value_strings=[]、decrypted=[]）；[同族参考] 自复制至 ~/Library/Application Support/ 并写入 ~/Library/LaunchAgents/*.plist（RunAtLoad/KeepAlive）实现登录自启与延迟拉起，定期回连云端取回后续广告软件/更新载荷（Bundlore 等），部分版本劫持浏览器搜索与首页变现。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O(x86_64)：17 个 load command、261 个符号，api_symbols 唯一为 _popen——命令执行入口被收敛到 shell 管道，无 NSTask/posix_spawn/system 等其他执行 API。
- code_sig：signed=false、adhoc=false、signing_id=''、certs=[]、entitlements=[]——完全无签名、无权限声明，macOS 首次运行必触发 Gatekeeper 拦截。
- ZIP 结构：zip_members=['HelperModule']、macho_member='HelperModule'、dmg=null、xar_pkg=null——单向裸 Mach-O 嵌套投放，无 DMG/PKG 外壳可供签名或公证。
- 可读性边界：objc_classes=[]、objc_methods=[]、high_value_strings=[]、urls=[]、decrypted=[]、text_preview=''、pt_dossier=null——无 ObjC 元数据、无明文文案/C2、无解密脚本、无档案裁决可引用。

> **静态 vs 动态边界诚实声明**：本地字节仅直接证实三件事：HelperModule 为无签名 x86_64 裸 Mach-O、以 ZIP 单文件嵌套投放、唯一导入 API 为 _popen（deep_gt 记录 size=13,829 字节，与 MD 标题 90.7KB 口径不一致，此处以 deep_gt 为准）。弹窗文案、C2 域名、持久化路径均因编译期字符串加密/剥除不可直读（high_value_strings/urls/decrypted 全空且 pt_dossier=null），Step 2–5 的界面与命令细节已逐条标注 [同族参考]，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
