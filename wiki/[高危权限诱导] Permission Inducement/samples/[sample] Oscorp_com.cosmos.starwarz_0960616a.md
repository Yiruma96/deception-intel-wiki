---
title: "[sample] Oscorp（2026 样本）独立守护进程 8 秒四连权限闸门与透明 React 无限重入逼宫实测逆向（com.cosmos.starwarz / 0960616a）"
type: sample-analysis
category: 高危权限诱导
family: Oscorp
platform: Android
sha256: 0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4
package: com.cosmos.starwarz
app_name: "Protezione Cliente"
target_sdk: 26
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马.md"
tags: [sample-analysis, Oscorp, UBEL, Android, A1无障碍诱导, A2设备管理器, 独立进程8秒定时器, 四连权限闸门, 透明React无限重入, 零文案裸跳, 2026样本, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Oscorp__0960616a0a.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Oscorp__0960616a0a"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Oscorp / UBEL 2026 变体（`com.cosmos.starwarz` / `Protezione Cliente` / `0960616a`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Oscorp__0960616a0a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Oscorp__0960616a0a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Oscorp__0960616a0a.apk`)
> - 真机 UTG 与静态审计目录：[Oscorp__0960616a0a](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Oscorp__0960616a0a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Oscorp__0960616a0a`)

> **核心归档结论**：本样本是 **2026 年在野捕获的 Oscorp（UBEL）银行远控木马全明文源码 + 真机动态 UTG 双证样板**（定向面向意大利语受害者，伪装成「客户保护 / `Protezione Cliente`」，设备管理器伪装成 `Android System`）。与依赖精良 HTML 引导页的家族不同，本样本采用极其硬核的 **「零文案透明自隐身 → 独立子进程 `.Geny22` 8 秒固定节拍定时器 → 四道系统权限顺序闸门 → 透明 `React` Activity 批量权限拒绝即无限自我重入」** 机制：冷启动零 UI 隐藏桌面图标后，独立后台进程按严格状态机依次强拉 **`① 无障碍设置` → `② 使用情况访问（USAGE_ACCESS）` → `③ 电池优化白名单` → `④ 透明 Activity 一次性请求全部危险权限（只要任意一项被拒即 `iArr[i]==-1` 立刻重新拉起 `React` 自我重入循环）`**，完全不需要任何诱导文字即把受害者困在系统权限连环闸门中，获权后自动点击确认、借 `GLOBAL_ACTION_HOME` 防撤权，并通过远端 `uploads/injects/<typ>.php` 拉取银行密码覆盖层与 WebRTC 实时远控。

---

## 一、样本元数据与独立进程四连闸门核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4` |
| **家族 / 捕获年份** | Oscorp / UBEL（2026 MalwareBazaar 实测样本 `MB_031`） |
| **包名 / 桌面与服务名** | `com.cosmos.starwarz` / **`Protezione Cliente`**（意大利语「客户保护」，无障碍 `AutoService` 沿用应用名，描述刻意设为空串 `""`） |
| **设备管理器伪装名** | **`Android System`**（双轨身份分裂：无障碍叫「客户保护」，设备管理器改称「Android 系统」） |
| **全隐身透明组件** | `MainActivity`、`React`、`Inz` 全部设置 `Theme.Transparent + excludeFromRecents=true`；冷启动调用 `MainActivity#disable()` 立即自禁用桌面图标 |
| **独立子进程定时引擎** | `com.cosmos.services.Geny2`（运行于独立进程 **`.Geny22`**），`onStartCommand` 启动 `Timer.scheduleAtFixedRate(..., 0L, 8000L)` |
| **无障碍能力与全套权限** | `com.cosmos.starwarz.AutoService`（`canRetrieveWindowContent=True`、全局通配）；共现 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO` |
| **远端覆盖层注入接口** | `com.cosmos.chain.Inz` 动态加载 `g.Xz + "uploads/injects/<typ>.php?p=<botid>"` |

---

## 二、独立进程 `.Geny22` 四道系统权限顺序闸门全链路（源码 + 真机实测）

| 闸门顺序 | 判定条件（源码实证 `b.b.c.c#run`，每 8 秒轮询） | 强跳目标与拒权反制逻辑 |
| --- | --- | --- |
| **Gate 0：冷启动透明隐身** | `MainActivity#onCreate` → `#disable()` + `startService(Geny2)` | 无任何应用界面，立即禁用桌面图标并把控制权移交给独立子进程 `.Geny22`，确保主进程即便被划掉后台守护仍不断电。 |
| **Gate 1：无障碍设置（每 8 秒强拉）** | `Geny2.e(context) == false`（检查 `accessibility_enabled` 与 `AutoService`） | **零文案直接强跳 `ACTION_ACCESSIBILITY_SETTINGS`**（真机 Step 1 1 步直达 `HOOK_A11Y_SETTINGS`，列表呈现无描述的 `Protezione Cliente (Off)`）；只要未开启，8 秒定时回调持续重拉设置页，无任何取消或降级分支。 |
| **Gate 2：使用情况访问（无障碍过关后立即触发）** | `Geny2.e() == true && Geny2.d() == false`（检测 `AppOps android:get_usage_stats`） | 无障碍一旦开启，下一轮 8 秒定时立即强跳 `android.settings.USAGE_ACCESS_SETTINGS`，并借助刚拿到手的 `AutoService` 自动点击放行。 |
| **Gate 3：电池优化白名单 + 3 秒延时衔接** | `PowerManager.isIgnoringBatteryOptimizations == false` | 强跳 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，执行 `SystemClock.sleep(3000)` 等待处理，紧接着无停顿拉起 `React` 透明 Activity。 |
| **Gate 4：透明 `React` 批量全权申请 + 任意拒绝无限重入** | `React#onCreate` → `R()` 遍历 `PackageInfo.requestedPermissions` 一次性 `requestPermissions(..., 124)` | 最具压迫性的循环收尾：`React#onRequestPermissionsResult` 逐项扫描授权数组，**只要任意一项危险权限返回 `-1`（`PERMISSION_DENIED`），立刻以 `flags=335544320` 重新 `startActivity(React.class)` 自我重入**，迫使用户必须把 SMS、录音、相机、通话等全部权限点成「允许」才能脱身！ |
| **Gate 5：远端银行覆盖层 + `GLOBAL_ACTION_HOME` 防撤权** | `com.cosmos.chain.Inz` + `AutoService` | 全权就绪后按前景银行包名动态加载 `uploads/injects/<typ>.php` 窃密网页，同时在检测到用户试图停用 `Android System` 设备管理器或 `Protezione Cliente` 无障碍时触发 `GLOBAL_ACTION_HOME` 弹回桌面锁死卸载。 |

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（面向「零文案强状态机木马」的硬逻辑指纹）**：
   - 本样本全包刻意不写一句诱导话术（`accessibility_service_description == ""`、无 HTML、无引导 Dialog），专防纯文本话术检测模型！但其代码控制流暴露了极清晰的静态结构铁证：**① 独立进程 Service 内启 `Timer.scheduleAtFixedRate` 顺序串接 `ACCESSIBILITY_SETTINGS` → `USAGE_ACCESS_SETTINGS` → `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；② `onRequestPermissionsResult` 检出任一 `-1` 即自我重入拉起透明 `React` Activity；③ 无障碍名（`Protezione Cliente`）与设备管理器名（`Android System`）分裂冒充系统组件**。
2. **HSDR 跨闸门连续逼宫检测**：
   - 将「**零界面隐身应用在 30 秒内连续驱动 3 类以上不同系统高敏权限设置页（无障碍 + 使用情况 + 电池优化 + 批量运行时权限重入）**」建为 HSDR 高危时序图谱规则，无需等待文本或远端 C2 注入即可在 Gate 1 阶段直接拦截。
3. **3B Agent 终端防御提醒**：
   - 当系统无障碍页弹出无任何文字说明的 `Protezione Cliente` 全权控制确认框且后台进程已禁用桌面图标时，3B Agent 立即拆穿其「客户保护」伪装及背后的 `Android System` 设备管理企图。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,346,156 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Oscorp__0960616a0a.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,346,156 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,346,156 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
