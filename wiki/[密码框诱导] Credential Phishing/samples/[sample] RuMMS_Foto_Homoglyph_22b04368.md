---
title: "[sample] RuMMS (com.tower.revolution / 22b04368) 19KB极简同形字Фoтo伪装+908ms线程轮询与10秒俄语假系统故障直跳逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "RuMMS"
platform: "Android"
sha256: "22b04368651be005812dc771893c87546b2e39b7c896e9f394061aed3dd2cd87"
package: "com.tower.revolution"
parent_event: "../[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\RuMMS__22b0436865.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\RuMMS__22b0436865"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_sms_hijack", "android_call_hijack", "android_banking_overlay"]
coercion_mechanisms: ["908ms_polling_10s_zero_ui_relaunch", "fake_system_process_malfunction_scare", "persistent_system_process_notification"]
evasion_techniques: ["latin_cyrillic_homoglyph_mixing", "tiny_19kb_zero_ui_apk", "blank_a11y_description"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] RuMMS (com.tower.revolution / 22b04368) 19KB极简同形字Фoтo伪装+908ms线程轮询与10秒俄语假系统故障直跳逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **RuMMS** (2018) → [RuMMS 同形字混排与 9.8 秒死循环逼开无障碍案](../%5B%E4%BA%8B%E4%BB%B6%5D%20RuMMS%E9%93%B6%E8%A1%8C%E7%9F%AD%E4%BF%A1%E6%9C%A8%E9%A9%AC%E5%80%9F%E6%8B%89%E4%B8%81%E8%A5%BF%E9%87%8C%E5%B0%94%E5%90%8C%E5%BD%A2%E5%AD%97%E6%B7%B7%E6%8E%92%E4%B8%8E9.8%E7%A7%92%E5%91%A8%E6%9C%9F%E9%80%8F%E6%98%8E%E8%B7%B3%E6%9D%BF%E6%AD%BB%E5%BE%AA%E7%8E%AF%E9%80%BC%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D.md) |
| 完整 SHA-256 | `22b04368651be005812dc771893c87546b2e39b7c896e9f394061aed3dd2cd87` |
| 包名 / 年份 / 大小 | `com.tower.revolution` / 2018 / `19,543` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Фoтo ｜ 无障碍：`com.tower.revolution.Bring` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`4` 节点 / `5` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [RuMMS__22b0436865.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/RuMMS__22b0436865.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__22b0436865.apk`) |
| 真机 UTG 与静态审计目录 | [RuMMS__22b0436865](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/RuMMS__22b0436865) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__22b0436865`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **19.5 KB 极简无界面包 + 跨词拉丁/西里尔同形字投毒**：仅 `19,543` 字节，桌面伪装成照片应用 **`Фoтo`**（中间嵌入拉丁 `o`），无障碍服务伪装为 **`Систeмный прoцеcc`**（含拉丁 `e`/`o`/`c`，意为“系统进程”）且省略描述；恐吓正文 `Cиcтемa нe коррeктнo рaботaет...` 同样全句穿插拉丁字母对抗正则匹配。
2. **908ms 常驻自检 + 10 秒零界面强跳循环（UTG 4 节点 / 5 边）**：`WagonFrog.onCreate` 启动后台线程每 `908ms` 轮询无障碍状态，未授权则约每 10 秒零界面拉起 `InvestigationIdeal` 仅弹一条俄语“系统异常，需为系统进程开启统计访问”Toast 并直跳 `ACCESSIBILITY_SETTINGS`，同时常驻同文案通知横幅持续施压。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.tower.revolution.WagonFrog.onCreate / $1.run`；`e.f / e.b / e.c`；`InvestigationIdeal.onCreate`；`Bring.onAccessibilityEvent`。
- **逐字原文**：`"Cиcтемa нe коррeктнo рaботaет, вaм неoбходимo включить дoступ к cтaтиcтике для 'Систeмный прoцеcc'"` ｜ 服务名 `"Систeмный прoцеcc"` ｜ 桌面名 `"Фoтo"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **Unicode 同形字归一化 + 四层稳检（✅）**：19.5 KB 无界面短信/通话窃密包 + 拉丁西里尔同形字混排 + 908ms 轮询/10 秒周期强跳设置，SG 与 HSDR 均可零误报截获。
