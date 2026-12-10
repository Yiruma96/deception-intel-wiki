# [sample] Anatsa 极简权限 Play 商店型假 PDF 阅读器一阶段动态加载 Dropper 实样（`moh.filemanagerrespdf` / `7231546e`）

* **攻击类型**：高危权限诱导 · Play 商店型一阶段释放器（Dropper）极简权限规避审查与二阶段热更新投毒
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 归档）· 面向全球 Google Play 文档工具用户 · 样本大小 `19.6 MB`（含 4 个 DEX 共 `31,212,872` 字节）
* **涉事软件与样本**：
  * **伪装应用与包名**：`PDF Reader & Editor`（包名 `moh.filemanagerrespdf`，`minSdk=28` → `targetSdk=31`）
  * **签名证书**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California`（伪造 Google Inc. 调试签名）
  * **恶意家族**：`Anatsa`
  * **权限与内嵌接口**：Manifest 仅声明 8 项常规权限（含组件级 `BIND_JOB_SERVICE` 共 9 条声明）及 `REQUEST_INSTALL_PACKAGES`，**零无障碍服务声明**；DEX 内埋 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check`、`type_accessibility_overlay`；内嵌 URL `https://play.google.com/store`
  * **SHA-256**：`7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_7231546ee377_7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_7231546ee377738c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：良性 PDF 工具伪装过审与基础权限热身

* **行为序列与强迫交互**：
  1. 一阶段 Dropper 伪装为体积达 `19.6 MB` 的真实可用 PDF 阅读与编辑工具 `PDF Reader & Editor`（包名 `moh.filemanagerrespdf`），具备真实的页面旋转、添加水印、添加图片及文件转换说明，以此绕过应用商店上架审核及基于高危权限阈值的传统过滤策略。
  2. 应用在 `AndroidManifest.xml` 中完全不声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 组件，仅保留 8 项常规应用权限（含 `BIND_JOB_SERVICE` 共 9 条）以及用于后续释放二阶段载荷的 `REQUEST_INSTALL_PACKAGES`。
  3. 应用启动后，以深色主界面展示“What's New”功能介绍弹窗，宣称支持从电脑访问编辑文件、查看搜索历史、收藏夹及 128 位文件加密，诱导用户点击底部 `Continue` 按钮并授予文件查看权限。
* **真实诱骗原话 / 界面文案**：

> **【PDF 阅读器伪装功能引导文案（提取自包内资源与真机实拍）】**
> * 包内资源描述：`"Allow permissions to view files"`（“允许权限以查看文件”）
> * 包内资源描述：`"An easy to use Android application to convert your files to PDF."`（“一款易于使用的将文件转换为 PDF 的 Android 应用。”）
> * 启动页弹窗 `What's New`（真机实拍）：
>   * `"Access files from PC: You can now add and edit files directry from your PC."`（“从电脑访问文件：您现在可以直接从电脑添加和编辑文件。”）
>   * `"View History: View history of your search"`（“查看历史：查看您的搜索历史”）
>   * `"Favorite and bookmark folders or files: Make your movie folder easy to access!"`（“收藏夹与书签：让您的电影文件夹更易访问！”）
>   * `"File Encryption : 128-bit encryption: Your files are safe now"`（“文件加密：128 位加密——您的文件现在很安全”）
>   * 底部按钮：`"Continue"`（“继续”）

![阶段 1 实景（本机实拍）：PDF Reader & Editor 启动后展示深色界面及“What's New”功能介绍弹窗，列出 PC 文件访问与 128-bit 加密等良性特性并引导点击 Continue](../../../../assets/samples/android/7231546ee377_emu_step1.png)

#### 阶段 2：诱导放行「未知来源应用」并释放二阶段木马载荷

* **行为序列与强迫交互**：
  1. 在通过良性文档阅读场景建立用户信任后，一阶段 Dropper 借助静默热更新或 Session 安装机制，触发 `REQUEST_INSTALL_PACKAGES` 流程。
  2. 引导用户在系统「安装未知应用（Install unknown apps）」页面手动放行 `Allow from this source` 开关并点击确认安装二阶段载荷，由二阶段 Anatsa 核心银行木马接管后续无障碍权限诱导、金融覆盖层注入与同机盗刷。
* **真实诱骗原话 / 界面文案**：一阶段静态界面仅暴露良性 PDF 诱饵文案；同序列「允许安装未知应用」拆盾确认流转见下方参照序列。

![阶段 2 实景（本机实拍·同序列系统界面参照）：两阶段释放器引导用户在系统“Install unknown apps”页面放行“Allow from this source”并确认安装二阶段 APK 的流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简清单与隐藏 DEX 敏感能力反差**：
  * APK 可完整深度解析，共含 4 个未加壳 DEX（总计 `31,212,872` 字节），无任何 native `.so` 库（`so_files` 为空）。
  * Manifest 中虽零无障碍组件声明且权限列表极简（仅包含 `REQUEST_INSTALL_PACKAGES` 及常规组件/存储等基础权限，无 `BIND_ACCESSIBILITY_SERVICE`），但 DEX 字节码中已直接检出与 PDF 阅读毫不相干的银行木马接口：`dynamic_dex_loader`（动态代码加载）、`flag_secure_check`（探测银行应用 `FLAG_SECURE` 防截屏保护）、`keyguard_pin_check`（锁屏 PIN 检测）、`type_accessibility_overlay`（无障碍覆盖层类型）以及 `a11y_find_by_id` / `a11y_find_by_text`。
* **伪造 Google Inc. 调试签名**：
  * 签名证书主体字段伪造为 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California`，用于迷惑初步的证书归属研判。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于本地归档实样深度逆向分析；关联事件档案见同目录 `[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md`）
* **真实下载样本**：
  * SHA-256：`7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anatsa_7231546ee377_7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anatsa_7231546ee377738c.apk`
