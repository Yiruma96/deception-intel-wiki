---
title: "[sample] Hydra (com.grand.thinpad / c565f4b9) 2024-03 Chrome DexProtector加密壳+北京开发者泄露证书与禁用Play Protect四步教学逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hydra"
platform: "Android"
sha256: "c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e"
package: "com.grand.thinpad"
parent_event: "../[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c565f4b9b3c6bb09\c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__c565f4b9b3"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_device_admin", "android_notification_listener", "android_overlay", "android_socks5_proxy", "android_banking_overlay"]
coercion_mechanisms: ["4step_a11y_instruction_lure", "play_protect_disable_lure", "battery_whitelist_lure", "persistent_chrome_notification"]
evasion_techniques: ["dexprotector_encrypted_dex", "blank_a11y_name_and_label", "settings_alternative_app_name", "hijacked_chinese_dev_keystore"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Hydra (`com.grand.thinpad` / `c565f4b9`) 2024-03 `Chrome` DexProtector 加密壳 + 北京开发者证书与禁用 Play Protect 四步教学逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hydra (2024-03-11)** → [Hydra 安卓银行木马诱开无障碍权限案](../[事件]%20Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md) |
| 完整 SHA-256 | `c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e` |
| 包名 / SDK / 大小 | `com.grand.thinpad` / `minSdk=26 → targetSdk=28` / `1,123,311` 字节 |
| 伪装身份与直接血缘 | 桌面：`Chrome`（5 个 Launcher 入口，备用名 `alternative_app_name="Settings"`）｜ 设备管理类 **`com.grand.snail.bot.HelperAdmin$MyHomeReceiver`**（与 Wave 7 `Hydra com.grand.snail` 100% 直接血缘！）｜ 无障碍服务名与 label 均为空 |
| 签名证书 | 疑似泄露/盗用个人证书：`CN=Zhengfa Dang, OU=Zhengfa, L=Beijing, ST=Beijing, C=CN` |
| 权限与静态/真机双重实证 | 28 项权限（三联服务 + 短信 + 悬浮窗 + 未知来源安装 + SOCKS5/录屏组件）；DexProtector 加密 DEX，但 ARSC 保留全部 26 条英文四步教学与关闭 Play Protect 拆盾原文；真机 UTG 已完整复现 |
| 本地落盘样本路径 | [c565f4b9...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c565f4b9b3c6bb09/c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c565f4b9b3c6bb09\c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.apk`) |
| 本地加密归档包 | [c565f4b9...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip)（密码 `infected`） |
| 真机 UTG 与静态审计目录 | [Hydra__c565f4b9b3](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__c565f4b9b3) |

## 2. DexProtector 加密外壳下明文 ARSC 暴露的四步教学与拆盾话术

1. **ARSC 资源表直接暴露全套诱导话术**：尽管 DEX 经商业壳 DexProtector 加密，但 `resources.arsc` 完整保留 26 条英文诱导文案：
   - 四步教学：`Step 1 - Go to "Settings"` → `Step 2 - Open "Accessibility"` → `Step 3 - Open "Installed Services"` → `Step 4 - Turn "%s" on` + 按钮 `Go to settings`；
   - 显式拆盾：`enablePlayProtect_message="To install Security update you must disable 'Scan device' option!"`；
   - 常驻通知与保活：`acc_message="Please enable Portal service under Accessibility settings"`、`enable_control_battery_usage="Enable control over your battery usage. Press 'Activate' button in the next window"`。
2. **跨变体血缘与真机实测**：设备管理器直接复用 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver`，证实 `com.grand.*` 为同一团伙持续多批重签投放（2023 `com.grand.snail` Commerzbank → 2024 `com.grand.thinpad` Chrome）；真机 UTG 实测完整重现“步骤指引页 → 系统无障碍设置 + Chrome 通知横幅施压”。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：SG 即使不脱 DexProtector 壳，单靠 `resources.arsc` 拆盾话术 + 非官方签名冒充 `Chrome`/`Settings` + 三联特权服务（含零描述无障碍）即可秒级检出；端侧 `page-tagger` 与 `3B-Agent` 在教学弹窗阶段再次稳拦。
