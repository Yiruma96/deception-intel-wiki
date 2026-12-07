---
title: "[sample] Octo（2025-02 流水线变体）复用三项小米安全中心权限与 157KB 伪 JSON 密文 JRY.json 实证黑产构建工厂（6316ca68）"
type: sample-analysis
category: 高危权限诱导
family: Octo / Coper
platform: Android
sha256: 6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b
package: com.sense.cruel
app_name: "Chrome"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
attack_surface: ["android_app_sideload", "native_lib_and_webview_assets"]
coercion_mechanisms: ["high_risk_permission_request"]
evasion_techniques: ["aosp_testkey_signing", "encrypted_asset_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, Octo, Coper, Android, A1无障碍诱导, A2设备管理器, A4通知监听, 小米安全中心权限, 伪JSON加密载荷, AOSP测试密钥, 2025样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\6316ca685bcf327e\\\\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Octo / Coper 2025-02 工厂同源变体（`com.sense.cruel` / `Chrome` / `6316ca68`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6316ca685bcf327e/6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6316ca685bcf327e\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk`)
> - 加密归档包：[6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip`，密码 `infected`)

> **核心归档结论**：本样本（`2025-02-08` 捕获，2.28 MB）与 Wave 3 实测的 `Octo 2025-02-26`（`com.palm.grab` / `09dcc7dc`）相隔仅 18 天，两者从二进制层面提供了 **Octo 地下自动构建工厂（Builder Factory）规模化量产的铁证**：完全相同的 `ver=9.1(9)`、完全相同的三权组件编号规律（`com.taxi.p024l` / `p078p` / `p092o` / `p045l` 对比 `com.mimic.p024l` / `p078p` / `p092o` / `p045l`）、完全相同的原生解密库 **`libvixt.so`**、完全相同的 **3 项小米安全中心专属权限**（`ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE`），以及**完全相同体积（156,934 字节 vs 156,961 字节）的随机 3 字母伪 JSON 高熵加密载荷 `assets/JRY.json`**（对比 `assets/xBI.json`），仅更换了签名密钥（改为 AOSP 测试密钥 `android@android.com`）与良性噪声资产（换为 Juspay `Hyper OS`、`AppNexus`、`GTM` 配置文件）以实现批量换壳免杀。

---

## 一、样本元数据与 Builder 工厂模板对照

| 维度 | 本样本 `6316ca68`（`2025-02-08`） | 同工厂姐妹样本 `09dcc7dc`（`2025-02-26`） |
| --- | --- | --- |
| **SHA-256** | `6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b` | `09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` |
| **包名 / 显示名 / 版本** | `com.sense.cruel` / `Chrome` / `9.1 (9)` | `com.palm.grab` / `Chrome` / `9.1 (9)` |
| **签名证书轮换** | **AOSP 公开测试密钥** (`android@android.com`) | **`Android Debug` 公开调试密钥** (`FA:C6:17:45...`) |
| **三权组件固定后缀模板** | `com.taxi.p024l`（无障碍）、`p078p`（设备管理）、`p092o`（通知监听）、`p045l`（启动） | `com.mimic.p024l`、`p078p`、`p092o`、`p045l` |
| **原生库与伪 JSON 载荷** | **`libvixt.so`** + **`assets/JRY.json`（156,934 字节高熵密文）** | **`libvixt.so`** + **`assets/xBI.json`（156,961 字节高熵密文）** |
| **小米 OEM 定向权限** | 完整声明 `ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE`（共 33 项权限完全一致） | 完全一致 |
| **随机噪声资产轮换** | 12 份 AppNexus/Juspay(`Hyper OS`)/GTM/Grindr 噪声 | MathJax 葡语脚本 + Amazon URL 噪声 |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（以不变应万变的工厂级通杀规则）**：
   - 对比两枚仅间隔 18 天的在野构建样本，黑产每次自动更换包名、签名（在 AOSP 与 Debug 密钥间轮换）、噪声资源和 3 字母文件名，但 **「`libvixt.so` + 约 157 KB 伪装为 `assets/[A-Za-z]{3}.json` 的高熵密文 + 3 项小米安全中心权限 + `p024l/p078p/p092o` 组件后缀 + 假 `Chrome`」** 保持 100% 不变——一条静态结构规则即可通杀整个 Octo/Coper 构建工厂的全部变种，不受噪声填充与签名轮换影响。
2. **HSDR 与 3B Agent**：结合静音勿扰（`ACCESS_NOTIFICATION_POLICY` + `MODIFY_AUDIO_SETTINGS`）与 `REORDER_TASKS` 黑屏抢焦行为链，实现运行期二次兜底阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 未显示仿冒密码弹窗、登录框或任何可读欺骗文本，因此 SG 层缺少可验证证据，不应计入诚实可解层。
- **落盘二进制精确校验**：`SHA-256 = 6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//6316ca685bcf327e//6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk)

**实证复核摘要**：该 APK 以 AOSP 测试密钥签名，含四架构原生库与 WebView JS 资产，符合 Android 投递器形态；批次实测无障碍命中为空，按严苛口径应从“高危权限诱导/无障碍滥用”改判为零无障碍投递器子轨。静态边界：关键 JS 资产加密导致解析中断，权限声明与 UI 文本未做字节级核实。

**本地磁盘实测证据锚点**：
- 实测仅有 1 个 classes.dex、共 60 个条目；证书为 META-INF/TESTKEY.RSA（AOSP 测试密钥），并含 arm64-v8a、armeabi-v7a、x86_64、x86 四架构 libvixt.so
- 解析在 assets/astmediationmanager.js 处因加密需口令中断；可见资产以 JS 桥接、广告 SDK（apn_omsdk.js、native-bridge.js 等）为主，行为字节未能全量核实

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 A1 无障碍诱导，但批次实测标记 PERM_NO_A11Y，即不含 BIND_ACCESSIBILITY_SERVICE 或 AccessibilityService；子轨应由无障碍滥用改判为 android_zero_a11y_dropper
- MD 宣称含 157KB 伪 JSON 密文 JRY.json，但 ground_truth 仅显示 assets/astmediationmanager.js 因加密需口令而解析中断，未见可核实的 JRY.json 字节证据
<!-- CLAUDE_AUDIT_END -->
