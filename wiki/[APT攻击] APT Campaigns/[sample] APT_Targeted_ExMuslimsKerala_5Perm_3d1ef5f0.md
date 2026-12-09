# [sample] APT_Targeted_ExMuslimsKerala_5Perm_3d1ef5f0：南亚宗教社群定向 5 权限 Kodular 低代码间谍实样

* **攻击类型**：面向区域特定宗教/社会社群的 Android 定向低代码间谍软件投递（Kodular / AppInventor 低代码壳伪装 + 零无障碍 5 权限极简清单绕过权限审计 + 动态 DEX 加载与 WebView JS 桥接对抗）
* **活跃时间与地区**：2025–2026 年捕获 · 靶向南亚印度喀拉拉邦（Kerala）特定宗教/社会社群（`ExMuslims of Kerala`） · 原文与本地归档未披露具体受害人数量或感染规模。
* **涉事软件与样本**：
  * **伪装应用名称与包名**：显示名 `ExMuslims of Kerala` · 包名 `io.kodular.medialiveindia.ExMuslims_Of_Kerala`（Target/Compile `SDK 30`）
  * **恶意家族**：`Targeted-KodularSpy`（基于 `AppInventor/Kodular` 低代码平台构建）
  * **签名证书**：`Common Name: medialiveindia@gmail.com, Organization: AppInventor for Android, Country: US`
  * **权限声明（共 5 项，零无障碍服务声明）**：`android.permission.INTERNET`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.ACCESS_WIFI_STATE`、`android.permission.READ_EXTERNAL_STORAGE`、`android.permission.WRITE_EXTERNAL_STORAGE`
  * **DEX 高敏能力特征**：包含 `classes.dex`、`classes2.dex`（2 个未加壳 DEX 共 `10,828,756` 字节，全包 `5,938,157` 字节），静态检出 `dynamic_dex_loader`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_id`、`a11y_find_by_text` 等能力符号
  * **样本 SHA-256**：`3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Targeted-KodularSpy_3d1ef5f0be8b_3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Targeted-KodularSpy_3d1ef5f0be8b278f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：区域宗教/社会社群主题定向诱饵接触与分发

* **行为序列与强迫交互**：
  1. 攻击者使用 `AppInventor / Kodular` 低代码可视化开发平台快速封装一款高度垂直的社群主题 Android 安装包，将应用直接命名为指向印度喀拉拉邦特定社会与宗教探讨群体的 `ExMuslims of Kerala`（包名 `io.kodular.medialiveindia.ExMuslims_Of_Kerala`），面向窄众社群成员定向分发安装。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装名称与开发者身份信息（APK 清单及签名直出）】**
> * 应用显示名：`ExMuslims of Kerala`
> * 开发者签名 CN：`medialiveindia@gmail.com`（组织：`AppInventor for Android`）
> * *(原文与样本元数据未披露上游聊天或网页引流的具体对话文本。)*

#### 阶段 2：极简 5 权限清单侧载安装与常规权限审查规避

* **行为序列与强迫交互**：
  1. 受害者侧载并安装该 5.9 MB（`5,938,157` 字节）APK 时，系统仅展示最基础的网络访问与外部存储读写共 **5 项权限**（`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`）。
  2. `AndroidManifest.xml` 中**完全未声明** `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 或 `REQUEST_INSTALL_PACKAGES` 等高敏权限与系统无障碍服务组件，以此在安装与初审阶段降低目标警觉，并规避以无障碍/高危权限集合为核心特征的静态检测规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面的额外诱导文本（应用仅触发基础网络与存储权限申请，无无障碍服务开启引导）。

#### 阶段 3：低代码外壳内动态加载与高敏界面/交互能力触发

* **行为序列与强迫交互**：
  1. 应用运行后依托 Kodular 低代码运行框架展开内部两个未加壳 DEX（总计 `10,828,756` 字节），利用外部存储读写权限及网络权限支撑后续逻辑运行。
  2. 尽管清单文件仅含 5 项常规权限，DEX 字节码层面静态检出动态 DEX 加载（`dynamic_dex_loader`）、无障碍类型覆盖层（`type_accessibility_overlay`）、锁屏 PIN 状态检查（`keyguard_pin_check`）、WebView JavaScript 桥接（`webview_js_interface`）以及 `a11y_find_by_id`、`a11y_find_by_text` 界面节点检索等高敏能力特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段运行时界面交互文案与动态下发页面内容。

#### 阶段 4：数据收集与网络外传边界

* **行为序列与强迫交互**：
  1. 借助已声明的 `INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE` 与外部存储权限，应用具备通过网络与内置 WebView / 动态加载代码通道收集设备网络状态、外部存储文件或界面交互数据并向远端回传的能力；具体 C2 域名与动态二阶段载荷内容未在静态归档样本中直接暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 容器与未加壳 DEX 实证**：
  * 样本体积 `5,938,157` 字节，ZIP 容器结构完整（共 553 项，`badpack=False`），无商用加壳特征；包含 `classes.dex` 与 `classes2.dex` 两个未加壳 DEX，总计 `10,828,756` 字节。
* **`AndroidManifest.xml` 极简 5 权限清单（实测二进制 XML 提取）**：
  ```xml
  <manifest package="io.kodular.medialiveindia.ExMuslims_Of_Kerala">
      <uses-permission android:name="android.permission.INTERNET" />
      <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
      <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
      <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
      <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
      <!-- 未注册任何 BIND_ACCESSIBILITY_SERVICE 无障碍服务或设备管理员组件 -->
  </manifest>
  ```
* **签名证书与 DEX 能力指纹**：
  * 证书主体：`Common Name: medialiveindia@gmail.com, Organization: AppInventor for Android, Country: US`
  * DEX 静态命中特征标签：`dynamic_dex_loader`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_id`、`a11y_find_by_text`（动态交互与具体控制指令依赖运行时触发，静态样本未含明文 C2 URL）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页报告链接（本篇为本地落盘实样独立逆向剖析；同主题战役背景参见仓库同目录 `[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动`）。
* **真实下载样本**：
  * `Targeted-KodularSpy` (`ExMuslims of Kerala`)：MalwareBazaar 归档 [bazaar.abuse.ch/sample/3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98](https://bazaar.abuse.ch/sample/3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98/) | SHA-256 `3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Targeted-KodularSpy_3d1ef5f0be8b_3d1ef5f0be8b278f033b80e11b939a6640390597fae885325fa7e91479028a98.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Targeted-KodularSpy_3d1ef5f0be8b278f.apk`
