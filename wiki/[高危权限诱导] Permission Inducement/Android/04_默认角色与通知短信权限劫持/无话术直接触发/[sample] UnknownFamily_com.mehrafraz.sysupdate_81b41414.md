# [sample] UnknownFamily_com.mehrafraz.sysupdate_81b41414（波斯语假系统更新服务 `guard.apk` 零无障碍直连 IP 回传短信与联系人窃取器）

* **攻击类型**：高危权限诱导 / 零无障碍运行时敏感权限直索窃密（假系统更新应用伪装 + 运行时通讯录与短信权限请求 + 直连 IP C2 回传）
* **活跃时间与地区**：2026-12-03 00:32:04 首次由 MalwareBazaar 捕获（本机分析日期 2026-12-03）· 面向波斯语用户群体（应用名为波斯语 `سرویس به‌روزرسانی سیستم`），具体受害人数与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装应用名 `سرویس به‌روزرسانی سیستم`（波斯语意为「系统更新服务」，包名 `com.mehrafraz.sysupdate`，原始文件名 `guard.apk`，体积 `16,938` 字节，`minSdk=21` / `targetSdk=28`）；未知家族（MalwareBazaar 标签 `apk, signed, sms-stealer`）；核心入口 Activity `com.mehrafraz.sysupdate.GrantActivity`；硬编码直连 IP C2 `http://138.124.102.163:2083/collect`；声明 6 项权限（含 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`）；SHA-256 `81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_81b414149ac1_81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_81b414149ac1dc0e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：波斯语「系统更新服务」极轻量安装包投递

* **行为序列与强迫交互**：
  1. 样本以极小体积（`16,938` 字节）与 `guard.apk` 文件名封装，将桌面与系统显示名设为波斯语 `سرویس به‌روزرسانی سیستم`（系统更新服务），包名伪装为 `com.mehrafraz.sysupdate`，利用用户对系统更新组件的信任诱导安装。
  2. 静态提取命中语义关键词 `update`、`pin`、`install`，包内仅包含单一入口 Activity `com.mehrafraz.sysupdate.GrantActivity`，未注册任何后台 `Service` 或无障碍服务。
* **真实诱骗原话 / 界面文案**：原文未披露分发下载页具体波斯语诱导话术。

#### 阶段 2：冷启动无界面直接弹出系统运行时权限授权框

* **行为序列与强迫交互**：
  1. 样本冷启动进入 `GrantActivity` 后，不渲染复杂应用内引导页、密码框或 WebView 页面（静态确认无内置 WebView、Flutter 或 UniApp 资源）。
  2. 在真机/模拟器实测中，应用直接在桌面背景上方拉起 Android 原生运行时权限对话框，以波斯语「系统更新服务」名义请求访问设备通讯录（`READ_CONTACTS`），底部提供 `Allow` 与 `Deny` 按钮；结合 Manifest 权限，同期目标亦涵盖 `READ_SMS` 与 `RECEIVE_SMS`。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统运行时权限弹窗实录（真机/模拟器实采）】**
> * `"Allow سرویس به‌روزرسانی سیستم to access your contacts?"`（允许「系统更新服务」访问您的通讯录吗？）

![阶段 2 实景（本机实拍）：真机/模拟器实采画面（SHA-256 前缀 81b414149ac1），应用启动后直接在桌面（Monday, Dec 7）上方弹出系统权限弹窗 Allow سرویس به‌روزرسانی سیستم to access your contacts?，包含 Allow 与 Deny 按钮](../../../../assets/samples/android/81b414149ac1_emu_step1.png)

#### 阶段 3：后台读取短信与通讯录并向直连 IP C2 回传

* **行为序列与强迫交互**：
  1. 一旦用户点击 `Allow` 放行运行时敏感权限，样本即具备通过 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 与 `QUERY_ALL_PACKAGES` 采集设备通讯录、历史及实时短信（如验证码）与已安装应用列表的能力。
  2. 样本跳过 DNS 域名解析，将采集数据直接回传至代码内硬编码的直连 IP 地址接口 `http://138.124.102.163:2083/collect`（注：纯静态层面已明确硬编码外联地址与权限组合，运行时网络回传轨迹尚待进一步动态抓包复核）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台数据采集与外联回传）。

---

### 真实样本静态逆向与代码对抗特征

* **极简体积与 DEX 结构**：整包仅 `16,938` 字节，内部为未加壳标准结构，包含单个 `7,336` 字节的 `classes.dex`，无商用加壳特征；`Flutter libapp.so`、`UniApp` 与内置 WebView 资产均为 `False`。
* **零无障碍权限组合**：
  * `AndroidManifest.xml` 共声明 6 项权限，敏感权限集中于 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
  * 未注册 `BIND_ACCESSIBILITY_SERVICE` 或任何 `AccessibilityService` 组件，无无障碍 XML 配置文件。
* **组件拓扑与直连 IP C2**：
  * 仅声明 1 个 Activity：`com.mehrafraz.sysupdate.GrantActivity`；Services 列表为空。
  * 外联 URL 命中硬编码直连 IP 接口 `http://138.124.102.163:2083/collect`，静态字符串另命中关键词 `update`、`pin`、`install`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 样本情报档案**：
  * [MalwareBazaar 样本档案（81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4）](https://bazaar.abuse.ch/sample/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4/)
  * 样本硬编码外联 C2 端点：`http://138.124.102.163:2083/collect`
* **真实下载样本**：
  * `UnknownFamily` 加密归档包（SHA-256：`81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4`，解压密码 `infected`）：
    * 样本总库归档：[UnknownFamily_81b414149ac1_81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_81b414149ac1_81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip)
    * 本地加密归档：[81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip)
  * `UnknownFamily` APK 实体（SHA-256：`81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4`）：
    * 样本总库归档：[UnknownFamily_81b414149ac1dc0e.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_81b414149ac1dc0e.apk)
    * 本地解压样本：[81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81b414149ac1dc0e/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk)
