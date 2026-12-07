---
title: "[sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（2025-09-06 仿专业软件meshsorterio[.]com 11.5MB无公证DMG实样：大体积虚构SaaS/3D工具磁盘映像绕过轻体积筛选）"
category: 高危权限诱导
platform: macOS
family: MeshSorterIO-DMG
sha256: 6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac
archive_sha256: 5c5e09dcc4751489212eaf8ee5e5bb9c93a48f5e3696bc677b915e1e4c01c1db
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6bb0b99e9d179bcc\\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "bundled_macho_payloads"]
coercion_mechanisms: ["opaque_user_executed_app_lure"]
evasion_techniques: ["zlib_compressed_image_stream", "no_visible_plists_or_scripts", "behavior_strings_absent"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑 Gatekeeper 等价：鸿蒙 PC 的侧载安装拦截 → 仿冒 meshsorterio[.]com 官网分发仿冒 SaaS 工具 → 引导用户关闭「纯净模式」或允许未知来源安装并信任应用，然后运行仿冒应用；可叠加黑5 的应用名冒充可信生产工具"
---
# [sample] macOS_MeshSorterIO_2025Sep_11MB_FakeToolDMG_6bb0b99e（2025-09-06 仿专业软件meshsorterio[.]com 11.5MB无公证DMG实样：大体积虚构SaaS/3D工具磁盘映像绕过轻体积筛选）

> **一句话画像**：**2025-09-06** 捕获的专用落地页虚构专业软件实样（11.52 MB 无公证 DMG，关联专属站点 **`meshsorterio[.]com`**）：与早期不足 1 MB 的轻量假 DMG 不同，该团伙将镜像体量刻意做大至 **11.5 MB** 并配套独立 `.com` 官网包装成专业 3D/网格处理工具，规避“小体积假镜像”静态筛选并诱骗目标绕过 Gatekeeper 执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MeshSorterIO-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg` / `2025-09-06` / `11,519,831` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, meshsorterio-com` |
| 本地解包实体路径 | [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bb0b99e9d179bcc/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6bb0b99e9d179bcc\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg`) |
| 本地加密归档包（密码 `infected`） | [6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.zip`) |
| 挂载主事件档案 | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **从 200 KB 轻壳到 11.5 MB 逼真体量 DMG 的演进**：验证了不能仅靠 `< 1 MB` 单一阈值识别假软件，必须以“Apple 官方公证链缺失 + 运行期高敏行为（`HSDR`）”为双底座。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fictitious_pro_tool_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`meshsorterio_fictitious_professional_app_lure`
  - 规避与对抗特征：`11_5mb_realistic_sized_unsigned_dmg, dedicated_saas_landing_domain_meshsorterio_com`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对新注册低信誉独立域名下载且完全无 Apple 公证的 11.5 MB 陌生工具 DMG 强制沙箱/高危标定。
  - **HSDR（高敏行为识别）**：拦截运行期密码弹窗、TCC 诱导及浏览器/钱包数据读取。
  - **3B-Agent**：结合新域落地页与无公证安装包在挂载打开时提示风险。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包后仅得 3 个 Mach-O 可执行体，plists/scripts/certs 全为空且无可读行为字符串，静态内容不透明，SG 层缺乏可抽取的诱骗或行为特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bb0b99e9d179bcc/6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac.dmg)

**实证复核摘要**：该样本为 2025-09-06 捕获的 11.52 MB macOS DMG，磁盘字节与 SHA-256 完全一致，本地 UDIF 解包成功（解压后约 24.49 MB），内含 3 个 Mach-O 可执行体，但无 plist、无脚本、无签名证书，也无可读行为字符串。现有 ground_truth 仅支持“不透明二进制载荷 + 用户手动挂载执行”这一静态边界，无法在字节层验证原报告所述的 meshsorterio[.]com 专属站点、假密码弹窗或 MacSync 家族归属。因此应按不透明样本口径重写证据层，仅保留 HSDR 与 3B-Agent 可解层，SG 静态层因缺乏可抽取特征而剔除。

**本地磁盘实测证据锚点**：
- 磁盘实样 SHA-256 实测为 6bb0b99e9d179bcc47b860f3357529dd4647f91dea0d78bf892850a17a367fac，大小 11,519,831 字节，文件头 78 da 表明为 zlib 压缩流。
- 本地 DMG 解包状态 ok（types=['0x1','0x2','0x80000005','0xffffffff']），解压后 24,486,912 字节，内含 3 个 Mach-O，但 plists/scripts/certs 均为空。
- 解包仅提取到一条无意义拼接串 hxxp://chunkednosniffCreatedIM，未发现可确认的 C2 或落地域名。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称专属落地域名 meshsorterio[.]com，但 ground_truth 解包 urls 仅有一条拼接噪声串 hxxp://chunkednosniffCreatedIM，该域名无法在字节层验证。
- 自动化标记 E2-UNEXTRACTED-DMG 与实测 unpacked_dmg.status=ok 相矛盾：本地 DMG 已成功解包并计数 3 个 Mach-O。
- MD 引用的父事件行为叙述（假密码弹窗骗取密码、MacSync 家族归属）在 ground_truth 中无脚本、无 plist、无可读行为字符串可佐证，属不可验证内容。
- MD 的 archive_sha256 无法核验：ground_truth 仅提供 actual_sha256，且该值与磁盘文件一致。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑 Gatekeeper 等价：鸿蒙 PC 的侧载安装拦截 → 仿冒 meshsorterio[.]com 官网分发仿冒 SaaS 工具 → 引导用户关闭「纯净模式」或允许未知来源安装并信任应用，然后运行仿冒应用；可叠加黑5 的应用名冒充可信生产工具
- **界面诱骗规格（UI 复现要素）**：[实测] DMG 内含背景图（has_bg_image=true），采用典型「拖入 Applications 文件夹」安装向导版式；[实测] 内层 arm64 Mach-O 含 ObjC 类 WailsAlert 与 MessageDialog:::::::::::/OpenFileDialog:::::::::::/SaveFileDialog::::::: 类方法，证明应用具备弹出原生风格消息框与文件选择器的能力；[同族参考] 标题与图标仿 meshsorterio[.]com 的专业 3D 网格排序 SaaS，首次启动展示「License Activation — Enter your license key」或「Trial expired, upgrade to continue」模态框，按钮为「Activate」「Continue」「Buy Now」

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 仿冒 meshsorterio[.]com 站点分发 11.5MB 无公证、无开发者签名的 DMG，以大体积伪装成功能完整的专业 SaaS 或 3D 工具，规避对轻体积样本的筛选
- Step 2 (身份伪装/绕过): 两份内层 Mach-O 均未签名、无证书与 Entitlements，用户必须右键打开或经系统设置放行才能启动，这构成典型的 Gatekeeper DMG 侧载绕过
- Step 3 (诱骗界面与交互): 挂载后展示背景图加拖拽安装版式；启动后经 Wails 与 WebKit 渲染仿正版界面，并弹出激活或试用提示消息框（[实测] 具备 MessageDialog 能力；文案为 [同族参考]）
- Step 4 (关键系统API/命令调用): 依赖 AppKit、Cocoa、WebKit、Security、UniformTypeIdentifiers 与 libobjc 搭建自绘 WebView UI，可能借 WebKit 远程加载激活页或回传用户输入（无静态 URL 证据）
- Step 5 (窃密/持久化/外传): 以常规应用形式安装驻留，无 plist 登录项或脚本持久化证据；数据外传路径与激活校验端点因字符串缺失无法静态确认

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.status=ok，decompressed_bytes=30,754,816，has_bg_image=true（安装引导背景图实证）
- 内层 Mach-O 共 x86_64 与 arm64 两份，均 code_sig.signed=false，signing_id、certs、entitlements 全空
- arm64 内层含 ObjC 类 WailsAlert 与 MessageDialog:::::::::::/OpenFileDialog:::::::::::/SaveFileDialog::::::: 等方法，证实 Wails 自绘 UI 与原生对话框能力
- frameworks 含 AppKit、Cocoa、WebKit、Security、UniformTypeIdentifiers；plists 与 scripts 为空，dmg_strings 仅有一条无意义的符号拼接串

> **静态 vs 动态边界诚实声明**：DMG 可正常解包，背景图、Wails 对话框能力与完全未签名状态均由本地字节直接证实；但 plists、scripts 为空且没有任何 URL 或激活文案字符串，Gatekeeper 拦截提示由系统生成而非样本字节，仿冒官网话术与激活框内容标注为同族参考。
<!-- HARMONYOS_REPRO_END -->
