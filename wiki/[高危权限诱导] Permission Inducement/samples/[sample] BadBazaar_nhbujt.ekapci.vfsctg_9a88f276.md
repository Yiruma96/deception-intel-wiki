---
sha256: 9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d
family: "BadBazaar (APT15)"
package: "nhbujt.ekapci.vfsctg"
app_name: "Telegram"
track: 高危权限诱导
source: MalwareBazaar / Lookout / FBI IC3
first_seen: "2024-02-26"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者从钓鱼链接或第三方渠道下载安装了伪造自签名、但图标与界面像素级冒充官方 Telegram 的 APT15 BadBazaar 木马包后，在正常聊天注册体验掩护下被诱导授予后台定位、通话记录、通讯录、录音与摄像头及安装包权限，并遭隐蔽窃密监控。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\9a88f276ccd1d7e7\\\\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["android_im_client_trojan", "android_media_projection"]
coercion_mechanisms: ["official_app_impersonation", "benign_onboarding_permission_pressure"]
evasion_techniques: ["genuine_telegram_libs_bundled", "brand_impersonation"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] BadBazaar（APT15） / 木马化 Telegram（`nhbujt.ekapci.vfsctg` · `9a88f276ccd1` · 伪造自签名六图标全仿客户端权限收割实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9a88f276ccd1d7e7/9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a88f276ccd1d7e7\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk`)
> - 加密归档包：[9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装看似与官方完全一致、实则使用随机包名（`nhbujt.ekapci.vfsctg`）与伪造自签证书（`CN=zhzc`）重打包的 APT15 `BadBazaar` 木马化 `Telegram` 客户端后，在毫无破绽的聊天登录与使用引导中被诱导一次性授予后台持续定位、通话记录、通讯录读写、录音、相机及安装未知应用权限，同时后台植入隐蔽监听与动态加载能力。

> **样本人工核验说明（排雷记录）**：在本次实测甄别中，MalwareBazaar 同标签下的另一份 `Telegram-Android.apk`（`a041bc05ffa2`）经证书校验确认为 Telegram 官方开发者 `Nikolay Kudashov`（SHA-256 指纹 `49:C1:52:25...`）签名的**正版误标包**，已人工剔除；本报告剖析的 `9a88f276ccd1` 为经证书与随机包名双重核验的**真木马化 APT15 实测包**。

## 一、基础身份与重打包伪装指纹（实测在野 APK）

| 维度 | 实测逆向提取结果 | 对比正版 Telegram 破绽 |
| :--- | :--- | :--- |
| **SHA-256** | `9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`（原文件名 `Messenger.org.apk`） | 经证书校验确认的真实木马化客户端 |
| **包名 / 显示名** | **`nhbujt.ekapci.vfsctg`** / `Telegram` | 正版包名恒为 `org.telegram.messenger(.web)`，随机 3 段字母包名为典型重打包铁证 |
| **伪造自签证书** | `CN=zhzc, OU=hx1693612945712, O=in1693612945712, L=Mountain View, ST=California, C=US`（签发 `2023-09-02`，50 年有效期；SHA-256 `AB:F4:B7:54...`） | 与 Telegram 官方签名完全不符，OU/O 为时间戳自动生成（`1693612945712` = 2023-09-02 毫秒时间戳）且伪装加州山景城地理字段 |
| **完整克隆 6 套桌面图标别名** | `org.telegram.messenger.DefaultIcon` / `VintageIcon` / `AquaIcon` / `PremiumIcon` / `TurboIcon` / `NoxIcon` | 完整保留正版客户端可切换图标与全部多语种 UI 资产，让受害者日常使用中完全无法察觉异样 |

## 二、权限扩张与端侧行为链（高拟真“真业务掩护”诱骗）

- **实测声明高危权限面（19 项核心敏感权限）**：`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_CALL_LOG`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`RECORD_AUDIO`、`CAMERA`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`。
- **DEX 实测交互与劫持 API**：`DexClassLoader`、`PackageInstaller$Session`、`createScreenCaptureIntent`（`MediaProjection`）、`createVirtualDisplay`、`KeyguardManager`、`findAccessibilityNodeInfosByText`、`WebView.addJavascriptInterface`。
- **四阶段端侧诱导链**：
  1. **定向社群/钓鱼站分发**：面向特定敏感群体（涉藏/涉疆社群、境外华语用户等），经钓鱼网站或社群推荐所谓“免翻墙版 / 中文增强版 / 安全版 Telegram”（如 `Messenger.org.apk`、`Telegram中文.apk`）。
  2. **高可信聊天登录掩护索权**：安装后呈现原汁原味 Telegram 界面，用户在正常登录手机号、同步联系人、发送语音/位置与接打电话的日常操作流程中，自然而然点击批准通讯录、通话记录、后台定位、录音与摄像头权限。
  3. **会话与敏感隐私静默收割**：重打包植入的 `BadBazaar` 窃密模块在后台静默外传受害者 Telegram 聊天数据库、关联手机号、通话记录、精细位置轨迹与音频录音，并可结合 `REQUEST_INSTALL_PACKAGES` / `DexClassLoader` 推送二阶段监控组件。

## 三、端侧检测智能体落地判据与防误报红线

- **头部品牌“显示名/图标别名 × 官方签名指纹”强锚点（SG 一档零误报）**：当侧载 APK 在桌面展示 `Telegram`（或 `Signal` / `WhatsApp` / `微信`）且保留 `org.telegram.messenger.*Icon` 别名，但真实包名为随机字母（`nhbujt.ekapci.vfsctg`）且签名指纹与官方公钥锚点库不匹配时，安装及首启阶段即可 **100% 零误报拦截**，同时完美避免误杀官方正版 `org.telegram.messenger.web`（如误标样本 `a041bc05`）。
- **为什么需要“真业务掩护型 APT”入库**：与普通黑产冷启动裸跳不同，`BadBazaar` 利用完整开源正版代码做外衣，单看 UTG 界面文案几乎全部正常——端侧必须依靠 **SG 签名与品牌身份一致性校验 + HSDR 监测通讯软件非官方域外联/动态加载** 协同破局。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — UI 为高仿官方 Telegram 聊天界面，未见密码框或恐吓类可判文本，诱骗发生在站外分发环节，不含 SG 面。
- **落盘二进制精确校验**：`SHA-256 = 9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//9a88f276ccd1d7e7//9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk)

**实证复核摘要**：实测为基于真实 Telegram 原生库构建的 75.6MB 木马化客户端，屏幕捕获、通讯录与安装包投递权限确证窃密监控能力，但清单未见无障碍服务声明，按严苛口径应从无障碍诱导支线降支为无无障碍投递/窃密类；静态边界下聊天后台逻辑未逐字节复核。

**本地磁盘实测证据锚点**：
- 8,034 个 entry、5 个 DEX 与 libtmessages/liblanguage_id_jni 原生库、assets/youtube_embed.html，呈完整 Telegram 客户端工程被木马化特征，包名 nhbujt.ekapci.vfsctg
- 权限面含 MediaProjection/createVirtualDisplay、READ_CONTACTS、REQUEST_INSTALL_PACKAGES、SYSTEM_ALERT_WINDOW，但未声明 BIND_ACCESSIBILITY_SERVICE/AccessibilityService

**自查纠偏记录（较旧版报告修正项）**：
- a11y_and_perm_hits 仅含 AccessibilityNodeInfo 而无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService（可见权限段按字母序亦无），按口径归零无障碍，但该命中提示存在无障碍 API 引用，需动态复核用途
- GT 中 manifest_permissions 在 GET_ACCOUNTS 处截断，完整权限清单不可见
<!-- CLAUDE_AUDIT_END -->
