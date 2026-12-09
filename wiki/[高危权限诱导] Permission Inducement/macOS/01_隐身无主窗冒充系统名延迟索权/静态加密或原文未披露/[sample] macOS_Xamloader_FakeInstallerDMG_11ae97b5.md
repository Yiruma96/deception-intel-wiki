# [sample] Xamloader（11ae97b5）伪装下载管理器 com.ms.dmgr 的 macOS 磁盘映像加载器样本剖析

* **攻击类型**：高危权限诱导 · macOS 伪造应用安装器 DMG 挂载引导、辅助功能接口探测与 S3 Appcast 阶段载荷投递
* **活跃时间与地区**：收录于 Objective-See 在野恶意样本归档（本机分析日期 2026-12-07）· 地区分布与实际感染规模未在单包档案中披露
* **涉事软件与样本**：伪装通用下载/安装管理器 `dmgr`（`bundle_id=com.ms.dmgr`，版本 `1.0`，`LSMinimumSystemVersion=10.6`，`LSUIElement=false`）；恶意家族 `Xamloader`；签名证书 `Developer ID Application: Simon Max (GW6F4C87KX)`（注：旧档案曾误标为无代码签名，经核验容器证书链实含该开发者证书）；原始归档 `Xamloader.zip`（SHA-256 `4f644f0415f7f74f2f8a5883310b93984df6f564e2c8864323e803b208ba451d`）；主载荷 `Xamloader/Xamloader.dmg`（`452,505` 字节，解包体积 `864,256` 字节，含背景图 `has_bg_image=true`，SHA-256 `11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18`）；更新与阶段接口端点 `hxxp://static[.]appsplace[.]com[.]s3[.]amazonaws[.]com/appcast[.]xml`（指向 `Archive[.]zip`，`412,736` 字节）、`freetrialdownload[.]lan`、`stagingitnt[.]com`、`xtrdlapi[.]com`（`/interface/mac`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Xamloader_11ae97b54188_Xamloader.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Xamloader_11ae97b541884756.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：轻量化假安装器 DMG 投递与 Finder 拖拽诱导

* **行为序列与强迫交互**：
  1. 攻击者以 `452,505` 字节的轻量化磁盘映像 `Xamloader.dmg` 伪装为合法软件安装包或下载管理器进行分发，容器元数据附带 `Developer ID Application: Simon Max (GW6F4C87KX)` 开发者签名证书以降低系统拦截率。
  2. 用户双击挂载 `Xamloader.dmg` 后（解包体积 `864,256` 字节），镜像内包含自定义背景图（`has_bg_image=true`），构造常规的 Finder「拖拽安装」视觉引导界面；内层 `Info.plist` 将应用标识设置为 `com.ms.dmgr`（显示名 `dmgr`，`LSUIElement=false` 保留正常前台窗口属性），营造正经软件安装器的表象。
* **真实诱骗原话 / 界面文案**：原文及静态镜像元数据未提取到背景图上的逐字引导文本或假密码弹窗文案。

#### 阶段 2：辅助功能 API 探测与 Chrome 受保护目录定位

* **行为序列与强迫交互**：
  1. 在 `Xamloader.dmg` 解包镜像字符串中直接检出 macOS 辅助功能框架标识 `AccessibilityOidsValues_`、`NSAccessibilityOidsKeys_` 与 `NSAccessibilityConnect`，表明相关组件围绕 `AXUIElement` 辅助功能接口族构建界面驱动或内容读取能力。
  2. 镜像字符串中同时存在浏览器配置路径 `Google/Chrome/Default/Preferences`，指向直接定位并读取用户 Chrome 浏览器默认配置目录（Cookie、自动填充与登录数据所在父目录）。
  3. 静态分析边界说明：解包后的 `Xamloader.dmg` 未导出独立可执行 `Mach-O` 二进制文件（`macho_count=0`、`scripts=[]`），同族外部情报虽提及可能弹出原生假密码框索取系统口令，但本样本 DMG 解包结果内未见对应弹窗脚本或明文提示串。
* **真实诱骗原话 / 界面文案**：静态样本内 `usage_descs` 为空，未披露具体权限请求说明文案。

![阶段 2 实景（机制参照）：macOS TCC 针对受保护桌面/用户目录发起的文件访问授权弹窗参照（图中以 TextMate 为例展示「"TextMate" would like to access files in your Desktop folder.」及 Don't Allow / Allow 按钮）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：借助 Sparkle Appcast 与多域接口拉取二阶段载荷

* **行为序列与强迫交互**：
  1. `Xamloader.dmg` 容器元数据内置面向 AWS S3 的 Sparkle 更新链路 `hxxp://static[.]appsplace[.]com[.]s3[.]amazonaws[.]com/appcast[.]xml`，其 enclosure 指向 `412,736` 字节的 `Archive[.]zip` 压缩载荷。
  2. 同时镜像内保留 `freetrialdownload[.]lan`、`stagingitnt[.]com` 与 `xtrdlapi[.]com` 的 `/interface/mac` 接口路径，用于按阶段向远端服务器请求二阶段投递包，实现「轻量安装壳 + 云端按需下发」的延迟加载架构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与解包结构特征**：
  * 样本 `Xamloader.dmg` 实测 `452,505` 字节，解包成功体积 `864,256` 字节，确认存在安装引导背景图（`has_bg_image=true`）。
  * 静态解包边界：`macho_count=0`、`scripts=[]`、`xar_pkg=null`，未从镜像内层解出独立 Mach-O 可执行体。
* **Info.plist 与签名证书实证**：
  * 证书链包含 `Developer ID Application: Simon Max (GW6F4C87KX)`。
  * 内层 `Info.plist` 元数据：
    ```text
    bundle_id: com.ms.dmgr
    bundle_name: dmgr
    executable: dmgr
    version: 1.0
    LSMinimumSystemVersion: 10.6
    LSUIElement: false
    usage_descs: {}
    ```
* **高敏路径与更新端点字符串**：
  * **辅助功能与浏览器目标路径**：`AccessibilityOidsValues_`、`NSAccessibilityOidsKeys_`、`NSAccessibilityConnect`、`Google/Chrome/Default/Preferences`。
  * **Appcast 与远端接口 URL**：
    ```text
    hxxp://static[.]appsplace[.]com[.]s3[.]amazonaws[.]com/appcast[.]xml (enclosure: Archive[.]zip, 412,736 bytes)
    freetrialdownload[.]lan
    stagingitnt[.]com
    xtrdlapi[.]com/interface/mac
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 Objective-See 归档之本地样本逆向分析；关联主事件档案为 `InstallCore` 与 `SilverInstaller` 仿冒苹果原生安装向导捆绑投毒案）
* **真实下载样本**：
  * `Xamloader.dmg` 主载荷（SHA-256：`11ae97b5418847560a75e60beec470c86a593febd7492f8431dcc94650188e18`）：[Xamloader_11ae97b541884756.dmg](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Xamloader_11ae97b541884756.dmg) / [Xamloader.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/11ae97b541884756/Xamloader.dmg)
  * `Xamloader.zip` 归档包（SHA-256：`4f644f0415f7f74f2f8a5883310b93984df6f564e2c8864323e803b208ba451d`）：[Xamloader_11ae97b54188_Xamloader.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Xamloader_11ae97b54188_Xamloader.zip) / [Xamloader.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Xamloader.zip)
