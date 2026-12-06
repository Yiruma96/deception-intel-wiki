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
parent_event: "../[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
attack_surface: Android_A1_A2_A4_OEMBypass_And_Overlay
coercion_mechanisms: [fake_chrome_update, triple_privilege_lock, silent_dnd_hijack]
evasion_techniques: [aosp_testkey_signing, fake_json_encrypted_payload, xiaomi_security_center_perms, ad_sdk_decoy_stuffing]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, Octo, Coper, Android, A1无障碍诱导, A2设备管理器, A4通知监听, 小米安全中心权限, 伪JSON加密载荷, AOSP测试密钥, 2025样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6316ca685bcf327e\\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip"
sample_on_disk: true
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
