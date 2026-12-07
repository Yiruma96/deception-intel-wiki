---
title: "macOS PyStealer（Objective-See 68.2MB bvxn LZFSE 压缩膨胀型 Python 窃密 DMG 实样）"
type: sample_analysis
track: 高危权限诱导
platform: macOS
family: "PyStealer"
sha256: a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5
archive_sha256: "42e2d49c091548623661a484c8c39ebe871ae8b51cc0be87a43977aaf6808850"
first_seen: "2023-06-01"
source_pool: local_objective_see
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a7cdc1565197a7bc\\PyStealer_Empire_Transfer_12.3.23.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\PyStealer.zip"
attack_surface: ["bvxn_compressed_dmg", "unresolved_macos_payload"]
coercion_mechanisms: ["dmg_install_lure"]
evasion_techniques: ["bvxn_compression_blocks_unpack", "68mb_container_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B·ohos.permission.ACCESS_USER_FULL_DISK 过权索取：假金融/转账类应用 DMG 拖拽安装后，以『完成设置』为由诱导开启全盘访问，随后窃取浏览器凭据与钱包文件"
---
# macOS PyStealer（Objective-See 68.2MB bvxn LZFSE 压缩膨胀型 Python 窃密 DMG 实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5` |
| **原始交付文件名 / 归档** | `PyStealer.zip` |
| **归属家族 / 赛道** | `PyStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2023-06-01`（来源：`local_objective_see`） |
| **实测样本大小** | `69,870,628` 字节 |
| **本地落盘路径（永久留存）** | [PyStealer_Empire_Transfer_12.3.23.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a7cdc1565197a7bc/PyStealer_Empire_Transfer_12.3.23.dmg) |
| **本地归档路径** | [PyStealer.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/PyStealer.zip) |
| **父级事件档案** | [[[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案]] |

## 2. 核心发现摘要

Objective-See 实收的大型 macOS 窃密镜像 `PyStealer`（单 DMG 体量达 **68.23 MB**，采用 Apple 专有 **`bvxn` LZFSE** 压缩算法封装整套 Python 运行时与依赖库）。该样本直接暴露纯 zlib 解压器在面对 LZFSE (`bvxn`) 压缩 DMG 时的静态盲区，同时借近 70 MB 庞大体量绕过多数云沙箱与网关 32–50 MB 文件大小上限。

## 3. 逆向与静态结构实证

- 专有压缩格式：文件头魔数 `6276786e00020000`（ASCII `bvxn`，Apple LZFSE 压缩块）+ 尾部 `koly` UDIF 尾表 + Protective MBR/Primary GPT 分区，常规 zlib 扫描器解压字节为 0 KB（必须挂载专用 LZFSE 解码器或依赖运行时 HSDR）。
- 体量规避：68,233 KB 的单一 DMG 与 `Start.dmg`（48 KB）形成 **1,400 倍体量跨度**，说明 macOS 窃密镜像在“极致迷你逃避特征”与“打包完整 Python/Electron 运行时超限绕过沙箱”两极分化。
- 证书缺失：未在未压缩段检出有效 Apple Developer ID 签名，需诱导用户手动突破 Gatekeeper 运行。

## 4. 完整诱导与攻击链还原

以大型破解软件或效率工具名义分发 68 MB LZFSE DMG 规避大小受限沙箱 -> 诱导右键/系统设置绕过 Gatekeeper -> 启动内嵌 Python 运行时执行浏览器 Cookie、钥匙串与钱包文件窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-PyInstaller-Bundle`
- **诱导心理机制**：`cracked-utility-installer-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`lzfse-bvxn-dmg-compression`, `68mb-runtime-bloat-evasion`, `python-interpreter-bundling`
- **分层落地判定**：`SG` 需补齐 Apple LZFSE (`bvxn`) DMG 解压支持并识别打包完整 Python 解释器却无商业公证签名的超大 DMG；`HSDR` 在内嵌 Python 进程挂载后批量读取 `~/Library/Keychains` 或 Chrome/Firefox 凭据目录时实时阻断（完全不受 68 MB 静态压缩外壳影响）；`page-tagger` 与 `3B-Agent` 联合校验下载来源与 Gatekeeper 人工放行动作。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 解包失败、fs_info 为空，无任何内部明文或 UI 内容可供静态判定，SG 无特征可用，故剔除。
- **落盘二进制精确校验**：`SHA-256 = a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7cdc1565197a7bc/PyStealer_Empire_Transfer_12.3.23.dmg)

**实证复核摘要**：本地样本确为 69,870,628 字节的 bvxn 压缩 DMG，SHA-256 与落盘记录一致；但解包器明确返回 unsupported_compression，fs_info 为 null，未获得任何内部文件或字符串。因此原报告关于 PyInstaller/Python 运行时、窃密逻辑与 Gatekeeper 绕过教程的描述均处于本地静态不可见区，只能视为外部归档背景信息而非字节实证。在如实呈现证据的前提下，该样本仅保留容器元数据层证据，SG 与 page-tagger 均不应计入可解层，端侧判定需依赖 HSDR 与 3B-Agent。

**本地磁盘实测证据锚点**：
- 本地样本的 SHA-256 为 a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5，与报告一致；文件大小为 69,870,628 字节，magic 为 6276786e00020000。
- unpacked_dmg.status 为 unsupported_compression，报错类型含 0x2、0x80000007、0xffffffff，fs_info 为 null，当前解包器无法解开该镜像。
- ground_truth 未收录任何内部文件、可执行体或字符串，样本内部构成仍属未知。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将 solvable_layers 标为 SG、HSDR、page-tagger、3B-Agent，但 ground_truth 显示 DMG 解包失败（fs_info=null），无任何内部明文或 UI 内容，SG 与 page-tagger 均无实证支撑。
- 原 MD 关于 PyInstaller/Python 运行时、窃密行为与 Gatekeeper 手动绕过教程的描述，在 ground_truth 中没有任何内部文件或字符串对应，全部处于静态不可见区。
- 原 MD 概称体量 68.2 MB，而 ground_truth 实测为 69,870,628 字节（十进制约 69.87 MB），体积口径存在差异。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B·ohos.permission.ACCESS_USER_FULL_DISK 过权索取：假金融/转账类应用 DMG 拖拽安装后，以『完成设置』为由诱导开启全盘访问，随后窃取浏览器凭据与钱包文件
- **界面诱骗规格（UI 复现要素）**：[静态边界] DMG 头为 unsupported bvxn（0x80000007/LZFSE），静态未解出任何 Info.plist、背景图或内层 .app（has_bg_image=false，plists/scripts/inner_machos 全空），窗口载体与图标不可见。[同族参考] PyStealer 家族惯用『Empire Transfer』等金融转账应用名与图标制作 DMG，挂载后为标准『拖入 Applications』窗口；首次启动以『需要访问文件以完成安装』引导用户在系统设置勾选全盘访问。以上 UI 均未经本样本字节证实。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 投递 69.8MB 的 PyStealer_Empire_Transfer_12.3.23.dmg，利用 bvxn/LZFSE 压缩膨胀体积规避邮件与网关检测。
- Step 2 (身份伪装/绕过): [同族参考] 以金融转账类应用名与图标伪装；DMG 无背景图、无可读签名信息，绕过静态检测。
- Step 3 (诱骗界面与交互): [同族参考] DMG 挂载后拖拽安装，运行后引导用户授予全盘访问（TCC），无假密码框证据。
- Step 4 (关键系统API/命令调用): 静态完全不可见（LZFSE 解包失败、无内层 Mach-O）；[同族参考] 按家族推测为 PyInstaller/Python 窃密载荷调用 shell 收集命令。
- Step 5 (窃密/持久化/外传): [同族参考] 收集浏览器 Cookie/钥匙串/加密钱包并外传 C2；本样本未提取到任何 URL 或 C2 静态实证。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 文件 69,870,628 字节，SHA256 a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5
- DMG 解析状态 unsupported:['0x80000007']（bvxn/LZFSE），decompressed_bytes=0，plists/scripts/inner_machos/dmg_strings 均为空
- pt_dossier OS-112（PyStealer.zip，archive_name_match），mapped_behaviors=行为2·过权索取/绕过Picker

> **静态 vs 动态边界诚实声明**：DMG 采用不支持的 bvxn(LZFSE) 压缩，静态解包完全失败，无内层 Mach-O、脚本或弹窗字节可证；整条行为链依据 PyStealer 家族档案同族参考，需动态沙箱补证后才能升级为实测。
<!-- HARMONYOS_REPRO_END -->
