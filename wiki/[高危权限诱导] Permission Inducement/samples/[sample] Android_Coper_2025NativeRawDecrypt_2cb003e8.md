---
title: "[sample] Android_Coper_2025NativeRawDecrypt_2cb003e8（2025 Coper原生SO解密raw加密DEX：假Google Chrome土语无障碍描述与全量随机组件名）"
category: 高危权限诱导
platform: Android
family: Coper
sha256: 2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Coper__2cb003e84f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__2cb003e84f"
source_pool: Pool02_UTG_NoA11y
package_name: "com.trybirdpene"
year: 2025
target_sdk: 30
permission_count: 29
attack_surface: ["accessibility_service_abuse", "sms_interception"]
coercion_mechanisms: ["fake_google_chrome_a11y_prompt", "turkish_enable_service_lure"]
evasion_techniques: ["native_so_raw_dex_decryption", "randomized_class_names"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_Coper_2025NativeRawDecrypt_2cb003e8（2025 Coper原生SO解密raw加密DEX：假Google Chrome土语无障碍描述与全量随机组件名）

> **一句话画像**：2025 年 `Coper` 29 权限原生加壳实样（`com.trybirdpene` / `Google Chrome`，SDK 30，`Android Debug` 签名）：一阶段仅留原生 SO 解密器与全随机命名类，运行期从 `res/raw` 解密二阶段 DEX 并在无障碍列表中冒充 `Google Chrome` 配合土耳其语 `Erişebilirlik Servisileri Etkinleştirme` 诱导开启。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Coper` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.trybirdpene` / `2025` / `SDK 30` / `29 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Chrome` / `Google Chrome（service android:label=@string/a，与桌面名同源）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `521,323` 字节 |
| 本地 APK 实体路径 | [Coper__2cb003e84f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__2cb003e84f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__2cb003e84f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Coper__2cb003e84f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__2cb003e84f`) |
| 挂载主事件档案 | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实际攻击手法与静态逆向实证

- **原生 SO 解壳 + 同源土语错拼实证**：进一步扩充 2025 年静态加壳不可见样本（Static-Opaque）的实证比例基线。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.trybirdpene 与宣称品牌无关；类名/资源名全量随机化（p067f、p084t、XDfabYriJQnd、qozuqxiyiripeynm、jtldryhvhihtez）；无障碍描述使用土耳其语“Erişebilirlik Servisileri Etkinleştirme”，面向土耳其语用户定向投放；无障碍服务 label 直接复用应用显示名“Goo
- **核心申请链摘要**：一阶段仅剩加密壳与 Manifest，借 native 解密 raw 资源加载二阶段 DEX，并把无障碍服务在系统中伪装成“Google Chrome”、用土耳其语描述诱导启用，实际引导流程全部藏于二阶段且静态不可还原。
- **命中的原子行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_native_so_raw_dex_unpacker, android_turkish_chrome_a11y_spoof`
  - 诱导/胁迫机制：`turkish_google_chrome_a11y_service_masquerade`
  - 规避与对抗特征：`native_library_raw_resource_dex_decryption, fully_randomized_classes_and_turkish_servisileri`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 一阶段可见仿冒 Google Chrome 的土耳其语无障碍服务诱导文案（Erişebilirlik Servisileri Etkinleştirme）与伪装组件名，具备 SG 可识别的社工诱导特征位。
- **落盘二进制精确校验**：`SHA-256 = 2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__2cb003e84f.apk)

**实证复核摘要**：基于 ground_truth 元数据可确认其为具备无障碍+设备管理+短信读写广播+通知监听多重高敏权限组合的 Android 无障碍滥用样本，与 Coper 2025 变体画像吻合，核心分类无需重挂子轨。静态边界：真实二阶段载荷以 raw 资源加密并由原生 SO 运行期解密，一阶段仅加载器壳，运行期行为细节不可静态验证。

**本地磁盘实测证据锚点**：
- 实测 sha256=2cb003e84f12842e0b9b69187cf7e8287906882d2a37fe58751c72688d896c67 与 MD 一致；APK 521,323 字节、17 条目，含 classes.dex 与 4 个 ABI 的 lib/{arm64-v8a,armeabi-v7a,x86,x86_64}/libfGzsoGwEb.so，packer_hits 为空。
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN、READ_SMS/RECEIVE_SMS/SEND_SMS、QUERY_ALL_PACKAGES、WRITE_SETTINGS；manifest 权限列表另含 BIND_NOTIFICATION_LISTENER_SERVICE、BROADCAST_SMS、READ_PHONE_STATE。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标记 PACKED_OR_ZERO_DEX，但 ground_truth 的 packer_hits 为空、dex_count=1，实际为自研原生 SO 解密壳而非已知商业加壳器命中
- 二阶段 DEX 加密于 res/raw、运行期由 libfGzsoGwEb.so 解密，静态仅见一阶段加载器，真实载荷层不可解
<!-- CLAUDE_AUDIT_END -->
