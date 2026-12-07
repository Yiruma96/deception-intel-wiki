---
sha256: 3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb
family: "NetshieldVPN / WeddingInvitation"
package: "app.yeyvy.vmbf.wh65"
app_name: "Wedding Invitation"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-03"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者在 WhatsApp 收到并安装伪装为印度婚礼请柬（Wedding Invitation）的 APK 后，先被印地语/英语宗教祝福页（Shubh Aarambh）诱导将其设为系统默认桌面 Launcher，再被伪造 Google Play 更新页诱导点击升级并启用 Netshield VPN 本地 VpnService 隧道。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\3b55697f406cca0e\\\\3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md"
deception_subtype: android_zero_a11y_dropper
attack_surface: ["android_vpn_service", "android_launcher_role_hijack"]
coercion_mechanisms: ["wedding_invitation_lure", "fake_google_play_update"]
evasion_techniques: ["tiny_multi_dex_staging", "fake_store_page_asset"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Wedding Invitation / Netshield VPN（`app.yeyvy.vmbf.wh65` · `3b55697f406c` · A8 本地 VPN 黑洞 + 默认桌面劫持）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3b55697f406cca0e/3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3b55697f406cca0e\3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.apk`)
> - 加密归档包：[3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装伪装为 `Wedding Invitation` 的侧载 APK 后，在内置印地语祝福引导页（`assets/launcher.html`）被要求“为设备祈福、请将本应用设为默认桌面（Default Launcher）”，随后又在伪造的 `Google Play` 更新界面（`assets/play_install.html`）被诱导开启 `Netshield VPN` 本地 `VpnService` 隧道并动态加载内存 DEX 载荷。

## 一、样本基础指纹（原未归属底稿深挖定性）

| 维度 | 实测逆向提取结果 | 关键风险定性 |
| :--- | :--- | :--- |
| **SHA-256** | `3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb`（同源变体 `da23528bfd2f` / `net.bdvtrl.nvjas.zj90`） | 补齐 **A8 本地 VPN 黑洞**在野单包实证缺口 |
| **包名 / 显示名** | `app.yeyvy.vmbf.wh65` / `Wedding Invitation`（`targetSdk=34`） | 经典印度 WhatsApp 婚礼电子请柬社工壳 |
| **核心特权组件** | **`VpnService`**：`com.netshield.vpn.service.vpn.TunnelService` | 诱导批准系统 `网络连接请求（VpnService）` 劫持流量/阻断安全上报 |
| **DEX 动态加载与提权 API** | `InMemoryDexClassLoader`、`DexClassLoader`、`DevicePolicyManager.resetPassword`、`WebView.addJavascriptInterface` | 无文件内存加载二阶段载荷 + 锁机改密能力 |

## 二、实测逐字诱骗话术原话（提取自 `assets/launcher.html`、`assets/play_install.html` 与 `strings.xml`）

本样本将**文化习俗心理操纵**与**商店/VPN 合规界面伪装**巧妙串联，是极其罕见的「默认桌面劫持 + 假 Play 更新 + A8 本地 VPN」三连环实证：

1. **第一幕：宗教婚礼祝福伪装劫持「默认主屏幕/桌面 Launcher」（`assets/launcher.html`）**：
   > - 页面标题：`Shubh Aarambh`（印地语 `शुभ आरंभ`，“吉祥的开端 / A New Beginning”）
   > - 装饰纹样：内置佩斯利（`.paisley`）传统印度婚礼红金 SVG 边框与心形徽章 `❤ आमंत्रण · Invitation ❤`
   > - **核心强迫诱导原话（印地语 + 英文）**：
   >   - `Bless This Setup`
   >   - `ॐ इस उपकरण को आशीर्वाद दें — कृपया इस ऐप को अपने डिफ़ॉल्ट लॉन्चर के रूप में चुनें।`（逐字译：“为这台设备祈福——请选择本应用作为您的默认桌面启动器。”）
   >   - 跳转提示：`आरंभ करें ✦ Opening system...`
2. **第二幕：高仿 Google Play 商店更新弹窗（`assets/play_install.html` & `strings.xml`）**：
   > - `play_brand_title`：`Google Play`
   > - HTML 正文：`Google Play — Ready to install`
   > - `play_update_title` / `subtitle`：`Update available` / `To use this app, download the latest version.`
   > - `status_idle` / `update_button`：`Preparing to install…` / `Update`
3. **第三幕：A8 本地 `VpnService` 隧道激活诱导（`strings.xml`）**：
   > - `play_app_name`：`Netshield VPN`
   > - `play_whats_new_body`：`Improved connection reliability across regions. Faster tunnel provisioning on first launch. Refined interface with clearer status feedback.`
   > - `vpn_enable_button`：`Enable VPN`

## 三、四阶段端侧诱导交互行为链

1. **WhatsApp 婚礼请柬投递**：借亲友群/陌生号发送 `Wedding Invitation.apk`，诱导下载安装。
2. **第一跳权限骗取（默认桌面霸屏驻留）**：启动后加载 `assets/launcher.html`，用浓郁印度婚礼喜帖视觉与“为设备祈福”宗教话术，将系统「选择默认主屏幕应用」弹窗包装成“吉祥开场设置”，诱导受害者交出桌面控制权，防止应用被切回后台或清理。
3. **第二跳权限骗取（A8 本地 VPN 黑洞）**：切入 `assets/play_install.html` 伪装 `Google Play` 强制更新提示，引导点击 `Enable VPN` 唤起系统 `VpnService` 连接确认弹窗，激活 `com.netshield.vpn.service.vpn.TunnelService` 接管设备出入流量（阻断 Google Play Protect / 安全厂商遥测或劫持银行短信/网络请求）。
4. **内存态二阶段收割**：通过 `InMemoryDexClassLoader` 在内存中解密加载银行窃密/短信转发模块，并具备调用 `resetPassword` 锁机对抗能力。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **跨品类权限断层（最高置信特征）**：显示名为 `Wedding Invitation`（社交请柬）的应用，却在应用内渲染 `Google Play` 假更新页、索取**默认桌面（`ROLE_HOME`）**与 **`VpnService` 本地隧道**，且不含任何正常请柬详情内容，SG 静态图谱 + `page-tagger` 可在唤起系统默认桌面/VPN 弹窗前直接阻断。
- **反规避价值**：本样本不注册 `AccessibilityService`（借默认桌面 + `VpnService` + `InMemoryDexClassLoader` 绕过纯无障碍检测器），提示 HSDR 必须将「非系统包诱导设置 `ROLE_HOME` 默认桌面」与「非正规 VPN 应用触发 `VpnService.prepare`」纳入与无障碍同级的高敏拦截事件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, HSDR, 3B-Agent` — 含 assets/play_install.html、launcher.html 等可渲染页面及 bank/cvv 字段串，SG 与 page-tagger 存在页面文本层可捕获。
- **落盘二进制精确校验**：`SHA-256 = 3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//3b55697f406cca0e//3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.apk)

**实证复核摘要**：该 1.57 MB APK 以 192 个微型 dex 分片与 libnsk.so 承载，声明本地 VPN 与安装包权限而零无障碍，静态行为受分片/混淆遮蔽；应改判 android_zero_a11y_dropper，bank/cvv 字段串提示可能叠加钓鱼页，需动态核验。

**本地磁盘实测证据锚点**：
- APK 1,569,332 字节却含 dex_count=192，并带 assets/play_install.html 与 assets/launcher.html。
- 实测清单含 BIND_VPN_SERVICE、REQUEST_INSTALL_PACKAGES，未含无障碍服务；ui_pwd_hits 命中 password/login/bank/cvv/credit_card/webview。

**自查纠偏记录（较旧版报告修正项）**：
- 仅 1,569,332 字节却含 dex_count=192，dex 分片数量与体积严重不匹配，疑似分片桩/壳结构
- MD 聚焦本地 VPN 黑洞与默认桌面劫持，但 ui_pwd_hits 含 bank/cvv/credit_card，静态面貌更接近可叠加钓鱼页的投递器
<!-- CLAUDE_AUDIT_END -->
