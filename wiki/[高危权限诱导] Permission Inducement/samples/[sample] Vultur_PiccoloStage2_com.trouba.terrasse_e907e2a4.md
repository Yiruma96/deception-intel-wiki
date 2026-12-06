---
title: "[sample] Vultur (com.trouba.terrasse / e907e2a4) Piccolo二阶段载荷+四语种Antivirus Protection说明与假Play商店不兼容卸载诱饵逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Vultur"
platform: "Android"
sha256: "e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d"
package: "com.trouba.terrasse"
parent_event: "../[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e907e2a4dc7455d0\\e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_media_projection", "android_virtual_display", "android_vnc_remote_control"]
coercion_mechanisms: ["four_lang_antivirus_protection_lure", "fake_play_store_incompatibility_removal_decoy", "temporarily_unavailable_av_blocker_toast", "italian_step_by_step_html_guide"]
evasion_techniques: ["aosp_public_test_key_signing", "firebase_c2_config", "multi_language_single_description_block"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Vultur (`com.trouba.terrasse` / `e907e2a4`) `Piccolo Filemanager` 二阶段载荷 + 四语种杀毒伪装与假 Play 商店不兼容卸载诱饵逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Vultur Stage-2 Payload (2023-03-13)** → [Vultur 伪装安全应用与 VNC 控屏木马案](../[事件]%20Vultur%20伪装McAfee%20Security与短信电话混合社工VNC控屏木马.md) |
| 完整 SHA-256 | `e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d` |
| 包名 / 应用名 / 大小 | `com.trouba.terrasse` / `Piccolo Filemanager`（与 Wave 6 一阶段 Dropper `bca6f9f2` 配套的二阶段 VNC 控屏载荷！）/ `2,245,401` 字节 |
| 签名与核心能力 | AOSP 公开测试签名；无障碍 `com.trouba.terrasse.services.AcService`（`label="Antivirus Protection"`）+ 26 项权限 + `keyguard_pin_check`, `mediaprojection_capture`, `virtual_display` |
| 本地落盘样本路径 | [e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e907e2a4dc7455d0/e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e907e2a4dc7455d0\e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.apk`) |
| 本地加密归档包 | [e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e907e2a4dc7455d068b1f5a28fbda8ea8abdb30e0c19a6200083ad2fb607961d.zip)（密码 `infected`） |

## 2. 逐字话术实证：四语种杀毒伪装 + 假 Play 商店不兼容退场话术 + 杀软拦截提示

1. **单字段硬拼英/意/荷/法四语种杀毒说明**：`accessibility_service_label="Antivirus Protection"`，`accessibility_service_description` 直接把四语种拼接在同一长文本内：`"=== ENG
We are very sensitive for your safety, this service check your phone parameters from third party changes
=== IT
Siamo molto sensibili..."`；意大利语引导页原文 `html_text_start` 明确教唆步骤：`"Grazie per averci scelto. Per motivi di sicurezza è necessario attivare il servizio Protezione antivirus. Toccare Servizi installati, quindi attivare il menu Protezione antivirus"`。
2. **假“Play 商店不兼容，即将移除”烟雾弹**：资源表内嵌两条反排查诱饵弹窗（`close_dialog_message_9/10`）：`"This update is incompatible with the current version of the Play Store and will be removed"`（让用户误以为恶意插件已自动卸载，实则后台持续录屏控屏），并对受阻挡的杀软/安全页弹 `toast_blocked_package="Temporarily Unavailable"`。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：SG 检出 AOSP 测试签名 + 文件管理器却声明 `Antivirus Protection` 无障碍 + `mediaprojection`/`virtual_display`；`page-tagger` + `3B-Agent` 在意大利语分步教学与假 Play 商店不兼容弹窗处 100% 检出。
