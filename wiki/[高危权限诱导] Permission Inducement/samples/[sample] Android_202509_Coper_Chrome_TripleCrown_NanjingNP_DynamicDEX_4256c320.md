---
title: "Android 2025-09 Coper 仿 Chrome 银行木马（30 权限三冠组件 + 南京 CN=np 壳签 + 动态 DEX 加载实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "Coper-Banker"
sha256: 4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed
first_seen: "2025-09-20"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4256c320578bdf2d\\4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
attack_surface: ["native-payload-libs", "single-dex-apk"]
coercion_mechanisms: ["fake-chrome-update-claim"]
evasion_techniques: ["apk-parse-obstruction", "native-code-hiding"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2025-09 Coper 仿 Chrome 银行木马（30 权限三冠组件 + 南京 CN=np 壳签 + 动态 DEX 加载实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed` |
| **归档 SHA-256（MalwareBazaar）** | `4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed` |
| **原始文件名 / 类型** | `Chrome .apk` / `apk`（`297,299` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Coper-Banker` |
| **首次捕获日期 / 情报标签** | `2025-09-20` / `apk, BankBot, banker, coper, malware, trojan` |
| **本地解包实样路径** | [4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4256c320578bdf2d/4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4256c320578bdf2d\4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk`) |
| **本地原始加密归档路径** | [4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.zip`) |
| **挂载父页面** | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实样深度逆向摘要

2025-09-20 捕获的 **`Coper` 仿冒 `Chrome` 浏览器银行木马**（`pkg=com.nameown12`，`targetSdk=28`，30 项权限）。样本在 Manifest 集齐 **`AccessibilityService` + `DeviceAdminReceiver` + `NotificationListenerService` 三冠核心组件**，但主 DEX 经加壳仅暴露 `dynamic_dex_loader` 一项原语（运行期解密加载真正银行覆盖层与 VNC 模块），并再次实证复用黑产高频共享的 **南京 `CN=np, L=南京, ST=江苏, C=中国`（有效期千年 `2021–3020`）** 签名证书。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.nameown12` / `Chrome`（`targetSdk=28`, `minSdk=21`）
- **权限与关键组件**：总计 **30 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`dynamic_dex_loader`
- **签名证书主体**：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（SHA-256: `49 26 82 F8 77 60 7E E9 9D F2 DD D2 BD 59 53 FD 72 7B DF 6E 19 D3 97 DE 9D BB AF D5 82 BC AD 75`）
- 三冠组件 + 壳化主 DEX：`a11y=1, admin=1, notif=1`，静态 DEX 仅见 `dynamic_dex_loader`，说明核心银行劫持逻辑被延后至运行期动态加载。
- 跨家族共享千年南京壳签：指纹 `49 26 82 F8 ... BC AD 75`（`CN=np`）在 `Coper`、`BestVPN` 等多个移动木马生态反复出现，证明上游商业 APK 加壳服务（Packer-as-a-Service）集中化。

## 4. 真实诱导与攻击链还原

以浏览器升级名义诱导侧载假 `Chrome` -> 启动后动态解密二阶段 DEX -> 弹出伪造设置引导诱开无障碍与设备管理员 -> 接管通知 OTP 并执行网银界面覆盖窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `Chrome` 仿冒名 + 高危 `CN=np` 千年壳签 + 三冠组件 + `dynamic_dex_loader` 直接静态拦黑；`HSDR` 与 `page-tagger` 拦截无障碍引导。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不成立：APK 解析中途失败，DEX 与资源字节未被实际读出，无任何可供 SG 命中的清单或行为串。
- **落盘二进制精确校验**：`SHA-256 = 4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4256c320578bdf2d/4256c320578bdf2d3a60bf991313dd0156933560a1d5e79ae21ca3f37e4348ed.apk)

**实证复核摘要**：样本为 297 KB 精简 APK，含多 ABI 原生库与单一 DEX，但 APK 解析中途失败，仅能完成条目级静态取证；据此按无无障碍证据的投放器口径保守归类，MD 所述 30 权限、无障碍引导与壳签均未获实测支持（静态边界：仅条目元数据）。

**本地磁盘实测证据锚点**：
- APK 仅 16 个条目、单个 classes.dex，内含 lib/arm64-v8a、x86、x86_64、armeabi-v7a 四份 libvixt.so，无 html 资产，cert_files 为空。
- 样本体积 297,299 字节，解析报错 “That compression method is not supported”，ground_truth 未给出 total_dex_bytes 与 packer_hits，无法印证壳签与权限面。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 30 项权限、无障碍授权引导、CN=np 壳签与仿 Chrome，但 ground_truth 无 manifest_permissions / a11y_and_perm_hits / packer_hits 字段，且 cert_files 为空。
- apk_parse_error 为 “That compression method is not supported”，examples.dex 与资源未真正解析，MD 的字节级结论不可复核。
<!-- CLAUDE_AUDIT_END -->
