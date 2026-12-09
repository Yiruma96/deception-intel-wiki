# [sample] BTMob 科普特-西里尔混排同形字极简内存 DEX 投放器样本（com.rise.automatic.autoclicker.clicker / c8fa7301）

* **攻击类型**：高危权限诱导 · 两阶段未知来源 APK 投放器与跨脚本同形字品牌混淆（Android BTMob RAT）
* **活跃时间与地区**：2026-12-02 在野捕获（MalwareBazaar 收录） · 面向流媒体盗版应用用户群体 · 单包实测在野样本
* **涉事软件与样本**：
  * **伪装应用与包名**：包名 `com.rise.automatic.autoclicker.clicker`（`minSdk=25` / `targetSdk=35`，适配 Android 15，安装包体积 `17,076,556` 字节）；原分析记录桌面显示名为科普特-西里尔混排同形字 `сіⲛе тѵ`（仿冒 `Cine TV`）
  * **恶意家族**：`BTMob`（`BTMobRat`）
  * **签名证书**：AOSP 测试公开密钥（`CN=Android, OU=Android, O=Android, Email=android@android.com`）
  * **关键权限与加载机制**：仅 7 项权限（含 `REQUEST_INSTALL_PACKAGES`，零无障碍/零设备管理/零通知监听声明）+ `InMemoryDexClassLoader` / `DexClassLoader`
  * **SHA-256**：`c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c8fa7301c5c44034.apk`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c8fa7301c5c4_c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简无权限外衣分发与跨脚本同形字混淆

* **行为序列与强迫交互**：
  1. 为规避 Android 15（`targetSdk=35`）在安装期对无障碍服务、悬浮窗及敏感权限组合的拦截与受限设置保护，该 17 MB 投放器采用「干净一阶段外壳」设计，不在清单中声明 `BIND_ACCESSIBILITY_SERVICE`、设备管理器或通知监听权限。
  2. 包名伪装为常见自动点击器 `com.rise.automatic.autoclicker.clicker`，原分析记录其显示名 `сіⲛе тѵ` 混用西里尔字母 `с`/`і`/`т` 与科普特字母 `ⲛ`（`U+2C9B`）/ `ѵ`（`U+0475`），在视觉上仿冒流媒体品牌 `Cine TV`，以绕过常规拉丁与西里尔黑词库匹配。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导开启「允许安装未知应用」与二阶段释放接管

* **行为序列与强迫交互**：
  1. 受害者侧载启动一阶段投放器后，应用利用仅声明的 `REQUEST_INSTALL_PACKAGES` 权限触发系统应用安装器。
  2. 当系统弹出安全限制提示阻断未知来源安装时，流程引导用户前往系统「Install unknown apps（安装未知应用）」设置页手动打开「Allow from this source（允许来自此来源的应用）」开关，并确认安装内嵌或远程获取的二阶段完整版 BTMobRat 载荷（由二阶段包继续实施无障碍诱导与远控接管）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 本包静态文本未包含前端钓鱼或诱导弹窗原话；在同序列两阶段未知来源安装流转中，系统侧会展示 `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，您的手机不允许安装来自此来源的未知应用）及 `"Do you want to install this application?"`（要安装此应用吗？）确认框，放行安装后的二阶段载荷再弹出 `"Erişilebilirlik İzni Gerekli"`（需要无障碍权限）等无障碍诱导页面。

![阶段 2 实景（同序列真实系统权限流转参照）：Android 两阶段投放器触发系统未知来源安装拦截后，引导开启「Allow from this source」开关并安装二阶段无障碍载荷的完整 UI 流转](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简 5 KB 单 DEX 外壳与载荷外部化**：
  * 尽管外层 APK 体积达 `17,076,556` 字节，但本地字节取证显示包内仅含 1 个未加壳 DEX 文件（`total_dex_bytes = 5,156`），无 `.so` 原生动态库（`so_files` 为空），且原分析记录其使用 `InMemoryDexClassLoader` 与 `DexClassLoader` 在运行期动态加载二阶段远控核心，真实远控载荷并未以明文形式滞留在外层静态 DEX 中。
* **静态元数据边界与取证说明**：
  * `AndroidManifest.xml` 权限面命中 `REQUEST_INSTALL_PACKAGES`，不含 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`。
  * 在离线静态提取结果中，包名为纯 ASCII 的 `com.rise.automatic.autoclicker.clicker`，未直接提取到可观测的 URL 或前端密码框字符串（`urls` 与 `ui_pwd_hits` 均为空）；有关科普特-西里尔混排应用名 `сіⲛе тѵ` 及后续阶段诱导行为系基于前期样本画像与同类两阶段 BTMob 投放链路的记录，具体二阶段界面与回传域名需在动态沙箱放行安装后观测确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样逆向归档，关联事件总览：[BTMobRat 与 Mamont 与 Coper 实测 Unicode 品牌混淆样本](<./[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md>)）。
* **真实下载样本**：
  * 来源：MalwareBazaar 在野样本库（2026-12-02 收录）
  * 完整 SHA-256：`c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c8fa7301c5c44034.apk`
  * 样本总库加密原始包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c8fa7301c5c4_c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.zip`
  * 本地关联样本路径：[c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c8fa7301c5c44034/c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk)
