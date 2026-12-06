---
title: "[sample] Chameleon (com.because.toe / 15569757) 交友+高等数学计算器双重外壳与21个大厂Launcher入口伪装逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Chameleon"
platform: "Android"
sha256: "15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d"
package: "com.because.toe"
parent_event: "../[事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15569757171999c1\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Chameleon__1556975717"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_device_admin", "android_notification_listener", "android_overlay", "android_pin_theft"]
coercion_mechanisms: ["21_brand_launcher_impersonation", "dating_and_math_calculator_decoy_shell", "dynamic_dex_a11y_lure"]
evasion_techniques: ["twenty_one_launcher_activities", "encrypted_dynamic_dex_payload", "aosp_public_test_key_signing", "lottie_web_asset_camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] Chameleon (`com.because.toe` / `15569757`) 交友 + 高等数学计算器双重外壳与 21 个大厂 Launcher 入口伪装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Chameleon (2023-04-13)** → [Chameleon 伪装诱开无障碍并阻断生物识别迫输 PIN 案](../[事件]%20Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN.md) |
| 完整 SHA-256 | `15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d` |
| 包名 / SDK / 大小 | `com.because.toe` / `minSdk=16 → targetSdk=26` / `3,629,925` 字节 |
| 桌面名与多入口伪装 | 主名：`DirtyMeets`（交友应用诱饵），Manifest 同时声明惊人的 **21 个 `launcher_activities`**（含真机 UTG 捕获的 `GmailNew`, `Facebook`, `Chrome`, `Youtube`, `Play` 等主流应用冒名入口！） |
| 签名证书 | AOSP 测试公开密钥：`CN=Android, Email=android@android.com` |
| 核心组件与权限（43 项） | 无障碍 `cb8f0fc53340b`（无 label）+ 设备管理器 `c31f33d270b03` + 通知监听 + 43 项全量隐私权限（含通话记录/短信/录音/相机/悬浮窗/安装与卸载包） |
| 资产与动态载荷 | **120 份 HTML/Lottie 资产**（如 `assets/keyboard.html` 高等数学计算器外壳：`Basic Math / Pre-Algebra / Algebra / Calculus`、`assets/history_loading.json`）+ `dynamic_dex_loader` |
| 本地落盘样本路径 | [15569757...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15569757171999c1/15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15569757171999c1\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk`) |
| 本地加密归档包 | [15569757...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip)（密码 `infected`） |
| 本地 UTG 与静态审计目录 | [Chameleon__1556975717](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Chameleon__1556975717) |

## 2. 21 个伪造大厂桌面入口 + 离线动态 DEX 与计算器合法外壳掩护

1. **静态高密度合法资产伪装**：包内塞入 120 个 Web/Lottie 合法计算器前端文件（`assets/keyboard.html` 完整实现微积分/三角函数键盘）以拉低文件熵值并迷惑人工审核；同时通过 `dynamic_dex_loader` 隐藏真正的无障碍引导与生物识别降级窃 PIN 逻辑。
2. **21 个大厂桌面入口实测确认**：本地 UTG 与静态审计交叉验证，该包共声明 21 个 Launcher 入口（运行期依次切换冒充 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play`），配合 43 项全量隐私权限与三联核心服务（A1 无障碍 + A3 设备管理 + A4 通知监听），是典型的高烈度伪装凭据木马。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：即使动态载荷在离线沙箱未触发无障碍弹窗（UTG `not_tested`），**SG 静态图谱**凭借“21 个大厂 Launcher 入口 + 43 项全量隐私权限 + 三联特权服务 + AOSP 公开测试签名 + 十六进制随机混淆类名”即可在安装期零误报直接检出。
