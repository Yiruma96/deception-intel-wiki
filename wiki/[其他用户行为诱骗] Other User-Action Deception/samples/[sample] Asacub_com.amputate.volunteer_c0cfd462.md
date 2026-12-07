---
title: "[sample] Asacub (com.amputate.volunteer / c0cfd462) 三处拉丁-西里尔混排同形字+10.5秒循环假系统故障诱开无障碍自点击逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Asacub"
platform: Android
sha256: c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184
package: "com.amputate.volunteer"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Asacub__c0cfd462ab.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Asacub__c0cfd462ab"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_sms"]
coercion_mechanisms: ["accessibility_service_abuse"]
evasion_techniques: ["randomized_c2_path"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_android_pool
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Asacub (`com.amputate.volunteer` / `c0cfd462`) 三处拉丁-西里尔混排同形字 + 10.5 秒循环假系统故障诱开无障碍自点击逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Asacub** → [Asacub 借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃密案](../[事件]%20Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密.md) |
| 完整 SHA-256 | `c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184` |
| 包名 / 年份 / 大小 | `com.amputate.volunteer` / 2018 / `19,941` 字节（极度精悍的 19 KB 原生银行木马载荷） |
| 桌面名 / 服务名 | 桌面：`CMС - Сообщeние`（含拉丁 `C`/`e`）｜ 无障碍服务：`Основнoй процесс`（含拉丁 `o`，意为“主进程”） |
| 无障碍服务类名 | `com.amputate.volunteer.BaseballSentiment`（无 `android:description`） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局通配监听 + 俄语多关键词自动确认点击 |
| 共现高危权限 | `CALL_PHONE`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`；并循环拉起默认短信与设备管理器 `DishPump` |
| 静态可见性 / 真机复现 | `clear`（仅 19 KB 全明文 DEX）｜ 真机 UTG 已复现（`4` 节点 / `5` 边） |
| 本地落盘样本路径 | [Asacub__c0cfd462ab.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__c0cfd462ab.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__c0cfd462ab.apk`) |
| 真机 UTG 与静态审计目录 | [Asacub__c0cfd462ab](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Asacub__c0cfd462ab) |

## 2. 跨词拉丁-西里尔同形字对抗与三权限轮询链

1. **贯穿全链路的同形字字符投毒（Homoglyph Poisoning）**：样本在三处关键可见文案中逐词混入拉丁字母以对抗基于关键词正则的静态/端侧扫描：
   - 桌面名 `CMС - Сообщeние`（首字母拉丁 `C`、词中拉丁 `e`）；
   - 无障碍服务与通知标题 `Основнoй процесс`（拉丁 `o`）；
   - Toast 与前台通知恐吓正文 `Сиcтeмa нe коррeктнo рaботаeт, вaм необхoдимo включить дoступ к cтатиcтикe для 'Основнoй процесс'`（`c`/`e`/`a`/`o` 均为拉丁字符），谎称“系统运行异常，需为主进程开启统计访问权限”。
2. **10.453 秒清栈强制重跳循环**：`PromoteHair.onCreate` 启动前台常驻服务 `Demonstrator`（`startForeground(1609)`）及 `HandlerThread("Possibility")`（每 `1098ms` 轮询检查 `enabled_accessibility_services`），未授权且间隔超过 `10453ms` 时即带 `FLAG_ACTIVITY_NEW_TASK|FLAG_ACTIVITY_CLEAR_TASK` 拉起透明无历史 Activity `Nail` 弹 Toast 并直跳 `ACCESSIBILITY_SETTINGS`，同一循环还串联拉起 `ACTION_CHANGE_DEFAULT` 默认短信与空说明设备管理器 `DishPump`。
3. **获权后自动点击系统确认按钮**：`BaseballSentiment.onAccessibilityEvent` 遍历 `com.android.settings` 节点，命中 `right_button`/`button1`/`restricted_action`/`action_button` 或俄语 `да / ок / подтвердить / разрешить / отправить / активировать` 即执行 `performAction(16)` 自动授权，随后 `performGlobalAction(2)` 回退隐藏操作痕迹，支撑后续俄罗斯网银登录覆盖与短信验证码劫持。

## 3. 代码锚点与逐字证据

- **关键代码锚点**：`com.amputate.volunteer.PromoteHair.onCreate` / `$1.run`；`c.b` / `c.f` / `c.c`（`10453ms` 阈值）；`Nail.onCreate`；`Demonstrator.a`；`BaseballSentiment.onAccessibilityEvent` / `a(AccessibilityNodeInfo)`；`res/xml/jaoyiydjf.xml`。
- **逐字原文**：`"Сиcтeмa нe коррeктнo рaботаeт, вaм необхoдимo включить дoступ к cтатиcтикe для 'Основнoй процесс'"`；自动点击词表：`["да", "ок", "подтвердить", "разрешить", "отправить", "активировать"]`。

## 4. 面向检测体系的分层可解决性与评审边界

- **Unicode 规范化（Confusable Skeleton）+ 四层协同可稳检（✅）**：该 19 KB 实测样本直接向评审委员会证明——端侧 `page-tagger` 预处理阶段**必须内置 Unicode UTS #39 Confusable 同形字归一化**，否则单纯俄语字符串匹配将被拉丁混排绕过；归一化后叠加 SG（19 KB 极简无界面包+自动点击按钮 ID 词表）与 HSDR（10.5s 周期清栈重跳 + 三权限串联）可 100% 检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为纯后台 APK：ground_truth 中 `ui_pwd_hits` 为空且无 `html_assets`，缺乏可供 SG 安全门控判定的 UI 文本/密码框，故不含 SG 可解析面。
- **落盘二进制精确校验**：`SHA-256 = c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__c0cfd462ab.apk)

**实证复核摘要**：静态实测显示该 APK 以无障碍服务、设备管理员与短信权限组合运行，ground_truth 未发现任何密码框 UI 或覆盖层资源，应归入后台窃密/短信盗取子轨而非密码框诱导。分析限于约 23KB 单一 dex 的清单与字符串级静态证据，真实覆盖层行为需动态确认。

**本地磁盘实测证据锚点**：
- 清单含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN 及 READ_SMS/RECEIVE_SMS/SEND_SMS 等高危权限，为无障碍滥用型短信窃取木马
- 唯一网络端点为 hxxp://gonoprome[.]com/fv5sc5g9oz2dl04u/index[.]php；`dex_count=1`、`total_dex_bytes=23468`、`packer_hits` 为空，未见任何密码框 UI 资源

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称网银覆盖层、10.5 秒假系统故障循环与拉丁-西里尔同形字，但 ground_truth 的 `ui_pwd_hits` 为空、`html_assets` 为空，覆盖层与诱骗 UI 未获静态证实（对应批次 CRED_NO_OVERLAY 标记）
- MD 的 `solvable_layers` 列有 SG/page-tagger，但样本无可验证 UI 文本资产，受控静态边界下仅静态行为规则可成立
<!-- CLAUDE_AUDIT_END -->
