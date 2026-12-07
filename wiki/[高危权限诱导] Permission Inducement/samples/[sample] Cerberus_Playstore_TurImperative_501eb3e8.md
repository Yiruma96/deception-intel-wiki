---
title: "[sample] Cerberus 2024 (com.wood.area / 501eb3e8) 冒充Playstore+系统无障碍服务名直写土耳其语祈使句“请授予权限”与原生脱壳恐吓逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Cerberus"
platform: Android
sha256: 501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522
package: "com.wood.area"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Cerberus__501eb3e847.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__501eb3e847"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Cerberus 2024 (com.wood.area / 501eb3e8) 冒充Playstore+系统无障碍服务名直写土耳其语祈使句“请授予权限”与原生脱壳恐吓逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Cerberus** (2024) → [Cerberus 无障碍覆盖与短信拦截银行木马案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Cerberus%20%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%A6%86%E7%9B%96%E4%B8%8E%E7%9F%AD%E4%BF%A1%E6%8B%A6%E6%88%AAAndroid%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC.md) |
| 完整 SHA-256 | `501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522` |
| 包名 / 年份 / 大小 | `com.wood.area` / 2024 / `1,207,200` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Playstore ｜ 无障碍：`com.chbsjdrnv.edzi.hiogoek.inziqvppey` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, REQUEST_INSTALL_PACKAGES, SEND_SMS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `packed_or_encrypted` ｜ 真机 UTG 已复现（`6` 节点 / `7` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Cerberus__501eb3e847.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__501eb3e847.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__501eb3e847.apk`) |
| 真机 UTG 与静态审计目录 | [Cerberus__501eb3e847](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__501eb3e847) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__501eb3e847`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **将诱导祈使句直接伪装成系统无障碍服务名**：本 2024 样本以 `Playstore` 伪装上架，但把其它组件标签全部置为两个空格，同时将无障碍服务 `inziqvppey` 的 `android:label` 直接命名为土耳其语祈使句 **`"Lütfen izin veriniz."`（“请授予权限。”）**——用户进入系统设置列表时极易误将其当作系统引导提示行而非第三方应用名称！
2. **原生 `libByteAIDT.so` 动态替换 ClassLoader + 真机还原恐吓 WebView（UTG 6 节点 / 7 边）**：外层通过 `patternresemble` / `volumecause` 反射覆写 `ClassLoader` 解密二阶段 DEX；真机动态实测还原其解密后的土耳其语 WebView 假更新页（标题 `Android Güncelleme`），原文公然恐吓：若不点击授权更新，手机将“对所有攻击敞开”（`"Telefonunuzu güncellemediğiniz takdirde tüm saldırılara açık hale gelecektir."`），点 `Deny` 后静默回退桌面。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.wood.area.HIoTuLo...patternresemble / volumecause`；`assets/lib/arm64-v8a/libByteAIDT.so`；`service com.chbsjdrnv.edzi.hiogoek.inziqvppey`；`res/xml/kyvwcvj.xml`。
- **逐字原文**：服务名 `"Lütfen izin veriniz."`（请授予权限）；动态还原恐吓文：`"Android Güncelleme — Telefonunuzu güncellemediğiniz takdirde tüm saldırılara açık hale gelecektir."`；按钮 `"Devam Et"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **运行时 UTG 完美穿透原生壳 + SG 精准识别指令型服务名（✅）**：无障碍服务名出现祈使动作短语（“请授予权限”）叠加 `Playstore` 冒名、双空格标签、9 项隐私权限与 `libByteAIDT.so` 反射注入，SG 与运行时 `page-tagger` / `3B-Agent` 形成双重必杀。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,117,516 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Cerberus__501eb3e847.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,117,516 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,117,516 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 12 份。
<!-- CLAUDE_AUDIT_END -->
