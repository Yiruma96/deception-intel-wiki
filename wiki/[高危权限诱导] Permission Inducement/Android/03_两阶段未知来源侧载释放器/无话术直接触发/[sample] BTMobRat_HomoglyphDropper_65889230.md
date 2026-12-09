# [sample] BTMobRat 一阶段同形字释放器零无障碍声明诱导未知来源安装实测逆向（com.cleanmaster.mguard / 65889230）

* **攻击类型**：Android 高危权限诱导（一阶段释放器 Stage-1 Dropper、跨字符集同形字品牌仿冒与 `REQUEST_INSTALL_PACKAGES` 未知来源拆盾投放二阶段无障碍木马）
* **活跃时间与地区**：2026-12-02 捕获于 MalwareBazaar；主要以假流媒体应用名义诱骗安装侧载二阶段远控载荷；本机静态与字节取证核验于 2026-12-06 至 2026-12-07；原始单包档案未披露具体区域感染量与涉案金额
* **涉事软件与样本**：
  * 恶意家族：`BTMobRat`（一阶段释放器）
  * 劫持包名与同形字伪装名：`com.cleanmaster.mguard`（盗用知名清理工具包名）/ `'сіⲛе тѵ'`（混用西里尔小写字符与科普特字母，视觉近似 `cine tv`）
  * `minSdk` / `targetSdk`：`minSdk=25 -> targetSdk=35`（适配 Android 15）
  * 签名证书：`META-INF/TESTKEY.RSA` 测试签名（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * Manifest 权限（实测声明 7 项，**零无障碍服务声明**）：含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE` 等极简权限，不声明 `BIND_ACCESSIBILITY_SERVICE`、悬浮窗或短信读取权限
  * 载荷体量与 DEX 结构：APK 总体积约 17.49 MB（17.5 MB），磁盘仅包含 1 个未加壳 `classes.dex` 壳（5,156 字节）
  * SHA-256 哈希：`658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097`
  * 样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_658892301a5cb773.apk`；原始加密归档 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_658892301a5c_658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨字符集同形字伪装与极简一阶段释放器落地

* **行为序列与强迫交互**：
  1. 攻击者面向 Android 15（`targetSdk=35`）打包极简一阶段释放器，盗用知名清理软件 `com.cleanmaster.mguard` 包名，并以假流媒体外观诱骗受害者下载安装。
  2. 应用在清单中完全剔除无障碍服务、悬浮窗与短信读取等高敏权限，仅保留包含 `REQUEST_INSTALL_PACKAGES` 在内的 7 项权限，并将 APK 体积填充至 17.49 MB 以规避常规沙箱体积阈值与基于无障碍清单的静态拦截。
  3. 通过西里尔小写字母 `с`/`і`/`е`/`т`/`ѵ` 与科普特字符 `ⲛ`（U+2C9B）混合拼出展示名 `'сіⲛе тѵ'`，在视觉上与 `cine tv` 几乎一致，却可绕过基于 ASCII 字符的品牌名匹配规则。
* **真实诱骗原话 / 界面文案**：

> **【同形字伪装应用名称（非 ASCII 字符混淆）】**
> * `'сіⲛе тѵ'`（混用西里尔与科普特字符，视觉仿冒 `cine tv` 流媒体应用）

#### 阶段 2：诱导放行「允许安装未知应用」并经 Session 静默投放二阶段无障碍木马

* **行为序列与强迫交互**：
  1. 一阶段释放器启动后，借助 5,156 字节的极小 `classes.dex` 壳在运行时通过 `InMemoryDexClassLoader` 内存解密核心加载逻辑。
  2. 依托 `REQUEST_INSTALL_PACKAGES` 权限触发系统「安装未知应用（Install unknown apps）」引导流，诱导受害者手动开启「Allow from this source」开关拆盾。
  3. 随后释放器通过 `PackageInstaller.Session` 会话式安装机制安装内嵌的二阶段 BTMobRat 载荷 APK（由二阶段 APK 正式申请无障碍与实时控屏权限），从而借 Session 安装链路绕过 Android 13–15 侧载应用的受限设置锁定。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本磁盘仅保留 5,156 字节极小加载壳，未在静态资源中硬编码明文网页或按钮长句；运行时利用流媒体应用外观与 `REQUEST_INSTALL_PACKAGES` 触发系统未知来源安装提示，诱导用户点击前往设置放行并确认安装二阶段应用。

![阶段 2 实景（同行为序列系统流程参照）：Android 一阶段释放器触发「安装未知应用（Allow from this source）」拆盾并确认安装内嵌二阶段 APK 的标准系统交互序列参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极小磁盘壳与无静态文本暴露面**：APK 总体积 17.49 MB，但字节取证核验磁盘仅含 1 个未加壳 `classes.dex`（仅 5,156 字节），`packer_hits` 为空，明文 URL、HTML/JS 资产及 UI 密码框控件在静态节选中均为空，真实载荷依赖内存加载与二阶段投放。
* **权限极简拆解策略**：`AndroidManifest` 实测仅声明 7 项权限（含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`），完全剥离 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService` 声明，使一阶段释放器表面呈低权限特征。
* **同形字与包名/证书错位**：包名劫持 `com.cleanmaster.mguard`，签名证书为 `META-INF/TESTKEY.RSA`（`CN=Android, O=Android, C=US` 测试私钥），与流媒体名称 `'сіⲛе тѵ'`（含科普特字符 `ⲛ` U+2C9B）及清理软件原开发者完全无关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为本地单包样本静态分析与字节取证报告，样本来源于 2026-12-02 MalwareBazaar 捕获，原始旧档案未附外部网页报告 URL。
* **真实下载样本**：
  * 完整 SHA-256：`658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_658892301a5cb773.apk` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_658892301a5c_658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip`
