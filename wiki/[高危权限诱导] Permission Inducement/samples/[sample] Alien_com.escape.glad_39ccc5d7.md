---
title: "[sample] Alien (com.escape.glad / 39ccc5d7) 中性名video伪装+assets/Rk.json加密载荷与印度NPCI交易密码规则逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Alien"
platform: "Android"
sha256: "39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000"
package: "com.escape.glad"
parent_event: "../[事件] Alien 集成TeamViewer远控与226应用覆盖Android银行木马.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\39ccc5d7009aefac\39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Alien__39ccc5d700"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_device_admin", "android_notification_listener", "android_overlay", "android_banking_overlay"]
coercion_mechanisms: ["neutral_video_app_disguise", "blank_a11y_description", "encrypted_attachbasecontext_payload"]
evasion_techniques: ["encrypted_rk_json_payload", "aosp_debug_cert_signing", "npci_otp_regex_rules", "webpack_js_decoy_assets"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] Alien (`com.escape.glad` / `39ccc5d7`) 中性名 `video` 伪装 + `assets/Rk.json` 加密载荷与印度 NPCI 交易密码规则逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Alien (2023-03-06)** → [Alien 集成远控与 226 应用覆盖银行木马案](../[事件]%20Alien%20集成TeamViewer远控与226应用覆盖Android银行木马.md) |
| 完整 SHA-256 | `39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000` |
| 包名 / SDK / 大小 | `com.escape.glad` / `minSdk=20 → targetSdk=29` / `1,681,197` 字节 |
| 桌面名 / 服务名 | 极简中性伪装名 **`video`** ｜ 无障碍 `ojfiq`（`label="video"`，零 description）+ 设备管理 `fnz`（空 label）+ 通知监听 `xjcpqhzmru`（乱码 `label="edxqppjkyu"`） |
| 签名证书 | `CN=Android Debug, OU=Android, O=Unknown, C=US` |
| 权限与加密载荷 | 38 项全量隐私权限；`assets/Rk.json`（`244,392` B 高熵加密载荷，由 `Application.attachBaseContext` 动态装载）+ `assets/npci/npci_otp_rules.json` + `297 KB` webpack 诱饵 JS |
| 本地落盘样本路径 | [39ccc5d7...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/39ccc5d7009aefac/39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\39ccc5d7009aefac\39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.apk`) |
| 本地加密归档包 | [39ccc5d7...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip)（密码 `infected`） |
| 本地静态审计目录 | [Alien__39ccc5d700](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Alien__39ccc5d700) |

## 2. `assets/Rk.json` 加密装载链与跨家族资产复用实证

1. **中性名 `video` 规避品牌黑名单 + 假 JSON 藏匿高熵加密 DEX**：样本不冒充银行或 Chrome，而取极简中性名 `video`，将全部无障碍实现与引导逻辑加密封装于 `assets/Rk.json`（`244 KB` 高熵二进制伪装 JSON，与 Wave 3/6 中 `Octo` 的 `xBI.json` / `JRY.json` 属同一类黑产加密加壳套路！），并在 `Application.attachBaseContext` 解密执行。
2. **内嵌 `npci_otp_rules.json` 与 297 KB Webpack 诱饵外壳**：与同月捕获的 `Sova f3fc80a8` 共享完全相同的 `assets/2.f93ccaa4.chunk.js`（`297,820` B）、`guppy-default.min.css`（`27,090` B）与 `assets/npci/npci_otp_rules.json`（`285` B，精准匹配 6–8 位 `OTP` / `Your Transaction Password`），证明二者由同一黑产 Cryptor 打包服务封装。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：SG 精准识别“中性视频工具 `video` 申请 38 项全量隐私权限 + 三联特权服务（无障碍/设备管理/乱码通知监听）+ 伪 JSON 高熵加密载荷 `Rk.json` + `Android Debug` 证书”，安装期即高危阻断。
