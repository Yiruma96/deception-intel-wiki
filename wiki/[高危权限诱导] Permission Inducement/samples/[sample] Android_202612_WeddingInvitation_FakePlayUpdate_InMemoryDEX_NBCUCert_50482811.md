---
title: "Android 2026-12 社交婚礼请柬木马 Wedding Invitation（零无障碍 15 权限 + 假 Google Play 更新页 + 内存 DEX + 伪 NBC Universal 证书实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "WeddingInvite-InMemoryDEX-Dropper"
sha256: 50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\50482811406ada83\\50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["in-memory-dex-dropper", "webview-credential-page"]
coercion_mechanisms: ["fake-google-play-update-page", "credential-entry-webview"]
evasion_techniques: ["inmemory-dex-classloading", "192-dex-entries-with-nsk-so"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-12 社交婚礼请柬木马 Wedding Invitation（零无障碍 15 权限 + 假 Google Play 更新页 + 内存 DEX + 伪 NBC Universal 证书实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76` |
| **归档 SHA-256（MalwareBazaar）** | `50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76` |
| **原始文件名 / 类型** | `Safwan.apk` / `apk`（`1,569,327` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `WeddingInvite-InMemoryDEX-Dropper` |
| **首次捕获日期 / 情报标签** | `2026-12-02` / `` |
| **本地解包实样路径** | [50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/50482811406ada83/50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\50482811406ada83\50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.apk`) |
| **本地原始加密归档路径** | [50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-02 实时捕获的东南亚/南亚高发 WhatsApp 婚礼请柬诱饵 **`Wedding Invitation`**（`Safwan.apk`，`pkg=io.kvhjcp.cxptppme.jjh64`，`targetSdk=34`，仅 15 项权限，`a11y=0`，`vpn=1`；同日另观测到 `Samir`/`Jisan`/`usdt-1111`/`meow-11` 等 6 份完全同构换皮体）。样本对外伪装为亲友婚礼邀请函，内部 ARSC 却完整构建了一套 **高仿 Google Play 商店更新弹窗**（`play_brand_title`、`play_update_title`、`play_update_subtitle`、`play_whats_new_body`），DEX 命中 `inmemory_dex_loader`、`dynamic_dex_loader`、`device_admin_reset_pwd` 与 `webview_js_interface`，并采用随机伪造跨国企业 X.509 证书 **`CN=Adda, OU=Human Kinetics, O=NBC Universal, C=SI`**。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`io.kvhjcp.cxptppme.jjh64` / `Wedding Invitation`（`targetSdk=34`, `minSdk=26`）
- **权限与关键组件**：总计 **15 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`device_admin_reset_pwd, dynamic_dex_loader, inmemory_dex_loader, webview_js_interface`
- **签名证书主体**：`Common Name: Adda, Organizational Unit: Human Kinetics, Organization: NBC Universal, Locality: Brownington, State/Province: Washington, Country: SI`（SHA-256: `C7 33 E3 B4 B5 C3 4C B1 9A 27 C6 AF 14 B2 7A EE 12 01 08 20 AF A4 0D C3 30 D6 83 77 2C 91 20 E5`）
- 外婚礼请柬、内假 Play 商店双重诱导：桌面名 `Wedding Invitation`，ARSC 却含全套 `play_brand_title`/`play_update_subtitle`/`play_whats_new_body` 逼迫“更新组件”。
- 零无障碍内存 DEX 脱壳 + 伪跨国公司证书：`a11y=0` + `inmemory_dex_loader` + `device_admin_reset_pwd` + 伪 `O=NBC Universal`（2026-12-01 签发）。

## 4. 真实诱导与攻击链还原

经 WhatsApp/Telegram 发送“婚礼邀请函 `Safwan.apk`” -> 15 权限零无障碍顺利侧载 -> 启动即弹出假 Google Play 更新界面诱导授权并经 `InMemoryDexClassLoader` 内存解密加载远控/银行窃密主体。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“婚礼请柬名 + 随机伪跨国企业证书 + `inmemory_dex_loader` + `play_update_title` ARSC”静态定黑；`page-tagger` 识别非商店进程渲染的假 Google Play 更新弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — assets/play_install.html 与 ui_pwd_hits 的 password/credential/credit_card/cvv 提供充足诱饵串，SG 可命中伪造更新与凭据采集话术。
- **落盘二进制精确校验**：`SHA-256 = 50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/50482811406ada83/50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.apk)

**实证复核摘要**：样本为零无障碍的内存 DEX 投放器，携带伪造 Play 更新页与 WebView 凭据采集字符串，按严苛口径归 android_zero_a11y_dropper；真实 DEX 运行时才释放，静态结论止于壳层、HTML 资产与权限边界。

**本地磁盘实测证据锚点**：
- assets 含 play_install.html/launcher.html，ui_pwd_hits 命中 password/login/credential/credit_card/cvv/bank/webview，具备伪造 Play 更新页与凭据输入界面要素
- manifest 申请 REQUEST_INSTALL_PACKAGES/QUERY_ALL_PACKAGES/BIND_VPN_SERVICE，dex_count=192 并配四架构 libnsk.so，符合内存 DEX 投放器结构；urls 字段出现 hxxp://instagram…（截断，已 defang）

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 15 权限零无障碍投放器，实测 manifest 列出 20 项且含 BIND_VPN_SERVICE、DUMP 等高敏权限，权限计数口径不一致
- ui_pwd_hits 命中 credit_card/cvv/bank，存在应用内 Web 凭据钓鱼界面可能，与“纯投放器”单一画像存在张力
<!-- CLAUDE_AUDIT_END -->
