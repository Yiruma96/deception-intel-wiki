---
title: "macOS MacSync Launcher.dmg（2026-07 极简 115KB GPT 镜像与 whale-complex-site 投递实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "MacSync"
sha256: 12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900
archive_sha256: "9da4943ab7bdf1ec86a390bdd005d500d9d719f08f60d51b6b7bce3674c51307"
first_seen: "2026-07-26"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12f1e8ea44fae73b\\Launcher.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip"
attack_surface: ["macOS-DMG-container", "unsigned-app-bundle", "generic-launcher-bundle"]
coercion_mechanisms: ["generic-installer-lure"]
evasion_techniques: ["unsigned-bundle", "compact-dmg-container"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑5 侧载包名冒充 + 延迟突袭：鸿蒙 PC 侧载一个通用名 HAP（Bundle name com.utils.Launcher 对应包名），安装后无可见界面、后台驻留，由 system() 等价调用（AbilityContext 启动 ServiceExtension 拉取远端 JXA/脚本）延迟拉起第二阶段；复刻 ad-hoc 无证书安装被系统拦截后「仍要安装」的绕过路径"
---
# macOS MacSync Launcher.dmg（2026-07 极简 115KB GPT 镜像与 whale-complex-site 投递实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900` |
| **原始交付文件名 / 归档** | `Launcher.dmg` |
| **归属家族 / 赛道** | `MacSync` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-07-26`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `117,984` 字节 |
| **本地落盘路径（永久留存）** | [Launcher.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/12f1e8ea44fae73b/Launcher.dmg) |
| **本地归档路径** | [12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip) |
| **父级事件档案** | [[[事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案]] |

## 2. 核心发现摘要

2026-07-26 捕获的 `MacSync` 家族极简安装包 `Launcher.dmg`（118 KB，MalwareBazaar 关联标签 `whale-complex-site`），采用超轻量级 GPT/MBR 分区 DMG 仅封装微型启动器 `www.app`，用于在受控钓鱼着陆页引导 macOS 用户绕过 Gatekeeper 触发二阶段 AppleScript/Mach-O 窃密链。

## 3. 逆向与静态结构实证

- 容器形态：标准 UDIF DMG（尾部 `koly` 签名，`zlib` `78 01` 低压缩流，仅 115 KB），内含 Protective MBR + Primary GPT 分区与 `www.app` 畸形占位命名。
- 家族演进印证：与 Wave 30（`40392d80` 单按钮 FDA 脚本）、Wave 32（`ed980f2f` 编译态 JXA `Wavel`）及 Wave 34（`8c5586bd` `Wavel.dmg`）构成 2026 年 7–9 月 `MacSync` 完整跨月样本时间线。
- 证书状态：未见有效 Apple Developer ID 商业签名，完全依赖挂载卷内图文引导或 ClickFix/右键打开绕过 Gatekeeper。

## 4. 完整诱导与攻击链还原

仿冒站点 `whale-complex-site` 诱导下载 `Launcher.dmg` -> 双击挂载极简磁盘镜像 -> 诱导右键打开/拖入终端执行无签名启动器 -> 在后台拉取并运行 `MacSync` 凭据与钥匙串窃取载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-App-Bundle`
- **诱导心理机制**：`generic-launcher-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`compact-zlib-dmg-container`, `unsigned-ad-hoc-bundle`, `staged-web-lure-domain`
- **分层落地判定**：`SG` 标记 <200 KB 极简无签名 DMG 且内含单字母/通用名 `.app` 启动器（如 `www.app`）；`HSDR` 监控从 `/Volumes/*` 挂载卷启动的无公证进程拉起 `osascript`/`curl`；`page-tagger` 识别下载来源页与 DMG 挂载窗口中的右键绕过/拖入终端指引；`3B-Agent` 关联下载源域名、极简 DMG 体量与首启外联行为阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽已成功解包并暴露 3 个 Mach-O，但未提取到任何行为字符串或 C2 常量，唯一 beh_hit 为标准 Apple plist DTD 声明，静态层无可判定的恶意语义面，故不标注 SG。
- **落盘二进制精确校验**：`SHA-256 = 12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12f1e8ea44fae73b/Launcher.dmg)

**实证复核摘要**：该样本字节级身份可核验：118 KB 级紧凑 GPT DMG，解包后 1.35 MB，内含 3 个未签名 Mach-O 与通用 Launcher 命名，scripts/certs/urls 均为空，行为字符串扫描未发现任何恶意明文或回连地址。因此其恶意属性目前仅能由归档来源与通用未签名安装器包装间接支撑，原报告中关于投递域名、iCloud 中转与钥匙串窃取的叙事缺乏本地字节证据，须降级为待验证假设。静态可判定面止于容器与元数据，SG 与 page-tagger 层无落地面，实际可解层仅剩 HSDR 指纹信誉与 3B-Agent 运行时行为。

**本地磁盘实测证据锚点**：
- 样本 SHA-256 与 MD 记载一致（12f1e8ea…b900），大小 117,984 字节，DMG 解包成功，解压后 1,353,728 字节，内含 3 个 Mach-O，scripts 与 certs 均为空数组。
- Info.plist 实测：CFBundleIdentifier=com.utils.Launcher、CFBundleName/Executable=Launcher、LSMinimumSystemVersion=10.15，呈现通用伪装型安装器命名。
- 行为字符串扫描零 C2/URL 命中，唯一命中为标准 XML 声明 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd，非恶意 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 初筛标记 E2-UNEXTRACTED-DMG 与本地实测矛盾：ground_truth 显示 DMG 解包成功（status ok，分区类型 0x2/0x80000005），应回写初筛状态而非按未解包处理。
- 原 MD 声称的 whale-complex-site 投递域名、iCloud 中转窃取钥匙串、虚构加密钱包 Toria 等叙述，在 ground_truth 中 urls 为空、beh_hits 仅命中 Apple 标准 plist DTD，无任何字节级对应证据，属不可验证的归属延展。
- 原 MD solvable_layers 含 SG 与 page-tagger，但样本无页面文本、无脚本、无签名证书，页面打标与静态门控均无落地面，属越层标注。
- 'unsigned-ad-hoc-bundle' 中 ad-hoc 属性无法验证：certs 为空仅能支撑'无签名证书'，不能区分 ad-hoc 自签与完全未签。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑5 侧载包名冒充 + 延迟突袭：鸿蒙 PC 侧载一个通用名 HAP（Bundle name com.utils.Launcher 对应包名），安装后无可见界面、后台驻留，由 system() 等价调用（AbilityContext 启动 ServiceExtension 拉取远端 JXA/脚本）延迟拉起第二阶段；复刻 ad-hoc 无证书安装被系统拦截后「仍要安装」的绕过路径
- **界面诱骗规格（UI 复现要素）**：窗口载体：115KB 极简 DMG，has_bg_image=false（无背景图，实测），内含单个 app bundle「Launcher」（bundle_id/executable 均为 com.utils.Launcher / Launcher，LSUIElement=false 实测）。伪装策略：不冒充具体品牌，仅用「通用启动器」中性名降低戒心；plist 无 usage_descs，无申请任何隐私权限描述。逐字文案：high_value_strings=[]、urls=[]、dmg_strings=[]，静态无任何可提取文案 [实测边界]，交互仅为标准双击启动 + 拖拽到 Applications。按钮设计：无自定义 UI；首启会被 Gatekeeper 拦截（adhoc=true、无证书），引导右键「打开」。后续诱导界面由 system() 拉取的 MacSync JXA 阶段接管 [同族参考]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 由 whale-complex-site 站点下载 Launcher.dmg（115KB 极简 GPT 镜像），挂载后拖拽 Launcher.app 到 Applications
- Step 2 (身份伪装/绕过): Bash 层 shell 脚本适配（脚本层见家族），Mach-O 侧为 ad-hoc 签名、无 Developer ID 证书、entitlements 为空，必然触发 Gatekeeper「无法验证开发者」，引导用户右键打开完成侧载；pt_dossier static_signals=MASQ_HIDDEN 标注系统马甲/隐身
- Step 3 (诱骗界面与交互): 应用本身几乎无 UI，双击即启动；部分装载形态下 LSUIElement=false 会短暂出现窗口．[同族参考] 后续 MacSync 阶段弹出假系统/FDA 诱导界面
- Step 4 (关键系统API/命令调用): Mach-O 仅导入 _system 一个符号（frameworks 为 Foundation / libobjc.A，sym_count=46），以 system() 执行 shell 命令拉取远端载荷；无 ObjC 类与 ObjC 方法
- Step 5 (窃密/持久化/外传): 第一阶段自身不含窃密逻辑（urls/strings 全空），落地后交由同族 MacSync 后续 JXA/AppleScript 完成 FDA 诱导、浏览器钱包采集与外传 [同族动态行为参考，exact_sha256 档案 MB-c023]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Info.plist：bundle_id=com.utils.Launcher，bundle_name/executable=Launcher，LSUIElement=false，usage_descs 为空
- CodeSignature：signed=true，adhoc=true，signing_id=com.utils.Launcher，entitlements=[]，certs=[]（无公证、无开发者证书实证）
- inner_machos：api_symbols=["_system"]，frameworks=["Foundation","libobjc.A"]，archs=["x86_64","arm64"]，objc_classes=[]，high_value_strings=[]，urls=[]
- dmg.has_bg_image=false；pt_dossier match_type=exact_sha256（MB-c023，cluster_size=3），static_signals=MASQ_HIDDEN

> **静态 vs 动态边界诚实声明**：bundle 身份、ad-hoc 签名、唯一导入 _system、双架构（x86_64+arm64）均为字节实证；但 system() 实际执行的命令串在 high_value_strings/urls 中为空，具体拉取地址与「拉取后由 MacSync JXA 弹 FDA/密码框」的后续链路，完全来自 exact_sha256 同族档案与家族参考，已明确标注。
<!-- HARMONYOS_REPRO_END -->
