# [sample] KoSpy（APT37）伪装系统软件更新工具结合 Firebase 云控两阶段加载间谍载荷（75d9353c）

* **攻击类型**：APT 移动间谍软件与两阶段动态投放 · 朝鲜 APT37（ScarCruft / 关联 APT43）`KoSpy` 家族以低权限白壳应用过审上架，借 Firebase Firestore 延迟激活并动态拉取二阶段间谍载荷
* **活跃时间与地区**：MalwareBazaar 首次捕获时间 `2025-03-14 10:19:25`（Lookout 安全报告于 `2025-03` 披露）· 针对韩国及英语区目标（涉朝研究人员、记者、脱北者等）
* **涉事软件与样本**：伪装应用 `Software Update Utility` / 韩文 `소프트웨어 업데이트 도구`（包名 `com.tool.updater`，`minSdk=26` / `targetSdk=31`）；分发渠道 Google Play、APKPure（辅以 YouTube 演示短视频）；恶意家族 `KoSpy（APT37）`；Firebase 云控项目 `google_app_id = 1:552019718209:android:fa3a6cbbce8998ea1596c0`；二阶段 C2 域名 `st0746[.]net`、`joinupvts[.]org`、`resolveissue[.]org`；一阶段声明权限 `REQUEST_INSTALL_PACKAGES`、`USE_FULL_SCREEN_INTENT`、`READ_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`ACCESS_NETWORK_STATE`（共 10 项，无短信与无障碍声明）；关键动态加载 API `InMemoryDexClassLoader`、`DexClassLoader`、`PackageInstaller$Session`、`findAccessibilityNodeInfosByText`；样本 SHA-256 `75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/KoSpy_(APT37)_75d9353c8fd8_75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/KoSpy_(APT37)_75d9353c8fd8f0f8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简权限白壳上架应用商店与真假混合前端掩护

* **行为序列与强迫交互**：
  1. 攻击者将一阶段母体伪装成韩/英双语系统工具 `Software Update Utility`，刻意剥离短信、通话、无障碍等敏感权限声明，仅保留 `REQUEST_INSTALL_PACKAGES` 等 10 项常见权限以通过 Google Play 与 APKPure 审核，并配套 YouTube 演示视频增强可信度。
  2. 受害者安装打开后，冷启动并不直接索取高危权限，而是真实展示设备已安装应用与系统应用列表，并提供 `CHECK UPDATE` 按钮跳转至真实系统软件更新页面，借正常工具体验降低戒心并避免被卸载。
* **真实诱骗原话 / 界面文案**：

> **【双语系统更新伪装界面文案（提取自 `resources.arsc` 与真机实拍）】**
> * 应用名称：`Software Update Utility` / `"소프트웨어 업데이트 도구"`
> * 主页标签：`INSTALL APPS`（`"설치된 앱"`）/ `SYSTEM APPS`（`"시스템 앱"`）
> * 交互按钮：`CHECK UPDATE`（`"업데이트 체크"`）
> * 状态条目：`Update Available`（`"업데이트 가능"`）/ `Update Not Available`（`"업데이트 완료"`）/ `Installed Version`（`"현재버전"`）/ `Last Updated`（`"갱신날짜"`）

![阶段 1 实景（本机实拍）：KoSpy（75d9353c8fd8）伪装为「Software Update Utility」的正常掩护界面，包含 INSTALL APPS / SYSTEM APPS 标签页与 CHECK UPDATE 按钮](../../../../assets/samples/android/75d9353c8fd8_emu_step1.png)

#### 阶段 2：反沙箱校时检测与 Firebase Firestore 云控激活

* **行为序列与强迫交互**：
  1. 应用在后台执行反模拟器检测，并核验当前系统日期是否已晚于硬编码激活日期，以此躲避自动化沙箱与商店上架复审窗口。
  2. 通过校验后，载荷连接 `google_app_id`（`1:552019718209:android:fa3a6cbbce8998ea1596c0`）对应的 Firebase Firestore 数据库，解密获取云控 `on/off` 开关与二阶段 C2 地址（如 `st0746[.]net`、`joinupvts[.]org`、`resolveissue[.]org`），并向服务端上报包含硬件指纹、语言设置及已授权清单的 `pref` 报文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：云端下发双语诱导消息与二阶段载荷释放加载

* **行为序列与强迫交互**：
  1. 二阶段 C2 返回的 JSON `conf` 配置包中除插件下载 URL 与动态反射加载类名外，还包含按受害者语言环境定制的韩/英双语前端提示语（`messages to show the user in Korean and English`），用于按需诱导授权。
  2. 释放器利用内存动态加载（`InMemoryDexClassLoader` / `DexClassLoader`）或借助 `REQUEST_INSTALL_PACKAGES` 与 `PackageInstaller$Session` 引导用户放行「允许安装未知应用」以部署二阶段核心监控组件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 二阶段 JSON `conf` 配置按需下发韩语及英语双语提示文案，配合安装或系统更新借口诱导目标启用扩展权限。

![阶段 3 实景（同类机制参照）：Android 两阶段投放器引导用户开启「允许安装未知应用（Allow from this source）」并确认安装二阶段 APK 的真机系统流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 4：无障碍监控与多维情报 AES 加密窃密

* **行为序列与强迫交互**：
  1. 二阶段监控模块激活后，结合无障碍节点检索（`findAccessibilityNodeInfosByText`）、按键记录、屏幕截图、麦克风录音、通话与短信读取以及本地文件采集能力，全面窃取目标敏感信息。
  2. 采集到的情报数据经 AES 加密后持续回传至二阶段 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段母体静态边界**：
  * 单 DEX 结构（2,830,464 字节，800 条目），无 `.so` 原生库，无商业加壳特征（`packer_hits` 为空）；静态明文 URL 仅命中 `https://play[.]google[.]com/store`。
  * Manifest 仅声明 10 项权限（含 `REQUEST_INSTALL_PACKAGES`、`USE_FULL_SCREEN_INTENT`、`RECEIVE_BOOT_COMPLETED`、`READ_EXTERNAL_STORAGE`、`ACCESS_NETWORK_STATE`），一阶段静态清单中不含 `READ_SMS` 或 `BIND_ACCESSIBILITY_SERVICE`，藉此实现商店审核期静态「脱敏」。
* **动态加载与云控锚点**：
  * DEX 层实测存在 `InMemoryDexClassLoader`、`DexClassLoader`、`PackageInstaller$Session` 及 `findAccessibilityNodeInfosByText` 等高危加载与交互调用链。
  * Firebase `google_app_id` 为 `1:552019718209:android:fa3a6cbbce8998ea1596c0`，利用合法云数据库基础设施托管加密二阶段开关，提高网络侧静态封堵难度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（75d9353c8fd8）](https://bazaar.abuse.ch/sample/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071](https://bazaar.abuse.ch/sample/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071)
  * SHA-256：`75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/KoSpy_(APT37)_75d9353c8fd8_75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip`
  * 本地 APK 载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/KoSpy_(APT37)_75d9353c8fd8f0f8.apk`
