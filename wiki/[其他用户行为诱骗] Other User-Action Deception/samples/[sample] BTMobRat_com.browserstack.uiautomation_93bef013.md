---
sha256: 93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e
family: "BTMobRat"
package: "com.browserstack.uiautomation / app.logic.system"
app_name: "сіⲛе тѵ (西里尔+科普特异形字) / Cine TV"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2025"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装以西里尔与科普特异形字混排伪装为「Cine TV」的极简一阶段 BTMobRat 安装器后，在更新引导下批准安装未知应用并释放二阶段载荷 app.logic.system，随即被诱导开启全事件无障碍与悬浮窗权限并遭银行覆盖层窃密。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\93bef013bd47f5c7\\\\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
attack_surface: ["apk_installer_stub", "vpn_service_permission"]
coercion_mechanisms: ["side_load_install_prompt"]
evasion_techniques: ["two_stage_payload", "tiny_stub_dex"]
solvable_layers: ["3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] BTMobRat 双阶段载荷（`com.browserstack.uiautomation` `93bef013` × `app.logic.system` `87bb19f1` · 异形字品牌混淆与极简权限分阶段拆解）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/93bef013bd47f5c7/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\93bef013bd47f5c7\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk`)
> - 加密归档包：[93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：`BTMobRat` 将攻击链拆分为一阶段极简 Dropper（`com.browserstack.uiautomation`，`targetSdk=35`，用西里尔与科普特字母将 `Cine TV` 混淆为 `'сіⲛе тѵ'` 且仅申请 `REQUEST_INSTALL_PACKAGES`）与二阶段主控载荷（`app.logic.system`，显示名 `Cine TV`，挂载全事件无障碍、悬浮窗与设备管理器），先借假视频应用更新诱导放行二阶段安装以规避 Android 13–15 受限设置，再接管无障碍并叠加银行/钱包覆盖层。

## 一、双阶段实测样本对照分析

| 对比维度 | 一阶段 Dropper：`93bef013bd47` | 二阶段主木马：`87bb19f159db` |
| :--- | :--- | :--- |
| **包名 / SDK** | `com.browserstack.uiautomation`（冒用知名云测平台包名）/ **`targetSdk=35`** | `app.logic.system`（冒充系统逻辑组件包名）/ `targetSdk=34` |
| **显示名混淆特征** | **`'сіⲛе тѵ'`**（混用西里尔字母 `с/і/е/т` 与科普特字母 `ⲛ/ѵ` 视觉冒充 `Cine TV`） | 还原为清晰拉丁字符 `Cine TV` |
| **签名证书破绽** | 公开 **AOSP 测试密钥** `android@android.com`（`2008-02-29`） | 公开 **AOSP 测试密钥** `android@android.com`（`2008-07-23`） |
| **权限分布策略** | 极简隐匿：仅 `REQUEST_INSTALL_PACKAGES`、`MODIFY_AUDIO_SETTINGS`、`BLUETOOTH_ADMIN`（零无障碍、零悬浮窗！） | 权限集中爆发：`SYSTEM_ALERT_WINDOW`、`CAMERA`、`POST_NOTIFICATIONS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` + `AccessibilityService` + `DeviceAdmin` |
| **动态加载特征** | `DexClassLoader`、`InMemoryDexClassLoader` | `DexClassLoader`、`InMemoryDexClassLoader` + 大量随机词 `meta-data` 与字符串噪声（`pineconerudandelionhr` 等） |

## 二、二阶段无障碍与设备管理器配置分析（`87bb19f159db`）

在二阶段载荷 `res/xml/hammervizzxgakfqr.xml` 中检出极限全权无障碍配置：
- `android:accessibilityEventTypes="0xFFFFFFFF"` 与 `android:accessibilityFeedbackType="0xFFFFFFFF"`（订阅全部系统界面与反馈事件）；
- `android:notificationTimeout="0"`（零毫秒节流，实时采集全部键击与焦点变更）；
- 同时启用 `canRetrieveWindowContent="true"`、`canRequestTouchExplorationMode="true"`、`canRequestEnhancedWebAccessibility="true"`；
- 并在 `res/xml/dapm.xml` 预置 `device-admin` 组件用于持久化与防卸载对抗。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）防御判据

- **跨文字骨架映射破除异形字伪装（SG + `page-tagger`）**：`'сіⲛе тѵ'` 同时出现西里尔（Cyrillic）与科普特（Coptic）罕见跨文字混排，且与 AOSP 公开测试密钥 `android@android.com` 叠加，端侧静态归一化检测一旦命中“跨文字异形字混排 + 测试私钥签名”，即可一档高置信拦截。
- **单权限高 SDK 侧载安装器门控（HSDR）**：对 `targetSdk >= 34`、非官方应用商店渠道、仅申请 `REQUEST_INSTALL_PACKAGES` 却在冷启动直接弹窗诱导安装第二个 APK（且二阶段请求 `AccessibilityService` + `SYSTEM_ALERT_WINDOW`）的跨包安装链，实施父子包关联阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 全包没有任何 UI 密码框或登录相关文案，因此 SG 没有可判定的文本面，只能依据安装包的权限元数据来检测。
- **落盘二进制精确校验**：`SHA-256 = 93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//93bef013bd47f5c7//93bef013bd47f5c73e8d0a8a0dda731b88c1210c9d95802ac22ca88bb464730e.apk)

**实证复核摘要**：该项目是 BTMobRat 的一阶段安装器：17MB 的包体只有 5,168 字节 dex，并申请安装未知应用与 VPN 服务权限，未见无障碍或 UI 密码框；MD 所述二阶段载荷与银行覆盖层未经本包字节验证，因此静态层面只能审计到 manifest 元数据与桩代码的边界。

**本地磁盘实测证据锚点**：
- APK 共 17,076,574 字节、350 个条目，却只含 1 个 dex、合计 5,168 字节，符合极简安装器桩（最小化安装器）的特征。
- 权限清单中只有 REQUEST_INSTALL_PACKAGES 与 BIND_VPN_SERVICE 等条目，a11y 命中不含无障碍服务，ui_pwd_hits、urls、html_assets 全为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 ui_self_check 称会诱导用户开启全事件无障碍与悬浮窗权限并实施银行覆盖层窃密，但 ground_truth 的 a11y_and_perm_hits 只有 REQUEST_INSTALL_PACKAGES，且 ui_pwd_hits、urls、html_assets 均为空，这一行为面在本包字节中无法验证。
- MD 标注 analysis_depth=deep_manual，但本包只有 1 个 dex、合计 5,168 字节，也没有 so 文件；二阶段载荷 app.logic.system 未出现在 ground_truth 中。
<!-- CLAUDE_AUDIT_END -->
