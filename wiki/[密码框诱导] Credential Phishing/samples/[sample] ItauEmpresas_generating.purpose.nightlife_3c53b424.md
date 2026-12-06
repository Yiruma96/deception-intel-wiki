---
title: "[sample] Itaú Empresas 2026 (generating.purpose.nightlife / 3c53b424) 伪装System Keyboard与单空格别名+三步银行令牌引导逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Brazil_Itau_2026"
platform: "Android"
sha256: "3c53b424e3360636b76e587e594a0fe50f379df4c5d451d619c3c8588242980a"
package: "generating.purpose.nightlife"
parent_event: "../[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__3c53b424e3.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Unattributed__3c53b424e3"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_package_install", "android_banking_overlay"]
coercion_mechanisms: ["cold_start_no_cancel_native_wizard", "brand_impersonation_itau_bank", "trapped_lure_loop_on_refusal", "finish_activity_block_back"]
evasion_techniques: ["single_space_launcher_alias", "minimal_static_a11y_capability_flags", "obfuscated_intent_component_target"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Itaú Empresas 2026 (generating.purpose.nightlife / 3c53b424) 伪装System Keyboard与单空格别名+三步银行令牌引导逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Brazil_Itau_2026** (2026) → [2026 巴西 Itaú 企业银行与 S.A.C 优化页诱开无障碍窃密案](../%5B%E4%BA%8B%E4%BB%B6%5D%202026%E5%B7%B4%E8%A5%BFIta%C3%BA%E4%BC%81%E4%B8%9A%E9%93%B6%E8%A1%8C%E4%B8%8ES.A.C%E4%BC%98%E5%8C%96%E9%A1%B5%E5%80%9F%E6%9C%AA%E7%9F%A5%E6%9D%A5%E6%BA%90Session%E4%B8%8E%E5%8D%95%E6%8C%89%E9%92%AE%E5%90%91%E5%AF%BC%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%A1%88.md) |
| 完整 SHA-256 | `3c53b424e3360636b76e587e594a0fe50f379df4c5d451d619c3c8588242980a` |
| 包名 / 年份 / 大小 | `generating.purpose.nightlife` / 2026 / `9,879,893` 字节 |
| 桌面名 / 无障碍服务 | 桌面：System Keyboard（app_name；另注册 activity-alias FirstLauncherAlias 的 android:label 为单个空格 " "） ｜ 无障碍：`generating.purpose.hqbifjnoaezametghmhuyxjhggtblhbjzsjaywebuweoloxrxk2.gxkbxfxkdkdwlrnrpbtvogbzptoinyczdzwdkglciuicebwosy3.AccessService` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, CAMERA, READ_CONTACTS, READ_SMS, RECORD_AUDIO, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, REQUEST_INSTALL_PACKAGES, SEND_SMS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`4` 节点 / `6` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [Unattributed__3c53b424e3.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Unattributed__3c53b424e3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__3c53b424e3.apk`) |
| 真机 UTG 与静态审计目录 | [Unattributed__3c53b424e3](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Unattributed__3c53b424e3) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Unattributed__3c53b424e3`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **三方身份分裂与单空格别名隐匿**：安装名设为 `System Keyboard`，另挂 `FirstLauncherAlias` 将 `android:label` 设为单空格 `" "` 藏匿图标，但冷启动界面与无障碍服务却伪装成巴西企业网银安全令牌 **`Itau Empresas Suporte`**。
2. **真机 UTG 实证三步强制激活陷阱（4 节点 / 6 边）**：入口原生页无任何取消或返回入口，展示葡语三步指引（第 1 步安装 → 第 2 步允许 → 第 3 步激活并等待完成）配单一按钮 `Ativar`（多语种 `Next`/`下一个`/`التالي`）；点击后由混淆字符串动态还原系统无障碍 Intent 直跳指定组件并立刻 `finish()` 阻断回退；真机拒绝“完全控制设备”警告后反复落回同一诱导页（`TRAPPED_ON_LURE_SCREEN`）。
3. **静态弱能力位掩护全量高危权限**：尽管无障碍 XML 中 `canRetrieveWindowContent=False`、`canPerformGestures=False`，但 Manifest 仍申请了 `CALL_PHONE`、`CAMERA`、`READ_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 共 9 项全量隐私与悬浮覆盖权限。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`generating.purpose...MainActivity.onCreate` → 混淆引导 Activity `$2.onClick` → `AccessService.onServiceConnected`；`res/values/strings.xml`（`app_name` / `ordinaryifragranceu59`）。
- **逐字原文**：`"Itau Empresas Suporte"` ｜ `"System Keyboard"` ｜ `"Ativar"` / `"Next"` / `"下一个"` ｜ 入口三步葡语指引与系统完全控制警告。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层协同可稳检（✅）**：SG 精准检出“单空格 `activity-alias` + 非 Itaú 官方签名冒充企业网银 + `System Keyboard` 身份错配 + 9 项全量隐私权限”；`page-tagger` + `HSDR` + `3B-Agent` 在无取消按钮三步银行激活向导与拒权循环处 100% 拦截。
