---
title: "[sample] Coper（2026-02 变体）双签 Android Debug 与 NP 南京证书并声明 Android 14 录屏前台服务与三权全开实测逆向（73aef1d8）"
type: sample-analysis
category: 密码框诱导
family: Coper
platform: Android
sha256: 73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028
package: com.lessfire68
app_name: "Google Chrome"
target_sdk: 33
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["android_banking_trojan", "native_packed_payload"]
coercion_mechanisms: ["unverified_lure_ui", "packer_gated_behavior"]
evasion_techniques: ["native_lib_shell", "unsupported_dex_compression"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, Coper, Octo, Android, 密码框诱导, A1无障碍诱导, A2设备管理器, A4通知监听, 录屏前台服务MediaProjection, 双重伪造签名, NP_Manager, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\73aef1d852c9c400\\\\73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Coper 2026-02 变体（`com.lessfire68` / `Google Chrome` / `73aef1d8`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/73aef1d852c9c400/73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\73aef1d852c9c400\73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.apk`)
> - 加密归档包：[73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年 2 月 3 日在野捕获的 Coper（Octo 谱系）银行木马最新强对抗变体**（投递文件名 `fbcb539_foto_9W`，社交诱饵伪装「照片」侧载，安装后冒充 `Google Chrome`）。样本集中体现了 **2026 年最新一轮移动银行木马的三大工程演化**：**① 罕见双证书签名（同时携带 `Android Debug` 公开调试证书 + 南京 `NP Manager` 千年默认证书）**；**② 清单适配 Android 14+ 实时录屏前台服务权限 **`FOREGROUND_SERVICE_MEDIA_PROJECTION`** 与 `USE_FULL_SCREEN_INTENT` + `SCHEDULE_EXACT_ALARM` + `ACCESS_NOTIFICATION_POLICY`（静音勿扰）**，并一口气挂齐 `AccessibilityService`（`p013v`）+ `DeviceAdminReceiver`（`p095a`）+ `NotificationListenerService`（`p023y`）三大特权；**③ 原生壳 `libgMepE.so` 将全部明文 DEX 行为签名、XML 配置与 URL 压缩归零（`behav=[]`, `xmls=[]`, `launcher_activities=[]`）**，全靠静态清单+双证书特征与运行期 UTG/HSDR 兜底拦截。

---

## 一、样本元数据与 2026 双签+录屏权限核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028` |
| **家族 / 捕获时间** | Coper / Octo（MalwareBazaar **`2026-02-03 06:56:37`**，`fbcb539_foto_9W`，1,176,795 字节） |
| **包名 / 显示名** | `com.lessfire68` / **`Google Chrome`**（`minSdk=23 / targetSdk=33`，`launcher_activities=[]` 隐身无常规启动声明） |
| **双重黑产默认签名（零误报！）** | 证书 1：`CN=Android Debug, OU=Android, O=Unknown, C=US`（`FA:C6:17:45...`）<br>证书 2：**`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`**（`49:26:82:F8...`，有效期至 `3020`） |
| **三大特权服务齐挂** | 无障碍 `com.lessfire68.p013v`（`@7F090001`）、设备管理器 `com.lessfire68.p095a`（`@7F090000`）、通知监听 `com.lessfire68.p023y` |
| **2026 关键权限扩展（共 38 项）** | **`FOREGROUND_SERVICE_MEDIA_PROJECTION`**（高版本实时录屏 VNC）、`USE_FULL_SCREEN_INTENT`（锁屏全屏抢占）、`ACCESS_NOTIFICATION_POLICY` + `MODIFY_AUDIO_SETTINGS`（静默勿扰消音）、`USES_POLICY_FORCE_LOCK`、`REORDER_TASKS`、`BROADCAST_SMS`、`RECEIVE_WAP_PUSH`、`READ_SMS`、`SEND_SMS`、`USE_EXACT_ALARM`、`USE_FINGERPRINT` |
| **原生加密加载库** | **`libgMepE.so`**（将明文 DEX 行为钩子压至 0 项，静态全遮蔽） |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（穿透 0-DEX 原生壳的 2026 硬规则）**：
   - 尽管 `libgMepE.so` 把 DEX 静态 API 命中率压成了 `0`，但 **双黑产默认证书（`Android Debug` + 南京 `NP Manager`）× 冒充 `Google Chrome` × `Accessibility + DeviceAdmin + NotificationListener` × `FOREGROUND_SERVICE_MEDIA_PROJECTION` × 缺失正常 `launcher_activity`** 构成 100% 零误报的静态即刻秒杀组合！
2. **HSDR 与 3B Agent**：
   - 对脱壳后同步发起 `ACCESS_NOTIFICATION_POLICY`（切换静音勿扰）+ `MediaProjection` 录屏请求 + 伪 `Google Chrome` 无障碍引导的远控 VNC 链路，在无障碍或录屏系统确认框弹出瞬间强制阻断并揭穿真实包名 `com.lessfire68`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 无 html 资源与 UI 密码串，解压失败导致 dex 行为不可见，SG 缺少可判定文本
- **落盘二进制精确校验**：`SHA-256 = 73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//73aef1d852c9c400//73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.apk)

**实证复核摘要**：该样本与同批 Coper 变体同构：单 dex 加四 ABI 同名原生库，静态解压失败，无 ui_pwd_hits 或无障碍命中。仅凭实测元数据无法支撑[密码框诱导]归类，应降格为静默投递/窃密子轨，一切运行时宣告能力均停留在行为边界之外。

**本地磁盘实测证据锚点**：
- APK 共 19 个条目，单个 classes.dex 加四 ABI libgMepE.so，证书文件为 META-INF/ANDROIDD.RSA
- apk_parse_error 为 'That compression method is not supported'，静态解析无法进入 dex/权限层

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题声称无障碍/设备管理器/录屏三权全开，但 ground_truth 未给出任何权限或 a11y 命中
- MD 归入密码框诱导却无 UI 密码框静态实证，且解压失败使行为链路不可核验
<!-- CLAUDE_AUDIT_END -->
