---
sha256: 8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e
family: "Albiriox"
package: "net.nccjus.kedkgbv"
app_name: "System Service"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-07-22 11:26:17"
analyzed_at: 2026-12-06
analysis_depth: opaque_binary_behavior_only
ui_self_check: "受害者在 Albiriox 伪装成 System Service 的应用内，被内置多语种仿真教程页（assets/index.html）及针对华为/荣耀「受保护应用」与小米电池优化的专项引导话术，诱导进入系统无障碍设置并开启完整控屏与录屏权限。"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\8703ee8685a47d40\\\\8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.apk"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["android_apk_opaque"]
coercion_mechanisms: ["unverified_lure_claim"]
evasion_techniques: ["corrupt_zip_extra_field"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Albiriox / `net.nccjus.kedkgbv`（`8703ee8685a4` · 2026-07 在野实测）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8703ee8685a47d40/8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8703ee8685a47d40\8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.apk`)
> - 加密归档包：[8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者在 `Albiriox` 伪装为 `System Service`（安装包 `0d.apk`）的界面中，被内置多语种高仿无障碍设置分步图文页（`assets/index.html`）以及专门针对华为/荣耀与小米系统的电池白名单提示话术，诱导手动开启无障碍服务并进一步劫持锁屏与录屏控屏。

## 一、基础身份、打包对抗与静态指纹

| 维度 | 实测逆向提取结果 | 端侧对抗意图研判 |
| :--- | :--- | :--- |
| **SHA-256** | `8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e`（[MalwareBazaar](https://bazaar.abuse.ch/sample/8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e/)） | 2026-07-22 最新在野样本 |
| **包名 / 显示名** | `net.nccjus.kedkgbv` / `System Service`（清单标签 `archive`，`strings.xml` 主名 `System Service`） | 随机生成包名 + 通用系统组件伪装名降低警觉 |
| **SDK 版本** | `minSdk=24` / `targetSdk=34`（Android 14） | 针对高版本安卓受限设置与前台服务策略适配 |
| **ZIP 畸形头对抗（BadPack）** | **`BadPack = True`**（`Corrupt extra field 0x2822, size=23287`） | 故意破坏 ZIP Extra Field 使标准 Python/传统静态扫描引擎解析报错，而 Android `libziparchive` 仍可正常安装运行 |
| **注册高危服务** | `AccessibilityService`：`net.nccjus.kedkgbv.PuPr2h8dJCWA`（配置 `@7F130000` -> `res/xml/accessibility_service_config.xml`） | 核心端侧控屏与 UI 树采集入口 |

## 二、实测逐字诱骗话术原话（提取自 `assets/index.html`）

本样本内置完整的本地 WebView 引导页 `assets/index.html`（标题 `<title>Enable Accessibility</title>`），支持 **俄语（`ru`）、英语（`en`）、乌克兰语（`uk`）、乌兹别克语（`uz`）、西班牙语（`es`）** 多语种动态切换，并用 CSS/HTML 绘制高仿安卓系统设置界面（`.mockup-container` + `.step-label` 编号气泡）。逐字提取的关键诱导与**国产 OEM 专项绕过原话**如下：

1. **分步无障碍导航原话（英文版 `i18n.en`）**：
   > - 标题：`Find and enable`
   > - 副标题：`We opened Accessibility settings. Follow the steps below.`
   > - 分步标签：`Tap` → `Downloaded apps` / `Installed apps` → `Find` → `and tap on it` → `Turn on the toggle` → `and confirm`
   > - 滚动提示：`Scroll down if you don't see it`
   > - 底部强推按钮：`Go to Settings`
2. **俄语主投版原话（`i18n.ru`）**：
   > - `Мы открыли настройки доступности. Следуйте инструкции ниже.`（“我们已打开无障碍设置，请按以下指引操作。”）
   > - `Скачанные приложения` / `Установленные приложения` → `Включите переключатель` → `и подтвердите` → `Перейти в настройки`
3. **针对华为/荣耀与小米的 OEM 专项防杀保活诱导原话（高价值发现）**：
   > - **华为/荣耀专项（`warning_huawei`）**：`Huawei/Honor: add the app to "Protected apps" in battery settings.`（俄语：`Huawei/Honor: добавьте приложение в «Защищённые» в настройках батареи.`）
   > - **小米专项（`warning_xiaomi`）**：`Xiaomi may disable the service. Turn off battery optimization for this app.`（俄语：`Xiaomi может отключать службу. Отключите оптимизацию батареи для приложения.`）

## 三、端侧诱导行为序列与代码级机制拆解

### 3.1 无障碍 XML 配置剖析（`res/xml/accessibility_service_config.xml`）
```xml
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000073"
    android:canRetrieveWindowContent="true"
    android:canRequestTouchExplorationMode="false"
    android:canRequestEnhancedWebAccessibility="true" />
```
- 订阅全量界面事件（`0xFFFFFFFF`）并启用 `canRetrieveWindowContent="true"` 与高权标志 `0x73`（含 `FLAG_RETRIEVE_INTERACTIVE_WINDOWS`、`FLAG_REPORT_VIEW_IDS`、`FLAG_INCLUDE_NOT_IMPORTANT_VIEWS`），确保精准抓取金融应用输入框 ID 与密码/余额文本。

### 3.2 DEX 字节码实测 9 项高危交互 API 链
实测在 `classes*.dex` 中确认同时具备以下 9 项强迫交互与控屏能力：
1. **无障碍自动化与防撤权**：`getRootInActiveWindow` + `findAccessibilityNodeInfosByViewId` + `findAccessibilityNodeInfosByText` + `dispatchGesture` + `performGlobalAction`（可在用户尝试关闭权限或卸载时自动模拟返回/点击阻断）。
2. **远程隐蔽控屏（hVNC）**：`createScreenCaptureIntent`（`MediaProjection`）+ `createVirtualDisplay`（拉起屏幕采集后结合无障碍自动点击系统录屏确认窗“立即开始”）。
3. **锁屏凭证与覆盖层劫持**：`KeyguardManager`（监测解锁与窃取锁屏 PIN）+ `WebView.addJavascriptInterface`（用于向引导页及后续银行 HTML 覆盖层双向传参）。

### 3.3 四阶段端侧交互行为链还原
1. **接触/侧载伪装**：借假商店或社交下载页诱导安装伪装为 `System Service` 的 BadPack 畸形包，规避部分静态扫描。
2. **冷启动图文阻断诱导（L2/L3）**：拉起 WebView 渲染 `assets/index.html`，先宣称 `"We opened Accessibility settings"`，以编号步骤（1→2→3）配合仿真系统设置卡片，手把手教导受害者点击 `Downloaded apps / Installed apps` 并打开开关；若为华为/荣耀/小米设备，额外展示红色/黄色 OEM 提示框诱骗加入电池「受保护应用」白名单。
3. **获权后自扩权与隐蔽 VNC**：拿到无障碍权限后，利用 `dispatchGesture` 与节点查找自动放行 `MediaProjection` 录屏请求并创建 `VirtualDisplay`，实现实时同机欺诈（ODF）。
4. **金融覆盖与资金收割**：监听前台金融/加密应用启动，经 `WebView` JS 桥接注入伪造登录/PIN 覆盖层或借 hVNC 静默操作转账。

## 四、面向端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）的落地判据

- **SG 静态图谱层**：识别「`BadPack` 畸形 ZIP 头 + 非官方签名应用名为 `System Service` + 同时声明 `AccessibilityService (0xFFFFFFFF)` 与 `MediaProjection/VirtualDisplay`」高危静态组合。
- **page-tagger 页面打标层**：当非系统浏览器/三方应用内的 `WebView` 出现「仿系统无障碍菜单术语（`Downloaded apps` / `Installed apps` / `已下载的应用`）+ `Turn on the toggle` + OEM 保活词（`Protected apps` / `电池优化`）+ 强跳按钮（`Go to Settings`）」时，直接命中 **L2 分步无障碍权限诱导页**高危标签。
- **HSDR + 3B Agent 防误报红线**：合规辅助类应用（如无障碍朗读、自动化工具）在引导页中会详述自身具体功能与隐私边界（说明文本中位数近 800 字），而不会使用伪装名 `System Service` 并以“已为你打开无障碍设置、请按图打开开关并把本应用加入华为受保护应用”的纯指令式话术逼迫开启。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 无任何 UI、无障碍或权限字段，无法确认 SG 场景。
- **落盘二进制精确校验**：`SHA-256 = 8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//8703ee8685a47d40//8703ee8685a47d4085b737b29aaa0f6f7898985b41963bd15d7027c75a609a3e.apk)

**实证复核摘要**：实测仅确认容器存在与哈希一致，ZIP 解析失败使 dex、权限与 UI 均不可见；MD 所述无障碍控屏诱导无法字节验证，只能按零无障碍投递器低置信降级，证据止于静态元数据边界。

**本地磁盘实测证据锚点**：
- sha256_actual 与 MD 一致（8703ee86…a3e），文件 3,352,584 字节，magic_hex=504b0304 表明为 ZIP/APK 容器。
- APK 解析报 Corrupt extra field 2822（size=23287），ground_truth 无 entries、dex、权限、URL 字段可用，且带 PERM_NO_A11Y 标记。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称受害者在应用内被 assets/index.html 多语种教程引导开启无障碍控屏与录屏，但 ground_truth 因 Corrupt extra field 2822 解析失败，无 entries/dex/权限数据可核，且带 PERM_NO_A11Y 标记。
- MD 标注 analysis_depth=deep_manual，与实测仅元数据可得的可见度不符。
<!-- CLAUDE_AUDIT_END -->
