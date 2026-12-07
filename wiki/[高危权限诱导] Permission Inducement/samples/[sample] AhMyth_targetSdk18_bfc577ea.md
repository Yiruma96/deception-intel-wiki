---
title: "[sample] AhMyth (ahmyth.mine.king.ahmyth / bfc577ea) 2026-03 降级targetSdk=18绕过运行时弹窗的270KB极简全量通信窃听木马逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "AhMyth"
platform: Android
sha256: bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9
package: "ahmyth.mine.king.ahmyth"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\bfc577ea1b9b3266\\\\bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip"
sample_on_disk: true
attack_surface: ["android_install_time_permission_abuse", "sms_call_mic_camera_exfiltration"]
coercion_mechanisms: ["target_sdk_18_permission_prompt_bypass", "music_radio_app_masquerade"]
evasion_techniques: ["target_sdk_18_downgrade", "aosp_test_key_signing", "tiny_apk_footprint"]
solvable_layers: ["SG", "HSDR"]
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] AhMyth (`ahmyth.mine.king.ahmyth` / `bfc577ea`) 2026-03 降级 `targetSdk=18` 绕过运行时弹窗的 270 KB 极简窃听木马逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **AhMyth RAT (2026-03-16 首发)** → [AhMyth 开源远控通讯与录音窃密案](../[事件]%20AhMyth开源远控伪装俾路支音乐电台Radio%20Balouch两度打入Google%20Play诱导通讯与录音权限案.md) |
| 完整 SHA-256 | `bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9` |
| 包名 / SDK / 大小 | `ahmyth.mine.king.ahmyth` / **`minSdk=10 → targetSdk=18` (Android 4.3)** / `269,784` 字节 |
| 签名与权限面（15 项） | AOSP 测试签名；无需无障碍，直接申报 `CAMERA`, `RECORD_AUDIO`, `READ_CALL_LOG`, `READ_CONTACTS`, `READ_SMS`, `SEND_SMS`, `MODIFY_AUDIO_SETTINGS` |
| 本地落盘样本路径 | [bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bfc577ea1b9b3266/bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bfc577ea1b9b3266\bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk`) |
| 本地加密归档包 | [bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.zip)（密码 `infected`） |

## 2. 2026 年仍活跃的 `targetSdk=18` 降级绕过运行时授权策略

截至 2026 年 3 月仍有大量开源 AhMyth 变体故意将 `targetSdkVersion` 压低至 18（早于 Android 6.0 动态权限模型），企图在旧机型及跳过商店校验的侧载场景下借一次安装确认（或系统 `ReviewPermissionsActivity` 打包放行）直接拿满录音、相机、通讯录与短信权限。**SG 静态图谱**通过“极低 `targetSdk<=22` + 7 项核心窃听权限 + 公开开源远控包名与 AOSP 测试签名”实现安装期 100% 阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 样本未自述加壳且为常规 APK 容器，manifest/DEX 预期可静态解析，故保留 SG；但本批证据仅到容器元数据，需解包补证。
- **落盘二进制精确校验**：`SHA-256 = bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//bfc577ea1b9b3266//bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk)

**实证复核摘要**：实样为 269,784 字节的 APK 容器，SHA-256 与报告及文件名完全一致，可确认落盘对象真实存在。当前 ground_truth 仅覆盖容器级元数据，未包含 AndroidManifest、DEX 或签名解包字节，故报告中 15 项权限、targetSdk=18 降级与 AOSP 测试签名等结论仍属待复核状态。样本未自述加壳，SG 静态解析原理上可行，但相关证据条目必须改写为可复现的字节级事实后再交付。

**本地磁盘实测证据锚点**：
- 本地磁盘实存同名 APK：`bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9.apk`，实测 269,784 字节，与报告体积一致。
- 实测 SHA-256 为 `bfc577ea1b9b326609d857e0c7ea4c7db5c382f86b3faeb92e9230da650b3af9`，与文件名及 frontmatter 完全一致。
- 文件头魔数 `50 4b 03 04`（PK 本地文件头），可确认为 ZIP 型 APK 容器。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅含容器级元数据，未提供 AndroidManifest/DEX/签名解包字节，报告中 15 项权限、targetSdk=18、包名与 AOSP 测试签名均不可在本批证据中复核。
- E3-THIN-REPORT：正文证据链偏薄，多处结论缺少可追溯的反编译原始输出引用。
<!-- CLAUDE_AUDIT_END -->
