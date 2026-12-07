---
sha256: fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3
family: "Hydra"
package: "com.bafraawva.tosljjouv"
app_name: "Play Store"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装伪装为「Play Store」的 Hydra 银行木马后，被诱导开启具备全量事件与硬件按键过滤（canRequestFilterKeyEvents）的无障碍服务，同时该包注册了集齐锁屏、改密、擦除数据等全部 6 项破坏性策略的设备管理器（A3）以实现强防卸载与勒索锁机。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\fb61404d33ac0737\\\\fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["android_apk_package", "custom_zip_compression"]
coercion_mechanisms: ["no_verified_permission_ui"]
evasion_techniques: ["custom_zip_compression", "static_unpack_blocked"]
solvable_layers: ["HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Hydra / Play Store（`com.bafraawva.tosljjouv` · `fb61404d33ac` · 全部 6 项破坏性 `DeviceAdmin` 策略 × 按键过滤无障碍与中文噪声混淆实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fb61404d33ac0737/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb61404d33ac0737\fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk`)
> - 加密归档包：[fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者通过钓鱼页安装冒充 `Play Store` 的 `Hydra` 银行木马（`com.bafraawva.tosljjouv`）后，被诱导开启 `InjAccessibilityService`（`notificationTimeout="1"` 且勾选 `canRequestFilterKeyEvents="true"`）与涵盖 `<wipe-data/>`/`<reset-password/>`/`<force-lock/>` 全部 6 项特权的 `DeviceAdminReceiver`，随后遭遇银行覆盖层窃密、通知栏验证码截流及抗卸载锁机。

## 一、基础身份与三合一高危配置

- **SHA-256**：`fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3`（盘活未挂载在野实测包）
- **包名 / 显示名**：`com.bafraawva.tosljjouv` / `Play Store`（故意将 `targetSdk` 设为 `29` 以规避 Android 11+ 存储与权限限制）
- **核心特权组件**：
  - `AccessibilityService`：`com.bafraawva.tosljjouv.bot.components.injects.system.InjAccessibilityService`（类名直白暴露 `bot.components.injects` 银行注入框架架构！）
  - `DeviceAdminReceiver`：`com.bafraawva.tosljjouv.bot.HelperAdmin`
- **DEX 行为特征**：`DexClassLoader`、`KeyguardManager`、`ACTION_NOTIFICATION_LISTENER_SETTINGS`（通知监听跳转）。
- **中文无关业务资产填充反分类**：`assets/ai_config.txt` 塞入简体中文 OCR 翻译配置（`"拍照转文字"` / `"拍照翻译"` / `"对话翻译"`），`assets/code.json` 塞入带中文拼音的国家区号表（`"安哥拉"`, `"pinyin": ["an","ge","la"]`），与欧洲 `Hydra` 业务完全无关，典型资产噪声稀释对抗。

## 二、实测 XML 配置剖析（A1 极限采集 + A3 全满破坏性设备管理器）

```xml
<!-- res/xml/dqsoiogzfovhop.xml -->
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="1"
    android:accessibilityFlags="0x00000034"
    android:canRetrieveWindowContent="true"
    android:canRequestFilterKeyEvents="true"
    android:canPerformGestures="true" />

<!-- res/xml/viazkqgucggvmr.xml (A3 设备管理器全满 6 项高危策略！) -->
<device-admin>
  <uses-policies>
    <encrypted-storage/>
    <reset-password/>
    <force-lock/>
    <limit-password/>
    <watch-login/>
    <wipe-data/>
  </uses-policies>
</device-admin>
```
- **亮点实证（A3 设备管理器缺口标杆）**：常规 MDM 或企业邮箱之外，**普通个人应用或假冒 `Play Store` 绝无任何理由同时声明 `<reset-password/>` + `<wipe-data/>` + `<force-lock/>` + `<watch-login/>` 全部 6 项设备管理员策略**！叠加 `canRequestFilterKeyEvents="true"`（直接拦截物理/软键盘输入流）与 `notificationTimeout="1"`（1 毫秒极速回传），构成极端高危的端侧控机能力组合。

## 三、端侧检测智能体落地判据

- **A3 设备管理器策略组合红线（SG + HSDR 零误报判据）**：非企业托管 MDM 应用（且伪装名 `Play Store` 与随机包名 `com.bafraawva.tosljjouv` 严重冲突）在 `device-admin` XML 中同时声明 `wipe-data` + `reset-password` + `force-lock`，叠加 `AccessibilityService (canRequestFilterKeyEvents=true)`，静态与首次触发 `ACTION_ADD_DEVICE_ADMIN` 弹窗时均可零误报阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 解析失败，取不到可核验的 UI、标签或权限界面文本；「Play Store」应用名之类说法仅属 MD 声明，SG 不作盲标。
- **落盘二进制精确校验**：`SHA-256 = fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//fb61404d33ac0737//fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.apk)

**实证复核摘要**：4.49 MB APK 为单 dex、无 so、含标准 v1 签名，首条目使用非标准压缩方法 0x8646 直接导致解包失败。MD 所述按键过滤无障碍与 6 项 DeviceAdmin 均无实测支持，按规则归档为零无障碍投递器，但 manifest 不可读使该归类存在工具边界。

**本地磁盘实测证据锚点**：
- 实测 4,488,031 字节、apk_entries=473，仅 classes.dex 单 dex、无 so，含 v1 签名文件 META-INF/ANDROID.RSA，sha256 与 MD 一致
- 解包报「That compression method is not supported」；magic 显示首条目压缩方法为 0x8646（非标准），清单与 dex 均无法展开，权限面不可达

**自查纠偏记录（较旧版报告修正项）**：
- MD 称注册了带 canRequestFilterKeyEvents 的无障碍服务，并集齐全部 6 项破坏性 DeviceAdmin 策略，但 ground_truth 没有 manifest/权限字段，且 APK 解析失败；批次 PERM_NO_A11Y 标记又显示未见无障碍声明，二者矛盾无法裁决
- MD 自评 analysis_depth: deep_manual，与实测只能到 zip 元数据层不符
- family Hydra、包名 com.bafraawva.tosljjouv、应用名 Play Store 都只出现在 MD 中，ground_truth 未提供
<!-- CLAUDE_AUDIT_END -->
