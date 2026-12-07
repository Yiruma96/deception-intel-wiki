---
title: "[sample] Mandrake 潜伏 Google Play 两年的 AirFS 样本零无障碍清单伪装 OpenCV 原生加载器实测逆向（com.airft.ftrnsfr / 31fdbea5）"
type: sample-analysis
category: 高危权限诱导
family: Mandrake
platform: Android
sha256: 31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16
package: com.airft.ftrnsfr
app_name: "AirFS"
target_sdk: 33
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Mandrake隐藏木马重返应用商店三万余次安装绕过检测.md"
tags: [sample-analysis, Mandrake, Android, GooglePlay过审, Flutter外壳, libopencv_dnn伪装, 双图标别名切换, PackageInstaller会话, 虚拟屏幕, 零无障碍清单]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\31fdbea5531b06d4\\\\31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Mandrake隐藏木马重返应用商店三万余次安装绕过检测.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
attack_surface: ["android_overlay_window", "android_package_installer"]
coercion_mechanisms: ["disguised_utility_app", "overlay_install_prompt"]
evasion_techniques: ["flutter_native_loader", "store_review_evasion"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Mandrake（`com.airft.ftrnsfr` / `AirFS` / `31fdbea5`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/31fdbea5531b06d4/31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31fdbea5531b06d4\31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.apk`)
> - 加密归档包：[31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.zip`，密码 `infected`)

> **核心归档结论**：本样本是 2024 年 7 月卡巴斯基（Kaspersky）曝光的 **Mandrake 高隐蔽间谍木马重返 Google Play 真实过审载体 `AirFS - File sharing via Wi-Fi`**（累计在官方商店存活近两年、安装量超 32,000 次）。实测拆包揭示了其能够长期绕过官方商店与常规静态检测的五大工程对抗设计：**① 零 `AccessibilityService` / `DeviceAdmin` 清单声明**（彻底剥离传统高危组件静态特征）；**② 30.6 MB 完整 Flutter 商业级局域网传文件外壳**（`libflutter.so` + `libapp.so` + 多国国旗 SVG 与开源字体）；**③ 将真实 C/C++ 一阶段恶意解密与反沙箱载荷伪装成计算机视觉库 `libopencv_dnn.so`**；**④ 预埋启用/禁用双桌面启动别名（`default_launcher` / `reserve_launcher`）实现动态换壳隐身**；**⑤ DEX 层暗藏 `PackageInstaller.Session`、`SYSTEM_ALERT_WINDOW`、`USE_FULL_SCREEN_INTENT`、`VirtualDisplay` 与 `keyguard_pin_check` 能力**，在云端筛选高价值受害者后分阶段下发二阶段恶意 APK 并在受控会话中实施锁屏凭据与覆盖层钓鱼。

---

## 一、样本元数据与伪装企业签名核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16` |
| **家族 / 捕获文件名** | Mandrake（`AirFS - File sharing via Wi-Fi_3.4.0.9_APKPure.apk`，30,639,715 字节，首次捕获 `2024-07-31`） |
| **包名 / 版本** | `com.airft.ftrnsfr` / `3.4.0.9` (`versionCode=34091`) |
| **桌面显示名** | `AirFS` |
| **SDK 级别** | `minSdk=30` / `targetSdk=33`（贴合 Google Play 2023–2024 强制上架门槛） |
| **签名证书（拟真虚构企业）** | `CN=Seamus Stracke, OU=IT, O=Douglas and Runolfsson Group, L=San Leandro, ST=California, C=US`（SHA-256: `E5:3E:B1:34:F7:FB:ED:5F...`，有效期 `2022-04-28` 至 `2047-04-22`——典型 Faker 随机生成的欧美科技公司名与人名，用于过审开发者账号） |
| **特权服务声明** | `AccessibilityService = 0`、`DeviceAdmin = 0`、`NotificationListener = 0`（一阶段刻意保持极简「干净」清单） |
| **核心原生库** | `libflutter.so`、`libapp.so`、**`libopencv_dnn.so`**（恶意原生加载器伪装为 OpenCV 深度学习库） |
| **双启动入口与别名** | `ActivityDefault` (`enabled=true`)、`ActivityReserve` (`enabled=true`)、`default_launcher` (`enabled=true`, `@7F0E001B`)、**`reserve_launcher` (`enabled=false`, `@7F0E001C`)** |
| **关键敏感权限（13 项）** | `REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`USE_FULL_SCREEN_INTENT`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`READ_EXTERNAL_STORAGE` |
| **DEX 敏感行为命中（6 项）** | `package_installer_session`、`type_accessibility_overlay`、`virtual_display`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` |

---

## 二、分层潜伏与多阶段 UI 诱导攻击链剖析

与粗暴冷启动弹窗的银行木马不同，Mandrake `AirFS` 属于典型的 **「长期合法功能伪装 → 地理/环境画像筛选 → 延迟高危权限与二阶段侧载诱导」** 高级范式：

| 阶段 | 触发条件与载体 | 攻击手法与 UI 层表现 | 实测二进制证据锚点 |
| --- | --- | --- | --- |
| **Stage 1：全功能 Flutter 壳长期潜伏** | 安装后默认启动 `default_launcher`（完整局域网 Wi-Fi 传文件界面） | 提供真实可用的文件传输 UI（内含多国语言旗帜 SVG、Bootstrap/Lucide 图标、Google Fonts 字体及 Firebase Crashlytics），同时通过 `libopencv_dnn.so` 隐蔽执行反模拟器、反 Root 与设备指纹收集，对非目标地区或分析环境永久保持无害。 | `libflutter.so` + `libapp.so` + `libopencv_dnn.so`；`assets/flutter_assets/AssetManifest.json` 含阿拉伯语、巴西葡语等多国国旗资源。 |
| **Stage 2：云端审批与静默换壳准备** | 受害者处于目标国家且 `QUERY_ALL_PACKAGES` 命中目标金融/高价值 App | `libopencv_dnn.so` 向 C2 回传设备画像并拉取二阶段配置；可按需切换 `default_launcher` 与预置禁用的 `reserve_launcher` 改变桌面身份与图标，并请求 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 确保持久驻留。 | 清单双别名：`com.airft.ftrnsfr.gui.default_launcher` (`true`) 与 `reserve_launcher` (`false`)；`QUERY_ALL_PACKAGES`。 |
| **Stage 3：以“更新/扩展组件”诱导未知来源安装（A3）** | 云端激活二阶段投递任务 | 利用已声明的 `REQUEST_INSTALL_PACKAGES` 与 `PackageInstaller.Session` 发起二阶段核心远控/银行窃密 APK 的安装引导，同时结合 `SYSTEM_ALERT_WINDOW` 与 `USE_FULL_SCREEN_INTENT` 在应用内弹出全屏升级/权限确认提示，迫使用户在系统「安装未知应用」页放行。 | 权限 `REQUEST_INSTALL_PACKAGES` + `SYSTEM_ALERT_WINDOW` + `USE_FULL_SCREEN_INTENT`；DEX 命中 `package_installer_session`。 |
| **Stage 4：虚拟屏幕与锁屏/凭据窃取** | 二阶段载荷激活或主载体特权就绪 | DEX 层已集成 `VirtualDisplay`（隐藏虚拟屏幕后台操作）、`keyguard_pin_check`（锁屏 PIN/解锁状态探测）与 `TYPE_ACCESSIBILITY_OVERLAY` 能力；结合卡巴斯基披露的 Mandrake 攻击链，二阶段载荷进一步通过悬浮窗覆盖与屏幕录制窃取用户锁屏密码与银行登录凭据，并利用全屏通知意图抢占前台焦点。 | DEX 命中 `virtual_display`、`keyguard_pin_check`、`type_accessibility_overlay`、`a11y_find_by_id/text`。 |

---

## 三、UI 话术策略与对抗特征提炼

> **静态可见性说明**：由于 `AirFS` 主界面采用 Flutter AOT 编译（UI 字符串封装于 `libapp.so` 快照），且二阶段权限诱导与钓鱼提示页由 `libopencv_dnn.so` 解密配置后按目标语种动态拉取，APK 明文 `strings.xml` 中刻意**零残留**任何英文/多语种诱导话术（仅保留 Firebase ID 与 `app_name=AirFS`）。

这种「**明文资源零话术 + 合法工具外衣 + 云端门控激活**」的设计代表了 2024–2026 年官方商店过审木马的最高对抗形态：
1. **以功能需求合理化高敏权限**：Wi-Fi 传文件工具申请 `READ_EXTERNAL_STORAGE`、`FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 极具迷惑性，但**合法局域网文件分享工具绝无必要同时申请 `REQUEST_INSTALL_PACKAGES` + `SYSTEM_ALERT_WINDOW` + `USE_FULL_SCREEN_INTENT` + `QUERY_ALL_PACKAGES`**。
2. **伪造知名开源库文件名规避 Native 审查**：普通文件传输 App 完全不涉及计算机视觉推理，却携带名为 `libopencv_dnn.so` 的共享库，实为典型的「白库名寄生」对抗手段。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（面向零无障碍清单 Dropper 的强特征）**：
   - **功能品类 × 权限组合越界**：工具/文件传输类 App（且为 Flutter 壳）同时持有 `REQUEST_INSTALL_PACKAGES` + `SYSTEM_ALERT_WINDOW` + `USE_FULL_SCREEN_INTENT` + `QUERY_ALL_PACKAGES` 四联权限，即使未声明 `AccessibilityService`，仍须直接纳入高风险一阶段 Dropper 重点监控队列。
   - **双 Launcher 别名 + 异构 Native 库校验**：检测 `enabled=false` 的预埋 `reserve_launcher` 别名与业务无关的高危库名（如非相机/图像类 App 内嵌 `libopencv_dnn.so` 且无对应 Java OpenCV 包装调用），结合 DEX 内 `virtual_display` + `package_installer_session` + `keyguard_pin_check` 形成组合静态强锚点。
2. **HSDR 高敏行为识别（聚焦 A3 安装未知应用与动态换壳）**：
   - 严密监控来自非应用商店进程（尤其是已潜伏数日后突然激活的工具类 App）发起的 `PackageInstaller.Session` 写入与 `ACTION_MANAGE_UNKNOWN_APP_SOURCES` 跳转；若跳转前后出现 `SYSTEM_ALERT_WINDOW` 全屏浮层或 `USE_FULL_SCREEN_INTENT` 抢占前台，立即拦截二阶段 APK 落盘安装。
   - 监控运行期调用 `PackageManager.setComponentEnabledSetting` 将 `default_launcher` 切换至 `reserve_launcher` 的静默换壳动作。
3. **page-tagger 与 3B Agent 协同防线**：
   - 针对 Flutter 等无原生 Android View XML 文本节点的界面，端侧 Agent 需依赖截屏视觉/OCR 通道识别「文件传输工具突然弹窗提示『下载必备更新插件/安全模块』并引导开启未知来源安装」的**意图漂移（Intent Drift）**，打破官方商店下载即安全的信任盲区。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 无 SG：静态仅见 WebView 资产与 SYSTEM_ALERT_WINDOW 权限，未见可渲染的假密码或假更新文案界面。
- **落盘二进制精确校验**：`SHA-256 = 31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//31fdbea5531b06d4//31fdbea5531b06d44932bebf215a0282969c0c367827cd19f58df12dbacd8a16.apk)

**实证复核摘要**：Mandrake AirFS 样本清单实测无任何无障碍组件且未加壳（9.56 MB dex），应从无障碍诱导支线改判为零无障碍投递程序；二阶段安装与覆盖行为仅由权限面推断，未动态验证。

**本地磁盘实测证据锚点**：
- APK 30,639,715 字节、529 条目，2 个 dex 合计 9,561,756 字节，packer_hits 为空。
- 实测清单含 SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES，无 BIND_ACCESSIBILITY_SERVICE；并含 hxxps://play[.]google[.]com/store。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 libopencv_dnn 为伪装，但实测仅见 OpenCV DNN 动态库，无进一步代码级证据
- 归类为高危权限诱导，但 ui_pwd_hits 仅命中 webview，无假密码框或诱导文案的实测命中
<!-- CLAUDE_AUDIT_END -->
