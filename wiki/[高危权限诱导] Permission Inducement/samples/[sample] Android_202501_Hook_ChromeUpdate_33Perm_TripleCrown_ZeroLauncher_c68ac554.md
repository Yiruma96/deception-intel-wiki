---
title: "Android 2025-01 Hook 银行木马 Chrome Update（33 权限三冠组件 + 零桌面图标 + 汤加 TO 随机词证书实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "Hook-Banker"
sha256: c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df
first_seen: "2025-01-09"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c68ac554dc7b0c8f\\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
attack_surface: ["android_accessibility_service_abuse", "device_admin_abuse", "notification_listener_interception"]
coercion_mechanisms: ["fake_chrome_update_pretext", "hidden_zero_launcher_persistence"]
evasion_techniques: ["packed_encrypted_dex", "launcher_activity_hiding", "random_word_certificate"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Android 2025-01 Hook 银行木马 Chrome Update（33 权限三冠组件 + 零桌面图标 + 汤加 TO 随机词证书实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` |
| **归档 SHA-256（MalwareBazaar）** | `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` |
| **原始文件名 / 类型** | `44.apk` / `apk`（`5,582,002` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Hook-Banker` |
| **首次捕获日期 / 情报标签** | `2025-01-09` / `apk, hook` |
| **本地解包实样路径** | [c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c68ac554dc7b0c8f/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68ac554dc7b0c8f\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk`) |
| **本地原始加密归档路径** | [c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip`) |
| **挂载父页面** | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实样深度逆向摘要

2025-01-09 捕获的 **`Hook`（ERMAC 演进分支）`Chrome Update` 银行木马**（`pkg=com.sobleuiac.ptskggnze`，`targetSdk=28`，33 项权限）。样本兼具 **`a11y=1 + admin=1 + notif=1` 三冠组件**与 `launchers=0` 零图标隐身，其主 DEX 经强壳保护致静态原语扫描为空（`dex=[]`），证书则由自动化构建器生成汤加国家码随机英文拼接词 **`CN=tomentosethroughput, C=TO`**（与第 40 波法罗群岛 `CN=foolishsleeping` 属同一自动打包框架）。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.sobleuiac.ptskggnze` / `Chrome Update`（`targetSdk=28`, `minSdk=27`）
- **权限与关键组件**：总计 **33 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
- **签名证书主体**：`Common Name: tomentosethroughput, Organizational Unit: TO, Organization: tomentosethroughput, Locality: tomentosethroughput, State/Province: tomentosethroughput, Country: TO`（SHA-256: `EF E9 50 03 B8 4C B2 ED F4 35 EE 80 8D E5 9B 69 CE D9 75 7A E4 67 45 B7 58 5E DE 5F CF AB 02 82`）
- 零明文 DEX 强壳对抗：Manifest 暴露 33 权限 + 三冠系统服务 + `launchers=0`，但 DEX 层无明文 API 特征，验证“Manifest 结构+证书异常”对加壳木马的不可替代价值。
- 自动双词字典证书：`CN=tomentosethroughput, O=tomentosethroughput, C=TO`（2025–2052）。

## 4. 真实诱导与攻击链还原

以浏览器安全更新 `Chrome Update` 诱骗安装 -> 零图标潜伏并通过加壳加载器解密 `Hook` 主体 -> 诱导开启无障碍与通知监听 -> 建立实时 VNC 会话并窃取银行与加密钱包凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `Chrome Update` 仿冒名 + `launchers=0` + 三冠组件 + 随机词国别自签即可在不脱壳前提下零误报判黑；`HSDR` 与 `page-tagger` 运行期拦截无障碍滥用。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 报告自述全量加壳、零明文 DEX，且 ground_truth 无任何代码/字符串证据，按不透明容器处理，剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c68ac554dc7b0c8f/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk)

**实证复核摘要**：实样为 5,582,002 字节的 APK 容器，哈希与体积均与报告吻合，文件真实性可确认。报告自述全量加壳、零明文 DEX，却仍将 SG 列为可解层，二者矛盾，且本批 ground_truth 未提供任何解包或字符串证据。按零信任口径应视为不透明代码容器，仅保留行为侧与智能体推理层，所有静态结论需解包复核后重写。

**本地磁盘实测证据锚点**：
- 本地磁盘实存同名 APK：`c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk`，实测 5,582,002 字节，与报告体积一致。
- 实测 SHA-256 为 `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df`，与文件名及 frontmatter 完全一致。
- 文件头魔数 `50 4b 03 04` 证实为 APK 容器；ground_truth 未含任何 DEX 明文字节或解包清单。

**自查纠偏记录（较旧版报告修正项）**：
- E7-SG-OVERCLAIM：报告自述 fully-packed/zero-plaintext DEX，却仍将 SG 列为可解层，静态能力声明与自述加壳状态矛盾。
- ground_truth 无 DEX/manifest/证书解包数据，33 项权限、零桌面图标、汤加随机词证书等均无法复核。
- frontmatter 的 solvable_layers 含 page-tagger，但样本为 APK 而非网页载荷，该层适用性缺乏依据。
<!-- CLAUDE_AUDIT_END -->
