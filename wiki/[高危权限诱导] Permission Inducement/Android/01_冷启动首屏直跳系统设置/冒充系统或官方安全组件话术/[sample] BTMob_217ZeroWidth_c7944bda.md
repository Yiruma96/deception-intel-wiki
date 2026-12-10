# [sample] BTMob 零宽字符应用名伪装航班提醒样本（com.iit.nonfinding / c7944bda）

* **攻击类型**：高危权限诱导 · 两阶段未知来源释放器与零宽字符应用名混淆（Android BTMob RAT）
* **活跃时间与地区**：2025–2026 年在野捕获（MalwareBazaar 收录） · 面向葡语用户群体（应用显示名 `alerta de voos`，意为「航班提醒」） · 单包实测在野样本
* **涉事软件与样本**：
  * **伪装应用与包名**：`alerta de voos`（包名 `com.iit.nonfinding`，`minSdk=26` / `targetSdk=28`）
  * **恶意家族**：`BTMob`（`BTMobRat`）
  * **签名证书**：`Common Name: bnqGEJCb985y0`
  * **核心载荷特征**：单 DEX 约 14.5 MB（`14,557,807` 字节），内含 `lib/arm64-v8a` 与 `lib/armeabi-v7a` 架构下的原生库 `libpalliatively.so`
  * **SHA-256**：`c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c7944bdac5ce3255.apk`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c7944bdac5ce_c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵分发与安装后运行期基础权限请求

* **行为序列与强迫交互**：
  1. 攻击者将木马化 APK 伪装为葡语实用工具「航班提醒」（`alerta de voos`），并在应用名称的 14 个可见字符缝隙中插入 217 个零宽字符（`U+200B` / `U+200C`），使桌面显示保持正常而干扰基于应用名的规则匹配。
  2. 受害者侧载安装该应用并启动后，第一阶段载荷仅声明 11 项基础权限且在静态清单中回避直接声明无障碍服务，运行初期首先弹出常规存储读写权限弹窗，降低用户对恶意意图的戒心。
* **真实诱骗原话 / 界面文案**：

> **【Android 运行时存储权限请求弹窗（模拟器实采界面）】**
> * `"Allow alerta de voos to access photos, media, and files on your device?"`（允许 `alerta de voos` 访问您设备上的照片、媒体内容和文件吗？）
> * 按钮选项：`"Allow"`（允许）/ `"Deny"`（拒绝）

![阶段 1 实景（本机模拟器实拍）：BTMob 样本 c7944bdac5ce 启动后弹出标准 Android 运行时权限弹窗，请求访问照片、媒体和文件，应用名显示为 alerta de voos](../../../../assets/samples/android/c7944bdac5ce_emu_step1.png)

#### 阶段 2：诱导放行「允许安装未知应用」与二阶段释放准备

* **行为序列与强迫交互**：
  1. 样本作为两阶段投递器架构的一阶段外衣，在获取基础运行权限后，通过原生加载库（`libpalliatively.so`）与加密清单架构在运行期解密并触发二阶段载荷释放流程。
  2. 当系统拦截未知来源安装时，界面引导受害者跳转至系统设置「Install unknown apps（安装未知应用）」页面并开启「Allow from this source（允许来自此来源的应用）」开关，为静默或半静默释放并安装二阶段远控核心铺平道路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档未披露本样本独有的前端诱导文案全文；根据同类两阶段释放器行为链与真机参照界面，系统安装拦截环节会出现系统默认提示 `"For your security, your phone is not allowed to install unknown apps from this source."`（出于安全考虑，您的手机不允许安装来自此来源的未知应用）及 `"Allow from this source"`（允许来自此来源）开关引导。

![阶段 2 实景（同序列真实系统权限参照）：Android 两阶段释放器诱导用户进入「Install unknown apps」系统设置开启「Allow from this source」开关后确认安装内嵌 APK 的完整界面流转](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：二阶段载荷解密激活与无障碍控件树交互

* **行为序列与强迫交互**：
  1. 尽管外层 APK 静态清单中未直接声明无障碍服务，但其 DEX 代码中已预置无障碍节点检索与悬浮覆盖相关 API（`a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`）以及原生加密库 `libpalliatively.so`。
  2. 二阶段载荷在运行期解密或安装激活后，结合 `"Password…"` 与 `"Xia Express Settings"` 等提示字符串，在目标应用或系统设置场景下执行自动化控件定位、界面覆盖与口令/设置篡改操作。
* **真实诱骗原话 / 界面文案**：

> **【包内实测提取提示串】**
> * `"Password…"`（密码……）
> * `"Xia Express Settings"`（设置引导字符串）

---

### 真实样本静态逆向与代码对抗特征

* **零宽字符应用名对抗（`app_name_obfuscation`）**：原分析记录应用显示名 `alerta de voos` 的 14 个可见字母之间插入了 `217` 个零宽字符（`U+200B` 零宽空格 / `U+200C` 零宽非连接符，平均每字符间隙插入 15.5 个不可见格式字符），肉眼视觉呈现与正常词组无异，但未执行 Unicode 格式字符剥离的字符串匹配规则无法直接命中。
* **加密 `AndroidManifest.xml` 与静态解析限制**：本地二进制取证确认该 APK 的 `AndroidManifest.xml` 条目被加密（ZIP 解析器报错 `File AndroidManifest.xml is encrypted, password required for extraction`），导致清单级权限列表（原记录为 11 项权限且无无障碍声明）、包名与标签元数据无法通过常规离线清单解析直接复核。
* **原生 Stager 库与 DEX 残留特征**：
  * 压缩包内包含 `14,557,807` 字节单 DEX 文件，且未附带常规签名证书文件（`cert_files` 为空，原分析记录证书 `Common Name: bnqGEJCb985y0`）。
  * 包含 `lib/arm64-v8a` 与 `lib/armeabi-v7a` 双架构原生动态库 `libpalliatively.so`。
  * DEX 字符串与 API 特征命中 `a11y_find_by_id`、`a11y_find_by_text` 与 `type_accessibility_overlay`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样逆向归档，归属事件主线：[BTMOB RAT 借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包](<./[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md>)）。
* **真实下载样本**：
  * 来源：MalwareBazaar 在野样本库（2025–2026 年收录）
  * 完整 SHA-256：`c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c7944bdac5ce3255.apk`
  * 样本总库加密原始包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c7944bdac5ce_c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip`
  * 本地关联样本路径：[c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c7944bdac5ce3255/c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk)
