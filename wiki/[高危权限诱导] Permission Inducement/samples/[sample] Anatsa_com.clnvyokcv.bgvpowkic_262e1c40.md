---
sha256: 262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c
family: "Anatsa"
package: "com.clnvyokcv.bgvpowkic"
app_name: "PDF Reader: Update"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者下载并安装伪装为「PDF Reader: Update」的 Anatsa 二阶段 APK 后，被假更新提示诱导开启伪装成正规辅助工具（isAccessibilityTool=true）的全权无障碍服务，随后在打开手机银行时遭遇伪造维护遮罩并被后台自动转账。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\262e1c40fb33ac2c\\\\262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["android_stage2_apk", "html_template_assets"]
coercion_mechanisms: ["unverified_lure_claim"]
evasion_techniques: ["unsupported_compression_method"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Anatsa / PDF Reader: Update（`com.clnvyokcv.bgvpowkic` · `262e1c40fb33`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/262e1c40fb33ac2c/262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\262e1c40fb33ac2c\262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk`)
> - 加密归档包：[262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者在已安装的 PDF 阅读器中被引导安装名为 `PDF Reader: Update` 的二阶段更新包（`com.clnvyokcv.bgvpowkic`），随后被诱导开启伪声明为正规辅助工具（`isAccessibilityTool="true"`）的全事件无障碍服务，并在银行交易阶段遭全屏维护遮罩覆盖与后台手势盗刷。

## 一、基础身份与反静态分类伪装特征

- **SHA-256**：`262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c`（同批次降级变体 `4760b9a471c0`，伪装 `Android System` 且故意降级至 `targetSdk=28`）
- **包名 / 显示名**：`com.clnvyokcv.bgvpowkic` / `PDF Reader: Update`（`targetSdk=31`）
- **注册无障碍服务**：`com.clnvyokcv.bgvpowkic.UIDNwaidobaWIODb`（绑定 `res/xml/asclllservizio.xml`）
- **资源投毒/填充反 ML 对抗（实测发现）**：样本 `assets/` 中刻意塞入大量无关的中国商业 App 静态资源碎片（如 `assets/easygo.json` 指向 `com.sina.news`、`assets/PlayerIdToWeiboIdMapTable.json`、`assets/ad_fullscreen_splash.json`；同源变体 `4760b9a471c0` 则塞入快手广告 SDK `assets/ksad_idc.json`），用于大幅稀释静态特征向量、逃避基于资产指纹的查杀模型；核心银行窃密逻辑通过 `DexClassLoader` 动态加载。

## 二、无障碍 XML 与核心代码级机制剖析

```xml
<accessibility-service
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000008"
    android:accessibilityFlags="0x00000053"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:isAccessibilityTool="true" />
```
- **滥用 `android:isAccessibilityTool="true"` 伪声明**：Android 12+ 规定只有面向残障人士的正规辅助软件才能声明 `isAccessibilityTool="true"` 以获得 Play 商店豁免与特权行为；本样本冒充 `PDF Reader: Update` 却硬写 `isAccessibilityTool="true"`，同时开启 `0xFFFFFFFF` 全事件监听、`canRetrieveWindowContent="true"` 与 `canPerformGestures="true"`（自动模拟点击和滑动）。
- **DEX 实测关键 API**：`DexClassLoader`（二阶段动态释放银行覆盖与 ATS 模块）、`KeyguardManager`（锁屏态检测与解锁凭据采集）、`WebView.addJavascriptInterface`（用于向“Scheduled Maintenance”全屏维护遮罩与银行 HTML 覆盖层回传交互数据）。

## 三、端侧四阶段交互行为链还原

1. **一阶段商店 Dropper 引流**：利用官方应用商店中口碑正常的文档/PDF 阅读器积累安装量，规避安装前拦截。
2. **二阶段假更新诱导侧载**：运行期弹出强制更新提示，推送名为 `PDF Reader: Update` 的二阶段 APK，经会话安装器规避 Android 13+ 受限设置灰显锁。
3. **无障碍全权接管**：冷启动提示“完成 PDF 组件升级需开启服务”，诱导受害者进入系统无障碍设置打开 `PDF Reader: Update` 开关（无障碍 XML 未提供任何合规功能描述）。
4. **维护遮罩掩护后台自动转账（ATS）**：监测欧美银行 App 前台启动后，注入仿冒登录页或弹出 `"Scheduled Maintenance: We are currently enhancing our services..."` 遮罩遮挡视线，同时借 `canPerformGestures="true"` 在后台自动填单发起转账。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **SG 静态硬特征**：`isAccessibilityTool="true"` + 非无障碍辅助品类名称（`PDF Reader: Update` / `Android System`）+ `canPerformGestures="true"` + `DexClassLoader` + 无关第三方大厂资产碎片（`com.sina.news` 却在随机包名 `com.clnvyokcv.bgvpowkic` 内）构成极强异常信号。
- **HSDR 运行期拦截**：阻断“已安装文档/工具类应用首次外部更新后立即触发无障碍授权跳转”的跨阶段行为链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — HTML 模板资产未被证明为诱导 UI，且无 a11y 命中，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = 262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//262e1c40fb33ac2c//262e1c40fb33ac2cfb766cb277505f6ebdf0851252a33a83859a3bfb3e54af8c.apk)

**实证复核摘要**：实测确认 127 条目、单 dex 与 5 个 HTML/JS 模板资产，但解析失败使 manifest 与行为不可复核；无 a11y 命中，MD 的 isAccessibilityTool 主张未能成立，按零无障碍投递器重分类。

**本地磁盘实测证据锚点**：
- apk_entries=127，dex_count=1（classes.dex），so_files 为空；html_assets 含 fontsize_setting_template.html、performance.html、error_auth.html、timepollyfill.js、404.html。
- 解析报 'That compression method is not supported'；无无障碍命中，PERM_NO_A11Y 标记成立，证书仅 META-INF/ANDROID.RSA。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 isAccessibilityTool=true 的全权无障碍服务，ground_truth 无任何无障碍命中且标记 PERM_NO_A11Y。
- APK 解析报压缩方法不支持，MD 所述维护遮罩与自动转账行为不可字节复核。
<!-- CLAUDE_AUDIT_END -->
