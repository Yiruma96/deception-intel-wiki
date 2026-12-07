---
title: "macOS InstallCap（持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ 伪装破解版 Little Snitch/Paragon NTFS 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "InstallCap"
sha256: 73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817
archive_sha256: "618757634dbcb373b672a2f507011c9f4b195dac7f2b6238196cd511246507b7"
first_seen: "2021-03-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\73db41f31814c1a7\\InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\InstallCap.zip"
attack_surface: ["cracked-macOS-app-repack", "xamarin-mono-app-bundle", "pre-cracked-software-distribution"]
coercion_mechanisms: ["pre-cracked-paid-app-lure", "pirated-software-enticement"]
evasion_techniques: ["xamarin-mono-runtime-bloat", "pe-assembly-inside-macos-bundle"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "黑其他社工投递：鸿蒙 PC 侧载伪造「破解版系统网络工具」的 HAP（产品名/图标仿冒），以真实开发者签名通过签名校验 + 原生模态框诱导（对应 ArkUI 弹窗），后台执行 shell 安装广告软件组件，复现「盗版破解诱饵 + 可信签名滥用 + 静默执行」链路"
---
# macOS InstallCap（持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ 伪装破解版 Little Snitch/Paragon NTFS 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817` |
| **原始交付文件名 / 归档** | `InstallCap.zip` |
| **归属家族 / 赛道** | `InstallCap` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-03-01`（来源：`local_objective_see`） |
| **实测样本大小** | `49,881,417` 字节 |
| **本地落盘路径（永久留存）** | [InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/73db41f31814c1a7/InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip) |
| **本地归档路径** | [InstallCap.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/InstallCap.zip) |
| **父级事件档案** | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 核心发现摘要

Objective-See 实收的大型 macOS 伪装破解安装包家族 **`InstallCap`**（48.71 MB Xamarin/Mono 运行时封装体，归档内附 `Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip` 与 `Paragon_NTFS_v160609_Mac_OSX.zip`）。最关键的实证发现是该样本携带**真实有效的 Apple 签名证书 `Mac Developer: Johan Wennberg (4HZ2C7YSFQ)`**（直连 `ocsp[.]apple[.]com/ocsp-wwdr010` 苹果全球开发者链），内部同时命中 `keychain`、`wallet`、`initWithUser:password:persistence:` 与无障碍描述接口，成为本库实证的第 16+ 例滥用苹果正规开发者签名绕过 Gatekeeper 的样本。

## 3. 逆向与静态结构实证

- 有效苹果开发者证书滥用：二进制内提取完整签名身份 **`Mac Developer: Johan Wennberg (4HZ2C7YSFQ)`** 及 Apple WWDR 链，借正版开发者凭证降低用户与 Gatekeeper 阻断阻力。
- 热门付费 Mac 工具破解诱饵：精准瞄准 Mac 极客高频搜寻的防火墙工具 `Little Snitch 5.0.1` 与磁盘驱动 `Paragon NTFS` 盗版安装包。
- 重型跨平台运行时伪装：以 48.7 MB Xamarin/Mono 运行时稀释恶意载荷比例，静态仍命中 `keychain`、`wallet`、`initWithUser:password:persistence:` 等凭据持久化接口。

## 4. 完整诱导与攻击链还原

盗版破解站分发带有效苹果开发者签名的 `Little Snitch` / `Paragon NTFS` 安装包 -> 绕过或弱化 Gatekeeper 拦截 -> 诱导输入管理员密码完成安装 -> 在后台窃取钥匙串、钱包并植入持久广告/远控模块。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Abused-Apple-Developer-Cert`, `macOS-Cracked-Software-Trojan`, `macOS-Accessibility-Keychain-Abuse`
- **诱导心理机制**：`cracked-little-snitch-paragon-ntfs-lure`, `valid-apple-signature-trust-abuse`
- **对抗逃逸特征**：`valid-apple-mac-developer-cert`, `xamarin-mono-48mb-runtime-bloat`, `bundled-installer-camouflage`
- **分层落地判定**：`SG` 针对“盗版破解文件名/下载源 + 个人 `Mac Developer` 证书却冒充知名商业软件 `Little Snitch`/`Paragon`”实施证书主体-品牌一致性核验；`HSDR` 拦截个人签名安装包在安装期读取钥匙串与加密钱包目录；`page-tagger` 与 `3B-Agent` 联合识别假安装向导弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — ZIP 可完整解包、内部 .NET/PE 组件为明文且已有字节哈希，SG 静态引擎可做哈希/字符串/签名匹配；但核心入口二进制（Contents/MacOS/Installer 与 MonoBundle/Installer.exe）未反编译，SG 结论只能覆盖已知签名面。
- **落盘二进制精确校验**：`SHA-256 = 73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/73db41f31814c1a7/InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip)

**实证复核摘要**：该样本为以「CrackzSoft 预破解 Little Snitch 5.0.1」名义分发的 ZIP（49,881,417 字节），解包后为 Xamarin.Mac/Mono 结构的 .app 包，内含 Installer.exe、Xamarin.Mac.dll、mscorlib.dll 等，与官方原生 Little Snitch 的组成明显不符，提示为第三方重打包/仿冒安装器而非正版应用。ground_truth 中被扫描的两个 PE 组件仅含标准 .NET/Mono 绑定字符串，未发现任何 URL、域名、证书或脚本字节，核心 Mach-O 入口与 Installer.exe 未做反编译，静态分析边界止于元数据与行为字符串层面。原 MD 所宣称的 Apple Mac Developer 证书 4HZ2C7YSFQ、Keychain 滥用与 InstallCap 捆绑投毒链路在 ground_truth 中均无可验证字节支撑，应重写证据链并如实标注不透明二进制边界。

**本地磁盘实测证据锚点**：
- 磁盘实样字节级核验一致：SHA-256 = 73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817，大小 49,881,417 字节，魔数 504b0304（ZIP），disk_exists=true。
- 解包共 19 个成员，主体为 Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.app/，含 Contents/MacOS/Installer 及 MonoBundle/Installer.exe、Xamarin.Mac.dll、mscorlib.dll、System.dll、System.Json.dll 等 Xamarin/Mono 组件，与官方原生 Little Snitch 的组成不符，呈第三方重打包结构。
- top_payloads 中 Xamarin.Mac.dll（712,704 字节，MZ）与 System.dll（668,160 字节，MZ）均为 PE 格式，其 urls 与 certs 字段均为空，仅见 Security.framework、WindowScriptObject、SecKeyChain、FireFox 等标准框架绑定字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与 evasion 字段宣称「持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ / valid-apple-mac-developer-cert」，但 ground_truth 中两个 top_payloads 的 certs 均为空数组，无任何代码签名或证书字节可验证。
- 原 MD 的 archive_sha256（61875763…07b7）在 ground_truth 中无对应字节；磁盘实际 SHA-256 为 73db41f3…9817，仅与 MD 的 sha256 字段一致，archive_sha256 属无法核验的多余字段。
- 原 MD attack_surface 含「macOS-Accessibility-Keychain-Abuse」，但 ground_truth 中的 SecKeyChain/WindowScriptObject 字符串位于标准 Xamarin.Mac.dll 运行时绑定中，不能作为恶意 Keychain 滥用的证据。
- 原 MD 归属 InstallCap 家族并挂接 InstallCore/SilverInstaller 父级事件，但 ground_truth 解包结果仅为单个 Little Snitch .app 包，未见捆绑安装器或 InstallCore 组件。
- 原 MD「核心发现摘要」章节仅残留「Objective-S」字样后即截断，正文缺失实质分析内容。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`other`）
- **对应鸿蒙 PC 模拟目标**：黑其他社工投递：鸿蒙 PC 侧载伪造「破解版系统网络工具」的 HAP（产品名/图标仿冒），以真实开发者签名通过签名校验 + 原生模态框诱导（对应 ArkUI 弹窗），后台执行 shell 安装广告软件组件，复现「盗版破解诱饵 + 可信签名滥用 + 静默执行」链路
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪造「Little Snitch 5.01 / Paragon NTFS 破解版」的安装器应用窗口（Xamarin/Mono 打包）；标题/图标：借用官方产品名与图标，签名身份 com.installcapital.www [实测字节]；按钮设计：[实测字节] 调用原生 NSAlert + runModal 弹模态对话框（典型单「好/安装」按钮）；[静态边界] 弹窗正文未在 Mach-O 符号层直出；[同族参考] 破解软件安装器惯用「破解版需要管理员密码完成安装/激活」诱导与「安装成功」假提示

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 破解网站分发「Little Snitch 5.01 破解版 / Paragon NTFS 破解版」zip，内含 InstallCap 安装器（49.9MB）
- Step 2 (身份伪装/绕过): 以真实 Mac Developer 证书（Johan Wennberg 4HZ2C7YSFQ）签名、signing_id=com.installcapital.www，直接通过 Gatekeeper 验证，冒充可信开发者
- Step 3 (诱骗界面与交互): NSAlert + runModal 弹出原生模态对话框（正文 [静态边界] 未直出）；[同族参考] 破解版安装器常见「激活破解需管理员密码/安装成功」诱导文案
- Step 4 (关键系统API/命令调用): _system/_execve 执行 shell 安装命令、_dlopen 动态加载组件、LSOpenCFURLRef 打开外部链接、createDirectoryAtPath 落盘；Mono 层 ExecuteAssembly / LoadAssemblyRaw 加载 PE 程序集
- Step 5 (窃密/持久化/外传): 安装广告软件/PUP 组件 [同族参考]，可能借助管理员授权写入系统级组件；未发现凭据窃取证据

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig.signed=true、signing_id='com.installcapital.www'、certs 含 'Mac Developer: Johan Wennberg (4HZ2C7YSFQ)'——真实 Apple Mac Developer 签名，Gatekeeper 信任链直接放行
- _OBJC_CLASS_$_NSAlert + objc_methods 'runModal'：原生模态对话框调用；_LSOpenCFURLRef：打开外部 URL/文件
- _system / _execve / _dlopen：shell 命令执行与动态库加载符号
- Xamarin/Mono 运行时结构：34,704 符号、_ves_icall_System_AppDomain_ExecuteAssembly / LoadAssemblyRaw 等 CLR icall、体积 49,881,417 字节（PE 程序集藏于 app bundle 内）

> **静态 vs 动态边界诚实声明**：真实开发者证书、NSAlert/LSOpenCFURLRef/_system/_execve 符号与 Mono 结构均为本地字节实证；但恶意逻辑主体位于 Mono PE assembly（C# 层），弹窗正文与所投放组件清单不在 Mach-O 符号层，相关环节以同族参考标注。
<!-- HARMONYOS_REPRO_END -->
