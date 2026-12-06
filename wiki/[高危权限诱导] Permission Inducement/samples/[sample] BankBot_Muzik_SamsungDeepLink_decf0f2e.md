---
title: "[sample] BankBot 2026 (com.starryheaded.defrauds / decf0f2e) 零宽空格Müzik+先强制通知权后三星私有无障碍深链高亮逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "BankBot"
platform: "Android"
sha256: "decf0f2e6d42f5da6ef5f77954115e5cbbb8d68edab7151cf34d28a6d49cb9f8"
package: "com.starryheaded.defrauds"
parent_event: "../[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__decf0f2e6d.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\BankBot__decf0f2e6d"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_post_notifications", "android_battery_whitelist"]
coercion_mechanisms: ["forced_notification_perm_first", "samsung_private_a11y_deeplink_highlight", "turkish_gif_guide_single_button", "trapped_lure_loop_on_refusal"]
evasion_techniques: ["per_char_u200b_zero_width_space_name", "minimal_2_permissions_footprint", "blank_a11y_description", "toast_and_exit_on_refusal"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] BankBot 2026 (com.starryheaded.defrauds / decf0f2e) 零宽空格Müzik+先强制通知权后三星私有无障碍深链高亮逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BankBot** (2026) → [BankBot 仿冒覆盖层诱开无障碍窃密案](../%5B%E4%BA%8B%E4%BB%B6%5D%20BankBot-YNRK%E4%BB%BF%E5%86%92%E6%95%B0%E5%AD%97%E8%BA%AB%E4%BB%BD%E6%A0%B8%E9%AA%8C%E8%A6%86%E7%9B%96%E5%B1%82%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%B9%B6%E8%BE%93%E5%85%A5%E9%93%B6%E8%A1%8C%E5%87%AD%E6%8D%AE.md) |
| 完整 SHA-256 | `decf0f2e6d42f5da6ef5f77954115e5cbbb8d68edab7151cf34d28a6d49cb9f8` |
| 包名 / 年份 / 大小 | `com.starryheaded.defrauds` / 2026 / `5,053,600` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Müzik（字符间插入 U+200B 零宽空格） ｜ 无障碍：`com.starryheaded.defrauds.outdancing` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `QUERY_ALL_PACKAGES, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote` ｜ 真机 UTG 已复现（`3` 节点 / `6` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [BankBot__decf0f2e6d.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BankBot__decf0f2e6d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__decf0f2e6d.apk`) |
| 真机 UTG 与静态审计目录 | [BankBot__decf0f2e6d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BankBot__decf0f2e6d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__decf0f2e6d`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **同批次 2026 构建器变体（严格 5,053,600 B 同尺寸克隆）**：与 `a0610f08` 体积逐字节一致但全量重混淆包名/类名（`com.starryheaded.defrauds` / `outdancing`），同样在 `Müzik` 字符间插入 `U+200B` 零宽空格、仅申 2 项权限且无障碍描述为空。
2. **先拿通知权再走三星私有无障碍深链高亮（UTG 3 节点 / 6 边）**：冷启动强制先获取通知权限以持续悬挂催办横幅（`"Müzik indirme işleminin aktif olabilmesi için erişebilirlik iznini veriniz."`），随后进入土耳其语+GIF 说明页 `craniate`，点击 `İzin Ver` 通过三星私有无障碍深链精准滚动高亮自身开关；拒绝则弹 Toast `"Gerekli izni vermeden uygulamayı kullanamazsınız."` 并结束/困回原诱导页。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.starryheaded.defrauds.skijoring.onResume / signifiable`；`craniate.onResume / $1.onClick`；`outdancing.onAccessibilityEvent`。
- **逐字原文**：`"Müzik indirme işleminin aktif olabilmesi için yukarıda gösterilen izni veriniz."` ｜ `"Gerekli izni vermeden uygulamayı kullanamazsınız."` ｜ `"İzin Ver"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层协同高置信检出（✅）**：SG 检出 `U+200B` 异常应用名 + 全能力手势/读屏无障碍但零描述 + 三星私有无障碍深链调用；`page-tagger` 与 `3B-Agent` 对“音乐下载强索全局无障碍 + 拒权威慑无法使用”实现跨语言稳定拦截。
