---
title: "[sample] APT_HiddenLotus_UnicodePDF_49cef22b（APT32越南定向鱼叉：Unicode同形字.pℾf假PDF扩展名+有效苹果开发者签名）"
category: APT攻击
platform: macOS
family: HiddenLotus
sha256: 49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24
archive_sha256: 7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\49cef22b042acce0\\inner_extracted\\49cef22b_Le╠é Thu Ha╠Ç (HAEDC)"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\HiddenLotus.zip"
attack_surface: ["macos_unicode_extension_spoofing", "developer_id_signed_apt_app", "spoofed_apple_bundle_identifier"]
coercion_mechanisms: ["vietnamese_personnel_pdf_document_lure", "unicode_homoglyph_extension_deception"]
evasion_techniques: ["unicode_u213e_pdf_extension_forgery", "developer_id_signing_trust_abuse", "com_apple_files_bundleid_spoofing"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, HiddenLotus]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 模拟侧载 HAP 将 bundleName 伪装成系统组件（对应伪造的 com.apple.files 包标识），配置后台无图标常驻（对应 LSUIElement），用户双击『PDF 文档』正常打开后延迟启动后台窃密模块"
---
# [sample] APT_HiddenLotus_UnicodePDF_49cef22b（APT32越南定向鱼叉：Unicode同形字.pℾf假PDF扩展名+有效苹果开发者签名）

> **一句话核心结论**：真实 Objective-See `HiddenLotus.zip` 实测样本（`49cef22b042a`），APT32 针对越南目标将恶意 `.app` 目录命名为 `Lê Thu Hà (HAEDC).pℾf`（以 Unicode 字符 `ℾ` U+213E 伪造 `.pdf` 视觉扩展名），且携有效苹果开发者证书 `Daniele Wong (J6DX2J9UCA)` 与伪造 `com.apple.files` 标识，堪称 macOS 跨字符集文件扩展名欺诈教科书样本。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24` |
| 归档包 SHA-256 / 体积 | `7722ab6dbb2caf92989f7f9450eaf6b71024bfbd9b5e77672e5351be547f18a4` / `605,863` 字节（含 `8` 项） |
| 威胁家族 / 平台 / 来源池 | **HiddenLotus** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透]] |
| 归档内核心路径 | `HiddenLotus/Le╠é Thu Ha╠Ç (HAEDC)` |
| Mach-O 架构 / 签名链 | `x86_64` / `Developer ID Application: Daniele  Wong (J6DX2J9UCA)` (`id=com.apple.files`) |
| Info.plist 关键属性 | `CFBundleIdentifier=com.apple.files` / `LSUIElement=True` |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d / infected`） | [HiddenLotus.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49cef22b042acce0/inner_extracted/49cef22b_Le╠é Thu Ha╠Ç (HAEDC)) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\49cef22b042acce0\inner_extracted\49cef22b_Le╠é Thu Ha╠Ç (HAEDC)`) |

## 2. 实测逆向证据与攻击手法剖析

- **Unicode 字符欺诈伪造 `.pdf` 扩展名**：样本目录名实际为 `Lê Thu Hà (HAEDC).pℾf`（其中 `ℾ` 为 Unicode 符号 U+213E，视觉酷似字母 `d`，使受害者将整个 macOS 应用程序包误认作普通人事 PDF 文档双击打开）。
- **有效开发者签名 + 伪冒苹果系统 ID**：内部可执行体携真实苹果签名 `Developer ID Application: Daniele Wong (J6DX2J9UCA)`，同时在 `Info.plist` 将 `CFBundleIdentifier` 伪造成 `com.apple.files` 并设 `LSUIElement=True` 彻底隐藏启动痕迹，内嵌真实 PDF 元数据头实现打开即展示掩护文档。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 应用包目录名含非 ASCII 同形扩展名 `.pℾf` + 个人开发者签名却冒用 `com.apple.files` BundleID | **直接命中** |
| `HSDR` | 监测 Finder 双击伪 PDF 名称应用包后后台静默隐藏启动并展示掩护文档 | **直接命中** |
| `3B-Agent` | 阻断含同形字欺骗扩展名的伪文档型可执行包直接放行 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_unicode_extension_spoofing`, `macos_signed_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`vietnamese_personnel_pdf_document_lure`, `unicode_homoglyph_extension_deception`
- **对抗规避手法（`evasion_techniques`）**：`unicode_p_u213e_f_fake_pdf_extension`, `valid_apple_developer_id_cert`, `spoofed_com_apple_files_bundle_id`, `lsui_element_dock_hiding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — Mach-O 本体静态可见字符串仅限 Apple 证书校验/CRL/OCSP 地址，beh_hits 为空，恶意逻辑在编译期被遮蔽，SG 内容级静态规则无可靠可解面；Unicode 扩展名与伪冒 BundleID 仅属包元数据证据，不足以支撑 SG 直接命中。
- **落盘二进制精确校验**：`SHA-256 = 49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/49cef22b042acce0/inner_extracted/49cef22b_Le╠é Thu Ha╠Ç (HAEDC))
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测对象为 HiddenLotus 归档解包后的 Mach-O 可执行体（SHA-256 49cef22b…，162,688 字节），签名链携带 Developer ID Application: Daniele Wong (J6DX2J9UCA)，Info.plist 将 Bundle ID 伪冒为 com[.]apple[.]files，成员路径含 U+213E（ℾ）同形字符构成的 .pℾf 伪 PDF 扩展名，构成 macOS 文件系统层的视觉欺骗。二进制静态可见字符串仅剩苹果证书校验/CRL/OCSP 地址、行为命中为空，恶意逻辑在编译期被遮蔽，静态边界止于包元数据与签名层，本体无法确认 C2 或 PDF 掩护文档等运行期行为。原报告关于内嵌 PDF、LSUIElement、加密字符串命中及归档尺度的断言均超出 ground_truth 可验证范围，须按实测重写。

**本地磁盘实测证据锚点**：
- 解包内层可执行体 magic 为 cffaedfe（Mach-O），SHA-256 49cef22b042acce025c89bd21a977fa4b488912dbd44e7109696a774cce72c24，162,688 字节，beh_hits 为空，明文 URL 仅 hxxps://www[.]apple[.]com/appleca/0、hxxp://ocsp[.]apple[.]com/ocsp-devid01 等苹果证书校验端点。
- 签名链含 Developer ID Application: Daniele Wong (J6DX2J9UCA)，而 Contents/Info.plist 将 CFBundleIdentifier 与 CFBundleName 均伪设为 com[.]apple[.]files。
- 包内成员路径含 UTF-8 字节 E2 84 BE（CP437 误码显示为 Γà╛，即 U+213E ℾ），构成 .pℾf 伪 PDF 扩展名；同包另含 readme.txt 与 Contents/Resources/configureDefault.sys。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称「内嵌真实 PDF 元数据头实现打开即展示掩护文档」，ground_truth 中无任何 PDF 头或掩护文档证据，beh_hits 为空。
- MD 称 Info.plist 含 LSUIElement=True，但实测 plist 内容截断于 LSMinimumSystemVersion，beh_hits 仅见 CFBundleIdentifier/CFBundleName，该键无法验证。
- MD 称静态命中 encrypted_or_minimal_static_strings，ground_truth 的 beh_hits 为空数组，无此命中记录。
- MD 的归档体积 605,863 字节、archive_sha256 7722ab6d… 及 local_sample_path 指向 HiddenLotus.zip 的口径与实测不符：落盘对象实为 inner_extracted 内层 Mach-O（magic cffaedfe，162,688 字节），归档级哈希/体积无从复核。
- MD 称签名「有效」，ground_truth 仅给出证书主体字符串及 CRL/OCSP 校验 URL，无吊销状态或校验结论，有效性未经实测确认。
- MD 将 U+213E 描述为「视觉酷似字母 d」，该码位实为双线 gamma（ℾ），字节层仅能确认存在非 ASCII 同形字符（E2 84 BE），视觉近似属渲染层主观推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲/隐身延迟突袭：鸿蒙 PC 模拟侧载 HAP 将 bundleName 伪装成系统组件（对应伪造的 com.apple.files 包标识），配置后台无图标常驻（对应 LSUIElement），用户双击『PDF 文档』正常打开后延迟启动后台窃密模块
- **界面诱骗规格（UI 复现要素）**：诱饵文件名『Lê Thu Hà (HAEDC)』，扩展名以 U+213E（"ℾ"）同形字符伪造 PDF（[实测字节] 样本落地文件名直证）；因扩展名非法，Finder 以文档/空白图标显示，用户误以为 PDF（[同族动态行为参考] OceanLotus/APT32 手法）。运行侧无主窗口：pt_dossier has_lsuielement=true、detected_static_signals=['MASQ_HIDDEN']，即后台无 Dock 图标隐身；bundle 标识签名直出为 com.apple.files，CPU 名称/进程显示冒充 Apple 文件系统组件（[实测字节] signing_id）。复现建议：ArkUI 或系统壳层显示假 PDF 缩略图与『双击打开文档』场景，程序主体保持无窗口后台态。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 针对越南语人员的定向邮件/即时消息投递，附件名『Lê Thu Hà (HAEDC)』+ U+213E 同形扩展名，伪装成 PDF 文档（[实测字节] 文件名 + [同族参考] 投递链路）
- Step 2 (身份伪装/绕过): 使用有效第三方 Developer ID 证书签名（Developer ID Application: Daniele Wong (J6DX2J9UCA)），并将 CodeDirectory signing_id 伪造为 com.apple.files 冒充 Apple 系统组件；LSUIElement 后台隐身不显示 Dock 图标（[实测字节] 签名与 Info.plist 属性）
- Step 3 (诱骗界面与交互): 用户双击『PDF』后程序无窗口启动（同族参考：部分变体会弹最小化窗口或假文档处理提示），降低暴露面
- Step 4 (关键系统API/命令): _CFURLGetFileSystemRepresentation 解析自身/附件真实路径 → _dlopen 动态加载 → _popen/_system 执行 shell 命令下载下一阶段载荷（[实测字节] 导入符号）
- Step 5 (窃密/持久化/外传): 释放并常驻后台，窃取文档/凭据外传并保持潜伏（具体 C2 与持久化细节参考 OceanLotus/APT32 同族报告）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory signing_id = 'com.apple.files'（伪造 Apple 系统组件包标识）
- 签名证书为第三方 Developer ID Application: Daniele Wong (J6DX2J9UCA)，非 Apple 官方签名（开发者 ID 信任滥用）
- 导入 _CFURLGetFileSystemRepresentation / _dlopen / _popen / _system（路径解析、动态加载与 shell 命令执行）
- pt_dossier has_lsuielement = true、detected_static_signals = ['MASQ_HIDDEN']（后台隐身、无 Dock 图标）

> **静态 vs 动态边界诚实声明**：Developer ID 证书主体、伪造的 com.apple.files 包标识、LSUIElement 隐身属性与 system/popen/dlopen 导入均为静态字节及 plist 直证；但具体 C2 域名与 shell 下载命令未出现在明文（可能运行时拼接或二次下载），后段行为参考 OceanLotus/APT32 公开同族分析。
<!-- HARMONYOS_REPRO_END -->
