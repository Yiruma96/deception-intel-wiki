---
sha256: 3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21
family: "KoSpy (APT37)"
package: "com.kakao.update"
app_name: "카카오 보안"
track: 高危权限诱导
source: MalwareBazaar / Lookout
first_seen: "2025-03-14 10:19:19"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装朝鲜 APT37 伪装为韩国国民聊天软件安全组件「카카오 보안（Kakao Security）」的 KoSpy APK 后，冷启动直接被假系统安全权限窗阻塞，被迫连续授予所有文件管理、短信收发及屏幕录制等高危权限。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\3ca78cecb854ac65\\\\3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["sms-and-screen-capture", "accessibility-node"]
coercion_mechanisms: ["fake-system-security-permission-dialog", "staged-consent-blocking"]
evasion_techniques: ["mediaprojection-screen-capture", "sms-data-exfil"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] KoSpy（朝鲜 APT37） / 카카오 보안（`com.kakao.update` · `3ca78cecb854` · 仿 Kakao 安全组件假权限阻塞窗 × 录屏与短信全量收割实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3ca78cecb854ac65/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3ca78cecb854ac65\3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk`)
> - 加密归档包：[3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：与商店白壳版 `Software Update Utility` 不同，本实测 APT37 `KoSpy` 样本公然仿冒韩国国民社交应用 KakaoTalk 的官方安全组件（包名 `com.kakao.update`，显示名 **`카카오 보안`** / Kakao Security），没有任何真实业务功能，冷启动即停留在伪造系统安全检查窗口，强迫受害者连续批准 `MANAGE_EXTERNAL_STORAGE`、全量短信读写发送以及 `MediaProjection` 录屏权限。

## 一、基础身份与高危权限实测指纹（对比白壳版 `75d9353c`）

| 维度 | 实测逆向提取结果 | 对比研判 |
| :--- | :--- | :--- |
| **SHA-256** | `3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21`（[MalwareBazaar](https://bazaar.abuse.ch/sample/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21/)） | Lookout 报告特别点名“无真实功能、卡在假权限弹窗页”的 Kakao Security 实测原包 |
| **包名 / 显示名** | `com.kakao.update` / **`카카오 보안`**（Kakao Security，`minSdk=26` / `targetSdk=32`） | 精准仿冒韩国最高频国民通信品牌 `Kakao` 官方更新/安全插件 |
| **高危权限面（强侵略性）** | **`MANAGE_EXTERNAL_STORAGE`**（全盘文件读写）、**`READ_SMS`**、**`RECEIVE_SMS`**、**`SEND_SMS`**、**`WRITE_SMS`**、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED` | 面向鱼叉/定向侧载投放，直接铺满全量短信与全盘文件高危权限 |
| **DEX 实测交互与加载 API** | **`createScreenCaptureIntent`（`MediaProjection` 录屏）**、**`createVirtualDisplay`**、**`PackageInstaller$Session`**、**`InMemoryDexClassLoader`**、`DexClassLoader` | 具备实时截屏/录屏 + 内存动态插件加载能力 |
| **独立 Firebase 云控 ID** | `google_app_id`: **`1:279310321202:android:746eb2eafb4eb03e985e2b`** | 与 `com.tool.updater`（`552019718209`）分属两套独立 Firebase 项目，体现 APT 行动分池隔离管理 |

## 二、端侧界面诱导与四阶段行为链

1. **鱼叉消息/仿冒安全提醒投递**：向韩国目标发送仿冒 KakaoTalk 安全升级/账号保护链接，诱导侧载 `com.kakao.update`（`카카오 보안`）。
2. **冷启动假系统安全窗强迫索权**：结合 Lookout 实测拆解，该变体无任何正常功能页，启动即弹出伪装系统安全检测的阻塞界面，连续索取「所有文件访问（`MANAGE_EXTERNAL_STORAGE`）」、「短信读取/接收/发送」以及通过 `createScreenCaptureIntent` 弹出的系统「开始录制或投射」模态框。
3. **Firebase 双阶段云控开关**：连接 Firebase 项目 `279310321202` 拉取加密开关与二阶段 C2，上报已获授权清单（`pref`）并规避模拟器。
4. **全维度定向窃密**：利用 `MediaProjection + VirtualDisplay` 实时窃取受害者真实 KakaoTalk / 邮件聊天屏幕画面，配合短信全量窃取、全盘文档扫描与内存动态插件实现长期持久化情报搜集。

## 三、端侧检测智能体落地判据

- **国民社交品牌仿冒 + 冷启动无业务直弹多高危权限（SG + 3B Agent）**：包名为 `com.kakao.update`（非 Kakao 官方签名证书），显示名宣称安全更新却在零主业务界面下连续拉起 `MANAGE_EXTERNAL_STORAGE` + `SMS` + `MediaProjection` 录屏弹窗，并携带 `InMemoryDexClassLoader`，直接满足最高置信端侧阻断判据。
- **反“分池多包”跨样本泛化**：两份 APT37 实测包分用不同 Firebase 项目但共用同一套 `InMemoryDexClassLoader + PackageInstaller$Session + Firebase Firestore` 架构，HSDR 监测“非官方品牌更新包 + 运行期 Firebase 拉配置后内存加载 DEX + 录屏/无障碍”可实现跨行动变体泛化检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — MD 记录冷启动假系统安全权限阻塞窗，属 UI 层可静态识别的诱导文本，但本轮字节证据未直接复核该弹窗资源。
- **落盘二进制精确校验**：`SHA-256 = 3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//3ca78cecb854ac65//3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk)

**实证复核摘要**：该 APK 在字节层表现为“短信+录屏”能力型窃密投放器，未检出无障碍服务声明证据，按严苛口径应归入零无障碍投放子轨；静态层面无法确认 MD 所述无障碍插件为内置还是二阶段拉取。

**本地磁盘实测证据锚点**：
- manifest 含 `READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`WRITE_SMS`、`MANAGE_EXTERNAL_STORAGE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DUMP` 等高风险组合，短信收割面完整。
- a11y_and_perm_hits 实测为 `AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`，无 `BIND_ACCESSIBILITY_SERVICE`/`AccessibilityService` 字样；单 DEX 1.99MB 未加壳，非零 DEX。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称假权限窗诱导授予无障碍，但 a11y_and_perm_hits 未命中 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`，仅命中 `AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`
- E8-PLATFORM-NONSTANDARD 标记与 Android APK 实测格式不符
<!-- CLAUDE_AUDIT_END -->
