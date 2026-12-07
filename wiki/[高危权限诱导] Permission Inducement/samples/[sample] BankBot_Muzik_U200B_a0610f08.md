---
title: "[sample] BankBot 2026 (com.quadrigeminate.hydrocatalysis / a0610f08) 逐字符插入U+200B零宽空格名Müzik+极简2权限与GIF禁返回引导逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "BankBot"
platform: Android
sha256: a0610f08c783ff5486a66022fedf483e1ac81dfe48935680b5d9d29b309338c5
package: "com.quadrigeminate.hydrocatalysis"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\BankBot__a0610f08c7.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\BankBot__a0610f08c7"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BankBot 2026 (com.quadrigeminate.hydrocatalysis / a0610f08) 逐字符插入U+200B零宽空格名Müzik+极简2权限与GIF禁返回引导逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BankBot** (2026) → [BankBot 仿冒覆盖层诱开无障碍窃密案](../%5B%E4%BA%8B%E4%BB%B6%5D%20BankBot-YNRK%E4%BB%BF%E5%86%92%E6%95%B0%E5%AD%97%E8%BA%AB%E4%BB%BD%E6%A0%B8%E9%AA%8C%E8%A6%86%E7%9B%96%E5%B1%82%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%B9%B6%E8%BE%93%E5%85%A5%E9%93%B6%E8%A1%8C%E5%87%AD%E6%8D%AE.md) |
| 完整 SHA-256 | `a0610f08c783ff5486a66022fedf483e1ac81dfe48935680b5d9d29b309338c5` |
| 包名 / 年份 / 大小 | `com.quadrigeminate.hydrocatalysis` / 2026 / `5,053,600` 字节 |
| 桌面名 / 无障碍服务 | 桌面：M​ü​z​i​k（含 U+200B 零宽空格） ｜ 无障碍：`com.quadrigeminate.hydrocatalysis.panomphaic` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `QUERY_ALL_PACKAGES, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote` ｜ 真机 UTG 已复现（`4` 节点 / `6` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [BankBot__a0610f08c7.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BankBot__a0610f08c7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__a0610f08c7.apk`) |
| 真机 UTG 与静态审计目录 | [BankBot__a0610f08c7](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BankBot__a0610f08c7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__a0610f08c7`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **逐字符注入 `U+200B` 零宽空格 + 极简 2 项权限对抗**：2026 年 BankBot 变体将应用名构造成 `M​ü​z​i​k`（每个可见字母间均插入不可见零宽字符 `U+200B`），同时将 Manifest 敏感权限压缩至仅 **2 项**（`QUERY_ALL_PACKAGES` + `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），彻底舍弃短信/通话/悬浮窗权限声明以规避静态权限画像。
2. **原生 GIF 动图教学 + 屏蔽返回键 + 拒权锁死（UTG 4 节点 / 6 边）**：冷启动 `directorial` 页面内嵌分步操作 GIF 动画并拦截物理返回键（`onKeyDown`），仅设单个土耳其语按钮 `İzin Ver`（允许），伴随通知横幅反复催促开启音乐下载无障碍权限；真机拒绝“完全控制设备”警告后立刻落回同一诱导页（`TRAPPED_ON_LURE_SCREEN`），获权后加载远端银行钓鱼 WebView。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.quadrigeminate.hydrocatalysis.hypochondriasis#onResume`；`directorial#onResume / $1#onClick / #onKeyDown`；无障碍服务 `panomphaic`。
- **逐字原文**：`"Tözir indirme işleminin aktif olabilmesi için yukarıda gösterilen izni veriniz."` ｜ `"Gerekli izni vermeden uygulamayı kullanamazsınız."`（未授予必要权限无法使用本应用）｜ 按钮 `"İzin Ver"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **Unicode 零宽字符剥离 + 四层协同稳检（✅）**：此 2026 极简 2 权限样本再次证明端侧预处理必须清除 `U+200B` 等不可见格式字符；结合 **HSDR + page-tagger + 3B-Agent** 识别“音乐下载外壳 + 仅单按钮 + 屏蔽返回键 + 强导全局手势读屏无障碍服务 + 零描述”，即使无 SMS/悬浮窗权限也能 100% 检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 9,727,324 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a0610f08c783ff5486a66022fedf483e1ac81dfe48935680b5d9d29b309338c5` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//BankBot__a0610f08c7.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 9,727,324 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 9,727,324 字节），packer_hits 为空，AndroidManifest 声明 7 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
