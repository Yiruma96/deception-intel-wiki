---
title: "[sample] APT_DPRK_BeaverTailJami_0f5f0a3a（朝鲜假面试冒充Jami视频客户端盗取login.keychain-db+自动pip装包downloader.py）"
category: APT攻击
platform: macOS
family: BeaverTail
sha256: 0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132
archive_sha256: 8ed5456b7c0fe10d7e4a5b9114207839bcd65f66729d63d89f2196150eeddcf0
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0f5f0a3ac843df67\\inner_extracted\\0f5f0a3a_Jami"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\BeaverTail.zip"
attack_surface: ["macos_keychain_theft", "browser_credential_theft", "trojanized_video_meeting_app"]
coercion_mechanisms: ["video_meeting_app_impersonation"]
evasion_techniques: ["uncertified_macho_payload", "auto_pip_dependency_bootstrap", "multi_payload_decoy_package"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BeaverTail]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "对应鸿蒙 PC 模拟目标：侧载仿冒 Jami 视频会议应用（仿包名/仿图标），并在后台读取浏览器用户配置与凭据类文件后外传；以 ohos.permission.ACCESS_USER_FULL_DISK 过度索取作为演示点，复现假面试场景下的仿冒会议 App 投递链。"
---
# [sample] APT_DPRK_BeaverTailJami_0f5f0a3a（朝鲜假面试冒充Jami视频客户端盗取login.keychain-db+自动pip装包downloader.py）

> **一句话核心结论**：真实 Objective-See `BeaverTail.zip` 实测套件（21.3 MB，含冒充开源视频会议客户端的 `Jami` `0f5f0a3ac843` 与 Python 加载器 `downloader.py`），借“技术面试视频会议软件”诱饵落地，直取 `Keychains/login.keychain-db` 与浏览器钱包并外传至 `95[.]164[.]17[.]24:1224`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132` |
| 归档包 SHA-256 / 体积 | `8ed5456b7c0fe10d7e4a5b9114207839bcd65f66729d63d89f2196150eeddcf0` / `21,294,939` 字节（含 `4` 项） |
| 威胁家族 / 平台 / 来源池 | **BeaverTail** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密]] |
| 归档内核心路径 | `BeaverTail/Jami` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, keychain_theft` |
| 本地实体归档路径（密码 `infect3d`） | [BeaverTail.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0f5f0a3ac843df67/inner_extracted/0f5f0a3a_Jami) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0f5f0a3ac843df67\inner_extracted\0f5f0a3a_Jami`) |

## 2. 实测逆向证据与攻击手法剖析

- **假视频面试双载荷协同实证**：主程序 `Jami` 直接静态命中 `Keychains/login.keychain-db` 与 `browser_or_wallet_theft` 并硬编码 C2 `hxxp://95[.]164[.]17[.]24:1224`；配套 `downloader.py` 若本机缺失 `requests` 库则自动调用 `pip install requests` 自补依赖，完成与 InvisibleFerret 跨阶段衔接。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_video_meeting_app`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_job_interview_video_app_jami_lure`
- **对抗规避手法（`evasion_techniques`）**：`qt_or_native_video_app_masquerade`, `auto_pip_install_requests_bootstrap`, `hardcoded_ip_port1224_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — Jami 为未加密 Mach-O，C2 与 login.keychain-db、Chrome/Brave 配置目录均为明文字符串，SG 静态层可直接命中；但原报告声称的签名链核验、UPX 加壳与 com.apple.* 伪造标识在字节中无证据。
- **落盘二进制精确校验**：`SHA-256 = 0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0f5f0a3ac843df67/inner_extracted/0f5f0a3a_Jami)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地字节核验确认该样本为 Objective-See 收录的 BeaverTail 套件：归档含以 Jami、MiroTalk 等视频会议软件命名伪装的 Mach-O 主载荷、MiroTalk.dmg、Python 下载器 downloader.py 与 readMe.txt。Jami 明文暴露 C2 hxxp://95[.]164[.]17[.]24:1224 与 login[.]keychain-db、Chrome/Brave 配置目录路径；downloader.py 复用同一 C2，具备 ~/[.]n2/pay 落地与自动 pip 补依赖逻辑，符合 macOS 凭据窃取加加载器特征。静态边界在于未解包 MiroTalk.dmg、未做代码级反编译，且 bin_certs 为空；「假面试」与 InvisibleFerret 衔接属战役层推断，本次字节未直接验证，SG 仅可基于明文路径与 URL 字符串判定。

**本地磁盘实测证据锚点**：
- BeaverTail.zip 实测解包 4 项：BeaverTail/Jami、BeaverTail/MiroTalk.dmg、BeaverTail/downloader.py、BeaverTail/readMe.txt；Jami 为 Mach-O（magic cffaedfe07000001），SHA-256 0f5f0a3ac843df67…，大小 770,832 字节。
- Jami 二进制明文含 C2 hxxp://95[.]164[.]17[.]24:1224，以及 Chrome/Brave 用户数据目录、/Library/Keychains/login[.]keychain-db 路径字符串，命中浏览器凭据与钥匙串窃取特征。
- downloader.py 明文硬编码 host1 = 95[.]164[.]17[.]24，构造 hxxp://{host1}:1224，落盘目标为 ~/[.]n2/pay，并在缺少 requests 时自动执行 pip install requests。

**自查纠偏记录（较旧版报告修正项）**：
- 本地落盘路径未按 E1 修正：MD 的 local_sample_path/local_archive_path 仍指向 BeaverTail.zip 归档，而实测核验对象为解包后的 inner 文件 0f5f0a3a_Jami（SHA-256 0f5f0a3ac843df67…，770,832 字节）。
- MD 声称归档体积 21,294,939 字节、归档 SHA-256 8ed5456b…，ground_truth 未提供归档级哈希与体积，无法验证。
- MD 仅描述 Jami 与 downloader.py，遗漏归档成员 BeaverTail/MiroTalk.dmg 与 BeaverTail/readMe.txt（实测共 4 项）。
- MD 的 SG 行声称 UPX 加壳、com.apple.* 同形/伪造标识与签名链核验，实测 bin_certs 为空且无对应字符串证据，属超出字节事实的推断。
- MD 所称 InvisibleFerret 跨阶段衔接、假面试语境与归档密码 infect3d，均未在本次 ground_truth 中出现，无法做字节级验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC 模拟目标：侧载仿冒 Jami 视频会议应用（仿包名/仿图标），并在后台读取浏览器用户配置与凭据类文件后外传；以 ohos.permission.ACCESS_USER_FULL_DISK 过度索取作为演示点，复现假面试场景下的仿冒会议 App 投递链。
- **界面诱骗规格（UI 复现要素）**：窗口载体：Qt 原生窗口冒充 Jami 视频会议客户端（[实测字节] macho.runtimes=Qt，frameworks 含 AppKit/IOKit/Metal/OpenGL）；品牌图标与名称沿用 Jami（[MD记载]）。逐字文案：本节选静态明文中未见任何弹窗字符串（high_value_strings 仅为浏览器/keychain 路径），无法直接给出原文；依 BeaverTail 同族动态行为参考——启动或加入会议时弹出假报错/假更新提示（如『无法加入会议，需要安装更新/编解码组件』），诱导用户运行终端命令或下载更新包（[同族参考]）。按钮设计：主按钮『更新/安装』＋关闭（[同族参考]）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 在假面试招聘场景（DPRK 惯用套路）中，向受害者发送仿冒 Jami 视频会议客户端的安装包/下载链接；本地样本为解包后的 Jami 仿冒可执行体（Mach-O x86_64、Qt 运行时）。
- Step 2 (身份伪装/绕过): 二进制 code_sig.signed=false、无证书与 Entitlements、无公证；依赖用户右键『打开/仍要打开』或手动放行绕过 Gatekeeper，以知名视频会议软件外观降低戒心。
- Step 3 (诱骗界面与交互): 呈现仿 Jami 会议界面；同族样本会在启动/加入会议时抛出假报错或假更新提示，诱导执行终端命令下载更新包（静态节选无该文案，[同族参考]）。
- Step 4 (关键系统API/命令): 二进制明文字符串实测硬编码 Chrome/Brave 用户数据目录与 login[.]keychain-db 路径，运行期据此读取浏览器配置与钥匙串数据库；MD 记载配套 downloader.py 经 pip 自动装包拉起后续载荷（[MD/同族参考]，本二进制 api_symbols 为空、无符号级证据）。
- Step 5 (窃密/持久化/外传): 将 keychain 与浏览器凭据打包回传至 hxxp://95[.]164[.]17[.]24:1224，并可按指令下载后续载荷；持久化细节静态未见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O x86_64，ncmds=29、sym_count=173，runtimes=[Qt]，frameworks 含 AGL/AppKit/DiskArbitration/IOKit/Metal/OpenGL
- code_sig：signed=false、adhoc=false，entitlements=[]、certs=[]（未签名裸二进制）
- high_value_strings 实测含 'Google/Chrome/User Data'、'Google/Chrome'、'Application Support/BraveSoftware/Brave-Browser'、'login[.]keychain-db'
- urls 实测 C2：hxxp://95[.]164[.]17[.]24:1224

> **静态 vs 动态边界诚实声明**：浏览器凭据/钥匙串路径与 C2 由二进制明文字符串直接证实；但假报错/更新弹窗原文、pip 安装 downloader.py 的脚本细节与持久化方式不在静态明文中（api_symbols/objc_methods 为空），相关交互按 BeaverTail 同族动态行为标注参考。
<!-- HARMONYOS_REPRO_END -->
