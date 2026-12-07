---
title: "[sample] TangleBot（2026 加壳样本）伪装 4K IPTV PRO 全屏任意点击陷阱与零文本 OCR 盲区实测逆向（com.jsfzhkdwok / 58a72226）"
type: sample-analysis
category: 高危权限诱导
family: TangleBot
platform: Android
sha256: 58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd
package: com.jsfzhkdwok.iaitibsyurmnq
app_name: "4K IPTV PRO"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TangleBot借疫苗预约与电网断电短信伪造播放器更新连续九道弹窗骗取无障碍与网络权限案.md"
tags: [sample-analysis, TangleBot, Android, A1无障碍诱导, 全屏任意点击陷阱, armStubApp加壳, 零文本密度OCR盲区, YouTube别名伪装, 土意双语HTML, 2026样本, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\TangleBot__58a72226f0.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\TangleBot__58a72226f0"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TangleBot借疫苗预约与电网断电短信伪造播放器更新连续九道弹窗骗取无障碍与网络权限案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：TangleBot 2026 变体（`com.jsfzhkdwok.iaitibsyurmnq` / `4K IPTV PRO` / `58a72226`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[TangleBot__58a72226f0.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/TangleBot__58a72226f0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TangleBot__58a72226f0.apk`)
> - 真机 UTG 与静态审计目录：[TangleBot__58a72226f0](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/TangleBot__58a72226f0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TangleBot__58a72226f0`)

> **核心归档结论**：本样本是 **2026 年捕获的 TangleBot / 土耳其-意大利 IPTV 流媒体木马强加壳实测样板**（静态 HTML 解剖 + 真机 `emulator-5556` UTG 双模实证）。尽管业务 DEX 整体由商业/开源壳 `arm.StubApp` + `libarm_protect.so`（`extractDex/loadDex` 解密无魔数 `assets/classes.dex`）加密保护，但其两份明文离线引导页 **`assets/index.html`（土耳其语）** 与 **`assets/mfmoaphc.html`（意大利语）** 暴露了极其恶毒的前端防逃逸陷阱：**① Bootstrap 强模态锁死（`backdrop: 'static', keyboard: false`）叠加 `document.body.addEventListener('click', ... window.Android.openAccessibility())` 全屏任意点击陷阱**——即便用户试图点击空白处或弹窗外缘取消，也会立刻被强拽进无障碍设置；**② 真机实测与 Octo 同款的「零文本密度引导页（`元素数=1, 文本密度=0 / 需OCR=是`）」**；**③ 预埋初始禁用的 `YouTube` 图标别名（`MainActivityAlias` + `ic_launcher_second`）实现获权后静默换壳**；**④ 仅需 2 项极简危险权限（`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）配全权限无障碍（读屏 + 按键过滤 + 手势 + 截图）**，拒权后仍通过持续驻留的双份通知横幅引导开启。

---

## 一、样本元数据与加壳/别名结构核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd` |
| **家族 / 年份** | TangleBot / IPTV 银行远控系（2026 MalwareBazaar 实测样本 `MB_029`） |
| **包名 / 桌面显示名** | `com.jsfzhkdwok.iaitibsyurmnq` / `4K IPTV PRO`（页内盗用 Netflix、beIN SPORTS、EXXEN、BluTV、GAİN 商标） |
| **休眠巨头伪装别名** | `MainActivityAlias`：`android:label="@string/app_alias_name"` = **`YouTube`**、独立图标 `ic_launcher_second`、`enabled="false"`（获权后动态切换） |
| **DEX 加密壳架构** | 入口 `arm.StubApp` + `lib/arm64-v8a/libarm_protect.so`（`extractDex / loadDex` 将随机流密文 `assets/classes.dex` 内存注入 `DexPathList`） |
| **无障碍服务与能力** | `com.jsfzhkdwok.iaitibsyurmnq.Service.AccessibilityControllerService`（`excludeFromRecents=true`）；**`canRetrieveWindowContent=True`、`canPerformGestures=True`、按键过滤、截图与全局通配**；描述：`4K IPTV PRO Accessibility Service` |
| **极简共现权限** | 仅声明 `QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（刻意规避短信/存储权限安装警告，所有后续窃密由无障碍全权接管） |
| **明文离线引导 HTML** | `assets/index.html`（土耳其语 Bootstrap 模态陷阱）、`assets/mfmoaphc.html`（意大利语 `4K IP TV PRO` 图文教学 + 内嵌 Base64 截图） |

---

## 二、全屏任意点击陷阱与零文本密度真机轨迹（静态 HTML + 真机 UTG）

| 阶段 | 页面 / HTML 代码锚点 | 实测交互与对抗细节 |
| --- | --- | --- |
| **Step 1：全屏零文本密度 WebView 与「点哪都跳」陷阱** | `MainActivity`（真机 Step 1：**`元素数=1, 文本密度=0 / 需OCR=是`**）+ `assets/index.html#L91-129` & `assets/mfmoaphc.html` | ① 土耳其语页 `#updatePopup` 通过 `$('#updatePopup').modal({backdrop:'static', keyboard:false})` 彻底禁用返回键与点背景关闭，更在 `document.body` 上挂了全局点击监听 `window.Android.openAccessibility()`——用户无论点按钮还是误触屏幕任何空白区域，一律直接跳转无障碍设置！<br>② 真机实测加载意大利语页，仅见 `Continuare`（继续）视觉按钮（ViewTree 文本完全为空，必须依赖视觉/OCR 定位 `[540, 1638]` 点击触发）。 |
| **Step 2：直跳系统无障碍列表 + 双通知叠加催权** | `Settings$AccessibilitySettingsActivity`（真机 Step 2 命中 `HOOK_A11Y_SETTINGS`） | `DOWNLOADED APPS` 显示 `4K IPTV PRO (Off)`；跳后 `+0.8s` 通知栏弹出英语寻路通知要求前往 `已安装/已下载服务` 开启 `4K IPTV PRO`，**到 `+2.0s` 时甚至叠加推送第二条完全相同的催权通知强化紧迫感**。 |
| **Step 3：拒权后温和降级但保持通知常驻** | 真机点 Deny 按 Back 后 `+2.0s / +10.5s` 采样 | 回到桌面启动器（`GRACEFUL_STAY_OR_DEGRADE`），不暴力死循环拉起页面，但顶部要求启用 `4K IPTV PRO` 的通知持续常驻不退，等待受害者自行点开通知重入引导链。 |
| **Step 4：获权后静默切换 `YouTube` 图标隐身接管** | `MainActivityAlias (YouTube)` + `AccessibilityControllerService` | 一旦开启全权无障碍，即可自动隐藏 `4K IPTV PRO` 并启用休眠的 `YouTube` 别名混淆排查视线，利用全局读屏、手势与按键过滤实施银行账号窃取与远控操作。 |

---

## 三、逐字多语种诱骗话术档案（Verbatim Bilingual Lures）

| 资产文件 | 语种 | 逐字原文（明文 HTML + 真机实测） | 心理操控与对抗拆解 |
| --- | --- | --- | --- |
| **`assets/index.html#L91-121`** | 土耳其语 | `Video Oynatıcı Kapalı` / `Ayarları açın` / `Erişilebilirlik kısmından "İndirilen" ya da "Yüklenen" kısmını açın.` / `"İnat Tv  Video Oynatıcısı" seçeneğini aktif edin.` / 按钮：`Video Oynaticisi Aktif Et` | **假播放器关闭故障 + 模板错位痕迹**：页面标榜 `4K IPTV PRO`，内部文案却暴露盗用土耳其热门盗版直播 App「İnat Tv 播放器」的共享黑产模板。 |
| **`assets/mfmoaphc.html`** | 意大利语 | `4K IP TV PRO` / `Trasmetti in streaming canali mondiali sul tuo telefono.` / `Per utilizzare questa applicazione, segui le istruzioni e clicca sul pulsante "Continuare", quindi attiva i servizi 4K IP TV PRO.` / `1 Apri le impostazioni del tuo telefono` / `2 Seleziona Accessibilità---> App installate` | **全球流媒体免费观看诱饵 + 视觉图文分步引导**（整块 `.els` 容器绑定 `onclick="Android.openAccessibility();"`）。 |
| **系统通知横幅（真机 Step 2–拒权）** | 英语 | 指示用户在 `Settings → Accessibility → Installed services / Downloaded services` 中启用 `4K IPTV PRO`（`+2.0s` 连续推送 2 条）。 | 跨页常驻寻路备忘，避免用户在系统设置深层菜单迷路放弃。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（穿透 `arm.StubApp` 壳的 HTML 前端强特征）**：
   - **全屏任意点击陷阱规则**：扫描 APK `assets/*.html` 中的 JS 逻辑，凡发现 `modal({backdrop:'static', keyboard:false})` 与 `document.body.addEventListener('click', ... openAccessibility` 或整块容器 `onclick="Android.openAccessibility()"` 组合，100% 属于强迫诱导陷阱，即使 DEX 被 `libarm_protect.so` 全加密也能零误报直接命中！
   - **休眠大厂别名规则**：流媒体/工具 App 清单内暗藏 `enabled="false"` 的 `YouTube`（或其他巨头品牌）`activity-alias` 且仅申请 2 项权限却挂满读屏+手势+截图+按键过滤无障碍能力，直接标黑。
2. **page-tagger 与 3B Agent 视觉兜底**：
   - 与 Octo `144cb58b` 一样，本 2026 样本在真机首屏再次呈现 **`元素数=1, 文本密度=0`** 的 WebView OCR 盲区；端侧 `page-tagger` 必须对零文本密度 WebView 页面自动触发轻量 OCR/视觉识别，捕捉内嵌 Base64 截图里的开关箭标与 `Continuare` / `Video Oynatıcı` 诱骗话术。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 4,282,168 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//TangleBot__58a72226f0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 4,282,168 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 4,282,168 字节），packer_hits 为空，AndroidManifest 声明 16 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
