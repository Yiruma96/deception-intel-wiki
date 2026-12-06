---
title: "[sample] Cerberus 2024 (com.wood.area / 501eb3e8) 冒充Playstore+系统无障碍服务名直写土耳其语祈使句“请授予权限”与原生脱壳恐吓逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Cerberus"
platform: "Android"
sha256: "501eb3e8474ddd35728b11248df2e9629afb6852b9281940059fcae7b9043522"
package: "com.wood.area"
parent_event: "../[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Cerberus__501eb3e847.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__501eb3e847"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_package_install", "android_sms_call"]
coercion_mechanisms: ["imperative_command_as_service_name", "webview_all_attacks_security_scare", "blank_component_labels"]
evasion_techniques: ["native_libbyteaidt_dex_loader", "reflection_classloader_override", "double_space_empty_labels", "blank_a11y_description"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
