---
title: "Android 2025-02 AhMyth / L3MON 仿进程管理 Process Manager（17 权限零无障碍 + 通知跳转 + 明文 C2 实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "AhMyth (L3MON)"
sha256: 0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a
first_seen: "2025-02-21"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0c258de0590aefc9\\0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip"
attack_surface: ["android_notification_listener_abuse", "domain_c2_high_port"]
coercion_mechanisms: ["claimed_fake_process_manager_lure"]
evasion_techniques: ["zero_a11y_declaration", "notification_listener_instead_of_a11y"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2025-02 AhMyth / L3MON 仿进程管理 Process Manager（17 权限零无障碍 + 通知跳转 + 明文 C2 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a` |
| **原始交付文件名 / 归档** | `build.apk` |
| **归属家族 / 赛道** | `AhMyth (L3MON)` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-02-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `271,472` 字节 |
| **本地落盘路径（永久留存）** | [0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0c258de0590aefc9/0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk) |
| **本地归档路径** | [0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip) |
| **父级事件档案** | [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |

## 2. 核心发现摘要

2025-02-21 捕获的开源移动监控套件 **`L3MON`**（`AhMyth` 衍生分支）实样 `Process Manager`（保留原始开源包名 `com.etechd.l3mon`，17 权限，`targetSdk=24`，`a11y=0, notif=1`）。静态分析直接提取其明文非标高端口 C2 端点 **`hxxp://zoonux[.]nontonlah[.]site:22222?model=`**（东南亚印尼语系域名 `nontonlah`）及 `notif_listener_jump` 原语，呈现零门槛开源监控木马在 2025 年仍广泛活跃于定向骚扰与灰产窃密的现状。

## 3. 逆向与静态结构实证

- 开源远控包名与明文 C2 铁证：`pkg=com.etechd.l3mon` 直连 `hxxp://zoonux[.]nontonlah[.]site:22222?model=`（按设备型号上报上线），未做任何包名伪装或 C2 加密。
- 系统工具伪装 + 通知监听跳转：桌面伪装 `Process Manager`，通过 `notif_listener_jump` 引导开启通知访问以持续窃取短信、通讯录、定位与第三方聊天通知。

## 4. 完整诱导与攻击链还原

以手机清理/进程优化工具诱导侧载 `Process Manager` -> 借优化后台通知为名引导打开系统通知监听权限 -> 通过 Socket.IO 长连接 `zoonux[.]nontonlah[.]site:22222` 持续监控受害者通知、录音与定位。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Notification-Listener`, `Android-OpenSource-RAT-Abuse`
- **诱导心理机制**：`fake-system-process-manager-lure`
- **对抗逃逸特征**：`zero-manifest-a11y-declaration`, `custom-highport-22222-c2`, `l3mon-opensource-rat-rebrand`
- **分层落地判定**：`SG` 针对 `com.etechd.l3mon` 等开源 RAT 默认包名及高端口 `?model=` 上线心跳直接秒级阻断；`HSDR` 拦截未签名系统优化应用读取全部第三方通知并直连动态 DNS 高端口；`3B-Agent` 兜底识别。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：单 dex 完整可读，17 项权限、通知监听组件与明文域名 C2 均可被静态门控提取。
- **落盘二进制精确校验**：`SHA-256 = 0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0c258de0590aefc9/0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk)

**实证复核摘要**：AhMyth/L3MON 马甲以通知监听组件替代无障碍服务，配合 17 项敏感权限与高端口域名 C2，呈零无障碍后台窃密（含 OTP 截获面）形态；仿冒进程管理界面之说不被静态证据支持。

**本地磁盘实测证据锚点**：
- manifest 声明 BIND_NOTIFICATION_LISTENER_SERVICE 及 READ_SMS/READ_CALL_LOG/READ_CONTACTS/CAMERA/RECORD_AUDIO 等 17 项权限，a11y 命中为零。
- 单 dex 约 510,564 字节，硬编码明文 C2 hxxp://zoonux[.]nontonlah[.]site:22222?model=，APK 仅 10 entries 且无证书文件。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称仿'进程管理'界面与通知跳转诱骗，ground_truth 可确认 BIND_NOTIFICATION_LISTENER_SERVICE 声明，但无资源/字符串证据坐实仿冒进程管理 UI。
<!-- CLAUDE_AUDIT_END -->
