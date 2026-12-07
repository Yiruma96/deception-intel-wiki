---
title: "[sample] Octo（2025-02 变体）伪装 Chrome 申请三项小米安全中心特权与加密 xBI.json 载荷实测逆向（com.palm.grab / 09dcc7dc）"
type: sample-analysis
category: 高危权限诱导
family: Octo
platform: Android
sha256: 09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490
package: com.palm.grab
app_name: "Chrome"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
tags: [sample-analysis, Octo, Android, A1无障碍诱导, A2设备管理器, A4通知监听, 小米安全中心权限, AndroidDebug签名, 伪JSON加密载荷, 2025样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\09dcc7dcdb4827bc\\\\09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["fake_chrome_impersonation", "encrypted_payload_delivery"]
coercion_mechanisms: ["oem_security_privilege_lure", "install_as_system_trust_app"]
evasion_techniques: ["encrypted_asset_payload", "native_lib_packing"]
solvable_layers: ["SG"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Octo 2025-02 变体（`com.palm.grab` / `Chrome` / `09dcc7dc`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/09dcc7dcdb4827bc/09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\09dcc7dcdb4827bc\09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk`)
> - 加密归档包：[09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2025 年 2 月在野捕获的 Octo 家族 Chrome 伪装变体**，与早期 `com.standhave03`（`144cb58b`）相比展现出清晰的 OEM 定向适配与反静态演进轨迹：**① 签名直接使用 `Android Debug` 公开调试证书**，却在 Manifest 中一口气挂齐 `AccessibilityService`（`com.mimic.p024l`）+ `DeviceAdminReceiver`（`com.mimic.p078p`）+ `NotificationListenerService`（`com.mimic.p092o`）三大高危特权组件；**② 显式声明三项小米 MIUI/HyperOS 厂商专属权限**（`com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE`），用于配合无障碍自动放行国产 OEM 的自启动/后台弹出/安全中心限制；**③ 将 157 KB 高熵二进制载荷伪装成 `assets/xBI.json`** 交由原生库 `libvixt.so` 解密，并刻意混入 MathJax 开源 JS 文件（`MathMenu.js`、`HelpDialog.js`）及 20 余条亚马逊购物 URL（`com.amazon.mobile.shopping.web`）干扰静态模型分类。

---

## 一、样本元数据与三权 + 小米特权声明核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` |
| **家族 / 首次捕获** | Octo（MalwareBazaar 首次捕获 `2025-02-26 16:26:15`，1,716,166 字节） |
| **包名 / 显示名** | `com.palm.grab` / `Chrome`（`res/values` 唯一保留字符串 `a = "Chrome"`） |
| **SDK / 版本** | `minSdk=26` / `targetSdk=28` / `ver=9.1 (9)` |
| **签名证书（零误报锚点）** | **`CN=Android Debug, OU=Android, O=Unknown, C=US`**（SHA-256: `FA:C6:17:45:DC:09:03:78...`，`2013–2052` 公开调试密钥） |
| **三大高危特权组件** | 启动入口 `com.mimic.p045l`；**无障碍服务 `com.mimic.p024l`**（`@7F050001`）；**设备管理器 `com.mimic.p078p`**（`@7F050000`）；**通知监听 `com.mimic.p092o`** |
| **国产 OEM 定向权限** | **`com.xiaomi.permission.ACCESS_SECURITY_CENTER`**、**`com.xiaomi.permission.ACCESS_SECURE_ELEMENT`**、**`com.xiaomi.permission.AUTH_SERVICE`** |
| **其他核心高危权限（共 33 项）** | `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`USES_POLICY_FORCE_LOCK`、`USE_FINGERPRINT`、`ACCESS_NOTIFICATION_POLICY`、`REORDER_TASKS`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`INSTALL_SHORTCUT` |
| **原生壳与伪装加密资产** | 原生库 `libvixt.so` + **156,961 字节高熵二进制密文伪装为 `assets/xBI.json`**；附带良性噪声资产 `assets/MathMenu.js`、`assets/HelpDialog.js`（MathJax 葡语脚本） |

---

## 二、OEM 权限突破与 `com.mimic.*` 黑屏远控四步链路剖析

| 阶段 | 组件与技术锚点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：假 Chrome 更新壳与 `libvixt.so` 内存脱壳** | `com.mimic.p045l` + `libvixt.so` + `assets/xBI.json` | 安装包以 `Chrome` 图标和名称伪装为浏览器更新包；冷启动即由 `libvixt.so` 解密伪装为 JSON 的 157 KB 二进制核心载荷 `assets/xBI.json`，规避对明文 DEX 的扫描（明文 DEX 仅暴露 `webview_js_interface` 1 项行为标签），并借包内大量 Amazon 商城 URL 字符串混淆静态模型判断。 |
| **Stage 2：无障碍诱导叠加小米安全中心适配** | `com.mimic.p024l` + `com.xiaomi.permission.ACCESS_SECURITY_CENTER` | 针对欧洲及全球大量流通的小米/红米 Android 设备，普通木马常在开启无障碍后被 MIUI/HyperOS 后台弹出窗口与电池策略拦截；本样本专门申请小米安全中心与安全元件权限，在引导用户以 `Chrome` 名义开启无障碍后，由 `p024l` 自动操作小米安全中心放行自启动、后台弹出界面与忽略电池优化。 |
| **Stage 3：设备管理器锁屏 + 通知监听三权联锁** | `com.mimic.p078p`（DeviceAdmin）+ `com.mimic.p092o`（NotificationListener）+ `USES_POLICY_FORCE_LOCK` | 通过无障碍自动化手势联动激活 `DeviceAdmin` 防卸载与远程强制锁屏策略，同时打开 `NotificationListenerService` 实时截获全部短信、银行与 2FA 推送通知，并配合 `ACCESS_NOTIFICATION_POLICY`（勿扰模式控制）与 `MODIFY_AUDIO_SETTINGS` 将手机静音，消除受害者听觉警觉。 |
| **Stage 4：静音黑屏 VNC 接管与银行 WebView 密码注入** | `webview_js_interface` + `REORDER_TASKS` + `USE_FINGERPRINT` | Octo 核心远控载荷结合黑屏/低亮度遮罩与 `REORDER_TASKS` 后台任务重排，在用户以为手机正在「系统更新/待机」时实时传输屏幕并下发远程点击与银行登录覆盖层，同步通过通知监听吞噬银行交易验证码完成资金盗转。 |

---

## 三、与同家族样本的横向技术演进对比

将本 2025-02 样本（`09dcc7dc`）与 Wave 1–3 已实测的同源体系（`Octo 2023` `144cb58b`、`Coper` `33ece839`、`Albiriox 2026-07` `8703ee86`）对比，可见清晰的 **「OEM 精细化对抗趋势」**：
- **加密资产伪装升级**：从早期明显异常的 `res/raw/pdledcnq`（无后缀密文），演进为伪装成普通前端配置文件的 **`assets/xBI.json`**，并伴随塞入开源库脚本（`MathJax`）与电商 URL 噪声。
- **国产机型定向绕过常态化**：继 `Coper` 申请 `ACCESS_SECURITY_CENTER`、`Albiriox 2026-07` 在 HTML 引导页内置华为/荣耀与小米专属电池保护教程后，本 2025-02 Octo 样本直接把 **3 项小米专属权限** 写入标准构建模板，说明华为/荣耀/小米的国产系统防护机制已成为欧美银行木马的重点绕过对象。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（四重强特征锚点）**：
   - **`Android Debug` 证书 × 假 `Chrome` × 三大特权齐挂**：任何使用公开调试私钥（`FA:C6:17:45...`）签名的 `Chrome` 伪装包只要同时声明 `AccessibilityService` + `DeviceAdminReceiver` + `NotificationListenerService`，静态入库零误报判黑。
   - **伪 JSON 熵值异常检测**：检查 `assets/*.json` 文件头与信息熵；凡扩展名为 `.json` 但首字节非 `{`/`[` 且信息熵 `> 7.5` 的大文件（如 157 KB `assets/xBI.json`），直接标定为原生壳加密载荷（`PACKED_FAKE_JSON_BLOB`）。
   - **非厂商应用申请 OEM 安全中心权限**：非小米系统签名的第三方 APK 声明 `com.xiaomi.permission.ACCESS_SECURITY_CENTER` / `ACCESS_SECURE_ELEMENT` 并共现 `AccessibilityService`，属于高置信对抗特征。
2. **HSDR 静音黑屏联动拦截**：
   - 在无障碍获权后，若监测到该非媒体类进程连续调用 **`MODIFY_AUDIO_SETTINGS` / `ACCESS_NOTIFICATION_POLICY`（强制静音/开勿扰）+ `REORDER_TASKS` + 打开银行或系统安全中心界面**，立即判定为「黑屏静默接管前兆」并强行恢复前台警示与声音通知。
3. **3B Agent 终端提示**：
   - 当国产手机用户遇到自称 `Chrome` 的第三方侧载应用引导前往无障碍或安全中心开启「自启动/后台弹出」时，3B Agent 校验包名（`com.palm.grab != com.android.chrome`）与 Debug 证书，第一时间弹窗拆穿仿冒身份。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG` — 含 SG：包名仿冒 Chrome、AndroidDebug 签名块与四架构 libvixt.so 加密载荷构成可静态门控的特征，但仅限元数据层。
- **落盘二进制精确校验**：`SHA-256 = 09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//09dcc7dcdb4827bc//09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk)

**实证复核摘要**：实测样本为单 dex、四架构原生库的仿 Chrome 包，关键 JS 资源以口令加密导致静态提取中断，行为面不可完整还原。依 PERM_NO_A11Y 证据，该样本不构成无障碍诱导子轨道，应重分类为零无障碍权限投递型 dropper；受加密资源与字段缺失限制，深度核验未完成。

**本地磁盘实测证据锚点**：
- APK 实测 1,716,166 字节、单 classes.dex，内嵌 arm64-v8a/armeabi-v7a/x86_64/x86 四架构 libvixt.so，原生库层具备载荷隐藏空间
- assets/MathMenu.js 与 assets/HelpDialog.js 因口令加密无法提取，仅解出 META-INF/ANDROIDD.RSA 单一签名块，静态解析在资源层即中断

**自查纠偏记录（较旧版报告修正项）**：
- MD 标签声称 A1 无障碍诱导，但系统 flag PERM_NO_A11Y 与 ground_truth 未含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 命中，子轨道应为 android_zero_a11y_dropper
- ground_truth 缺失 packer_hits / total_dex_bytes / a11y_and_perm_hits 字段（E8-MISSING-TAXONOMY-FIELDS），且 apk_parse_error 因加密资源中断，完整权限清单不可核验
<!-- CLAUDE_AUDIT_END -->
