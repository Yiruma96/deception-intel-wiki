# [APT] Arid Viper旗下GnatSpy与SpyC23伪装系统升级与交友应用针对华为小米OPPO定制保活索权窃密案

* **攻击类型**：高危权限诱导 / 仿冒社交与系统升级 Android 间谍软件侧载及 OEM 厂商保活索权
* **活跃时间与地区**：关联移动间谍代码复用最早追溯至 2017 年（`GnatSpy` / `FrozenCell` / `VAMP`），`SpyC23` 家族至少自 2019 年起活跃（ESET 于 2020 年首次披露），新版变体持续开发并于 2022 年至 2023 年初投入使用 · 中东地区（历史上长期针对以色列军事人员及中东军人、记者与异见人士；2022–2023 新版变体通过语言检测明确聚焦**阿拉伯语使用者**） · SentinelLABS 联合 Cisco Talos 披露 3 款伪装主题恶意 APK 及跨多架构（`armeabi-v7a`、`arm64-v8a`、`x86`、`x86_64`、`mips`）共计 30 余个原生动态库样本指标
* **涉事软件与样本**：
  * **攻击团伙**：`Arid Viper`（又称 `APT-C-23`，被归因于与哈马斯一致的威胁行为体）
  * **关联家族谱系**：`SpyC23`、`GnatSpy`（2017）、`FrozenCell`（2017）、`VAMP`（2017）（另曾使用过短暂活跃的 iOS 植入体 `Phenakite`）
  * **伪装应用与 APK SHA-1 哈希**：
    * **`APP-UPGRADE`（基于原合法约会交友应用 `Skipped Messenger` 武器化改造）**：恶意 APK SHA-1 为 `c396327a2332bd6fbc771a97b5e0d4d1a43e8f72`（对比非武器化 Google Play 原版 `Skipped Messenger` 最后更新于 2021 年 8 月，SHA-1 为 `6e1867bd841f4dc16bef21b5a958eec7a6497c4e`，二者共用 Firebase 主机名 `skippedtestinapp[.]firebaseio[.]com`）
    * **`Teleram`（仿冒 Telegram 应用）**：`com.teleram.app.apk`（SHA-1：`46bfcb28cde424d0d11e5772c2683391b0f1491a`）
    * **`Santafi`（仿冒 Telegram 应用）**：`com.alied.santafi.apk`（SHA-1：`a610a05d6087bc1493e505fd4c1e4ef4b29697e3`）
  * **核心原生库（`.so`）**：
    * 通话录音库：`libcallrecfix.so`（编译覆盖 `arm64-v8a`、`armeabi-v7a`、`x86`、`x86_64`）
    * 厂商保活与 C2 配置解密库：`libRoams.so`、`libuoil.so` / `lib-uoil.so`（`APP-UPGRADE`）；`librealm-jni.so`（`Teleram`）；`libsonsod.so`、`libdalia.so`（`Santafi`）
  * **C2 域名与云服务基础设施**：
    * `APP-UPGRADE`（Skipped Messenger）：C2 `luis-dubuque[.]in`；Google Cloud / Firebase `rashonal.appspot.com`、`1058215140016-kv5c01acm9r7argbis96lmudg6p68koe.apps.googleusercontent.com`、`skippedtestinapp.firebaseio.com`
    * `Teleram`（`com.teleram.app`）：C2 `danny-cartwright[.]firm[.]in`；Google Cloud Storage `yellwo-473d0.appspot.com`、`314359296475-glearr20do927s2v75cgiocb585gqjgd.apps.googleusercontent.com`
    * `Santafi`（`com.alied.santafi`）：C2 `conner-margie[.]com`；Google Cloud Storage `jolia-16e7b.appspot.com`、`1095841779797-idgdkor5mh0lbjeq5spcksbj7jpdlaj9.apps.googleusercontent.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借恋爱交友与加密通讯社会工程学诱饵诱导端外侧载

* **行为序列与强迫交互**：
  1. Arid Viper 沿用其长期偏好的浪漫交友与私密通讯社会工程学剧本（将社交诱饵直接融入应用安装流程），先接近并取得目标信任，再引导受害者绕过 Google Play 官方商店，在端外下载并侧载安装恶意 APK。
  2. 2022–2023 年批次数款恶意应用呈现两类伪装形态：一类直接仿冒加密通讯软件 **Telegram**（`com.teleram.app`、`com.alied.santafi`）；另一类内部命名 **`APP-UPGRADE`**，实则脱胎于从原开发者处接手并武器化的约会交友聊天应用 **`Skipped Messenger`**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以交友聊天（Skipped Messenger 恋爱主题）、私密即时通讯（仿冒 Telegram）及应用更新管理（`APP-UPGRADE`）为理由开展社交工程诱骗，引导目标从官方应用商店之外的渠道侧载安装相应 APK。

#### 阶段 2：识别华为、OPPO、小米设备定制逻辑并弹出冗长图文索权引导流

* **行为序列与强迫交互**：
  1. 恶意应用安装启动后，主界面呈现交友聊天（Skipped Messenger）或 Telegram 风格的伪装界面，随即进入一段**包含配图说明的冗长多步引导流程（lengthy walkthrough with images）**。
  2. 该图文引导流逐步指引并诱导受害者开启 **Android 无障碍服务（Accessibility features）** 及远超正常通讯软件所需的大量高危系统权限，从而赋予应用对整台设备的高度控制权。
  3. 与此同时，内置类 `Panda` 加载外部原生库 `libRoams.so` 与 `lib-uoil.so`（`libuoil.so`），专门导入针对 **华为（Huawei）、OPPO 与小米（Xiaomi）** 厂商定制系统的适配函数，用于在国产 OEM 强省电/后台管控机制下维持长期持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用内置带有图文步骤的长篇引导向导，逐步提示用户开启无障碍辅助功能（Accessibility features）并逐项批准极高数量的系统敏感权限，以完成所谓的交友/聊天/升级功能配置。

#### 阶段 3：反卸载菜单监测与反虚拟化对抗阻断排查

* **行为序列与强迫交互**：
  1. **危险设置菜单拦截与告警（`ACCAPPService`）**：应用内的 `ACCAPPService` 类（及其子类 `SendToServerTask`）持续监视用户当前打开的系统界面菜单名称；一旦检测到英文 `"apps"` / `"applications"` 或阿拉伯语对应的“应用（Applications）”管理界面（即用户试图查看权限或卸载恶意软件的“危险菜单”），立即在日志中记录 `"User In Dangerous Menu"` 并向 C2 上报。
  2. **反沙箱/反分析闪屏循环**：应用代码经过混淆处理并具备反虚拟化机制——当运行在 Android 模拟器环境中时，即便用户或分析人员已授予所有请求的权限，应用仍会持续闪烁并反复循环弹出索权提示界面以阻碍动态分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对外诱骗话术（仅存在内部监控日志字串 `"User In Dangerous Menu"`）。

#### 阶段 4：静默调用 `libcallrecfix.so` 录制通话并经分块服务回传 C2

* **行为序列与强迫交互**：
  1. **双向通话录音（`CallRecService`）**：从外部原生二进制库 `libcallrecfix.so`（基于两个已停止维护的开源 Android 通话录音项目改造，按目标 CPU 架构编译）导入并运行独立录音服务，自 2020 年起成为 `SpyC23` 的固定核心窃密组件。
  2. **语音与文件分块窃密上传（`checkRaw` / `Moller` / `Brodie` / `Panda`）**：
     * `Panda.OnCreate()` 初始化开源上传组件 `Gotev`（Android Upload Service）与 `OKhttp`，解码隐藏在 `lib-uoil.so` 中的 C2 URI，并注册 `GarciaReceiver` 监听网络连接状态变化以便在联网时立即外传；
     * `Brodie` 负责 C2 上传请求调度，并内置 `isProbablyArabic` 方法判断语言环境；
     * `checkRaw`（复用 2017 年 `FrozenCell` 中 `RcNewService` 及 `VAMP` 的日志字串与媒体录制参数）与 `Moller`（含复用自 2017 年 `GnatSpy` 的 `JsDirService` 上传子类）共同执行音频、通话录音及本地文件窃密上传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包名演化与人员命名习惯**：
  * 旧版 `SpyC23`（2020）将核心恶意组件置于 `update.bbm` 包下；2023 年 `APP-UPGRADE` 新版将其迁移至 `apps.sklite.pacJava` 子包中，并在 `rc_cola/tas_ran_rc_col` 目录结构下沿用“以人名命名 Java 类”的家族特征（如 `Brodie`、`Moller`、`GarciaReceiver`）。
* **多家族跨代代码遗传与复用**：
  * `checkRaw` 类保留了 2017 年 `FrozenCell`（`RcNewService`）与 `VAMP` 的状态日志字串与音频录制参数（部分录音逻辑与公开 GitHub Telegram 反编译源码 `AudioRecoder.java` 存在改写相似性，但变量与日志为 Arid Viper 专属）。
  * `Moller` 类的 `JsDirService` 子类直接延续自 2017 年 Trend Micro 披露的 `GnatSpy` 样本上传机制。
* **华为/OPPO/小米厂商适配与 C2 双层解码（`Panda` 类）**：
  * 导入 `libRoams.so` 与 `lib-uoil.so`（`libuoil.so`）中的华为、OPPO、小米厂商定制函数以维持持久化。
  * 从 `lib-uoil.so` 等二进制文件解析编码后的 C2 地址：字符串先经部分 Base64 编码与外层混淆，解码时沿用旧版规则丢弃连字符（`-`）前后的冗余字符，再将空格与下划线统一替换为连字符还原真实 C2 URI（如 `luis-dubuque[.]in`、`danny-cartwright[.]firm[.]in`、`conner-margie[.]com`）。
* **反卸载与阿拉伯语环境识别**：
  * `ACCAPPService$SendToServerTask`：解析当前激活菜单名是否包含 `"apps"`、`"applications"` 或阿拉伯语“应用”词根，命中即记录 `"User In Dangerous Menu"`。
  * `Brodie.isProbablyArabic`：检测目标语言上下文，印证攻击活动明确面向阿拉伯语受害群体。
* **原生库与样本 SHA-1 指标摘录（SentinelLABS 披露）**：
  * `APP-UPGRADE` 家族库：`libRoams.so`（`17ab647f3b7ccf15b82f51e19301e682f7e8c82a` / `2f0895fa9e1a404da46f56ab13c131de1a0eac1e` / `4f58d69c53685365a4b6df70eca6fa203e6ba674` / `55c9c7a53c9468d365743f155b2af7e189586822`）、`libuoil.so`（`a8937d38cc8edb9b2dfb1e6e1c5cad6f63ae0ecc` / `ce954dcc62f17f6e31bfa9164f5976740f1b127e` / `da690c4b1569e1f0b0734762c0f274e3ba33ded1` / `f8adf63d34eb54121389b9847771d110978aec8e`）、`libcallrecfix.so`（`300fb7a0597519b99b6120d16666be9b29ee5508` / `532876649c027ebaea56604fbcd7ce909a8aa4e3` / `5476d52ab6f982bb29ba2ace0074e77523f9f655` / `e05ce0496c6d20c24997c17a65c44ccd08cb2a10`）
  * `Teleram` 家族库：`librealm-jni.so`（`03448782d5b717b7ad1a13b1841119bc033f40dd` / `12af178d20ec7e1294873304b0ea81b5fcfd6333` / `6f68e8645b4b88d7608310b7736749368398914a` / `9d9696bc552dc5dbb4d925d0fb04f77018deef50` / `de92fb9af9d6e68a001b6263b9c3158325d77f99`）、`libcallrecfix.so`（`a8e0b6fda4bc1bd93d2a0bc30e18c65eb7f07dec` / `aacb4e5f9e6b516b52d0008f2e5f58c60b46610b` / `ae8d4853377f4a553ecad0c84398ef9dc8735072` / `c0f4592df97073fb5021e2acee0a3763b8fbaf76`）
  * `Santafi` 家族库：`libsonsod.so`（`29814eacb12b53efcda496485765a30c3c2b589e` / `600442488eb9536c821188dfad9d59e987ff7a56` / `c1c5a00b22e7d12e8a41d5d8fbe625ecb218fa7c` / `fb7b9681567478a660413ec591fc802e35a55b7e`）、`libdalia.so`（`893dae5ded7eb0a35e84867e62cbbb7e831aac97` / `b9835174a9a4445dc4d5ff572a79c54f234120bf` / `cfa5ef1bff2746407f96ab5c86b66ec5cf305e77` / `eb14e05364e675fcf03934be549ae96b36b12af0`）、`libcallrecfix.so`（`31ba9425007d17745bb6b44c85042dcbd15fe837` / `5a238ade0b402c3dbef7c82406649f27ae6b479a` / `793177ffe60030fefbe6a17361b266980f151fa4` / `9c1c02a387b0aa59b09962f18e4873699d732019`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Arid Viper's Nest of SpyC23 and GnatSpy Malware Targets Android Devices with OEM Adaptations](https://www.sentinelone.com/labs/arid-viper-apts-nest-of-spyc23-malware-continues-to-target-android-devices)
