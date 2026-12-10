# [sample] Vultur 一阶段伪装数据恢复工具 RecoverFilesDropper 极简权限投放链剖析（4c950bb7）

* **攻击类型**：高危权限诱导 · 假冒文件恢复工具（一阶段零无障碍精简释放器）诱导开放存储与未知来源安装权限以投递二阶段木马
* **活跃时间与地区**：首次捕获/归档时间段为 2025–2026（MalwareBazaar 在野样本） · 界面为英文，具体活跃国家与感染规模未在单包档案中披露
* **涉事软件与样本**：恶意家族 `Vultur`（一阶段 Dropper） · 伪装应用 `RecoverFiles`（界面顶部标题显示 `Recovery Files`，包名 `com.umac.recoverallfilepro`，`minSdk=26` / `targetSdk=30`，体积 `3,454,589` 字节） · 签名信息（旧档案记载 `CN=Umair, OU=u, O=Umairco, L=Rwp, State/Province=Punjab, Country=0092`；本地归档结构含 `META-INF/BNDLTOOL.RSA` 构建签名痕迹） · 关键清单权限 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`DUMP`、`READ_EXTERNAL_STORAGE` / `WRITE_EXTERNAL_STORAGE`（共 13 项，零无障碍声明） · SHA-256 `4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_4c950bb7556d_4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_4c950bb7556d287b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以免费误删文件恢复工具外衣诱导启动

* **行为序列与强迫交互**：
  1. 恶意软件伪装为实用型工具 `RecoverFiles`（界面标题显示 `Recovery Files`），首屏采用极简浅紫灰背景，仅放置 `START`（开始）与 `TRANSLATE`（翻译）两个青色胶囊按钮，以“免费恢复误删照片、音频与视频”吸引受害者使用。
  2. 应用在 `AndroidManifest.xml` 中故意隐藏了所有敏感行为特征：未声明 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`DeviceAdmin`、短信读取或通知访问权限，使静态安全扫查仅呈现低权限实用工具外观。
* **真实诱骗原话 / 界面文案**：

> **【应用首屏诱导界面按钮文案】**
> * `"Recovery Files"`（文件恢复）
> * `"START"`（开始）
> * `"TRANSLATE"`（翻译）

![阶段 1 实景（本机实拍 · SHA-256 前缀 4c950bb7556d 动态运行画面）：浅色应用首屏展示 Recovery Files 标题及 START、TRANSLATE 两个青色胶囊按钮](../../../../assets/samples/android/4c950bb7556d_emu_step1.png)

#### 阶段 2：借媒体恢复功能合理化存储授权并铺垫安装权限

* **行为序列与强迫交互**：
  1. 用户点击 `START` 进入主功能页后，界面依次展示 `IMAGES`（图片）、`AUDIOS`（音频）、`VIDEOS`（视频）等分类恢复按钮。
  2. 应用紧接着调用系统媒体存储权限请求，弹出 `"Allow RecoverFiles to access photos and media on your device?"`（允许/拒绝）对话框，以“扫描可恢复媒体文件”为由合理解释权限索取。
* **真实诱骗原话 / 界面文案**：

> **【功能分类界面与系统权限弹窗文案】**
> * `"IMAGES"` / `"AUDIOS"` / `"VIDEOS"`（图片 / 音频 / 视频）
> * `"Allow RecoverFiles to access photos and media on your device?"`（允许 RecoverFiles 访问您设备上的照片和媒体内容吗？——系统原生权限对话框）

![阶段 2 实景（本机实拍 · SHA-256 前缀 4c950bb7556d 动态运行画面）：Recovery Files 功能页呈现 IMAGES、AUDIOS、VIDEOS 按钮，同时叠加系统媒体与照片访问授权弹窗](../../../../assets/samples/android/4c950bb7556d_emu_step2.png)

#### 阶段 3：伪装“更新服务条款”掩护二阶段载荷投放

* **行为序列与强迫交互**：
  1. 原旧档案记载，该释放器在潜伏或用户触发后续恢复流程时，通过“安装应用更新即同意服务条款（`general_conditions`）”的常规软件更新流程，配合清单中声明的 `REQUEST_INSTALL_PACKAGES` 权限引导加载/安装二阶段恶意安装包，从而在不惊动用户的前提下将完整 Vultur（AlphaVNC 无障碍控屏）载荷投递至设备。（注：本地静态字符串遍历未在明文表直接检索到 `general_conditions` 原串，该行为描述源自样本关联研判档案。）
* **真实诱骗原话 / 界面文案**：

> **【关联档案记录的假更新协议提示】**
> * `"By installing the update, you agree to..."`（安装此更新即表示您同意……）

---

### 真实样本静态逆向与代码对抗特征

* **包体与结构特征**：体积 `3,454,589` 字节（约 3.45 MB），仅含 **1 个未加壳 DEX 文件**（`3,245,176` 字节），共 `730` 个归档条目，无原生 `.so` 库，未命中商用加壳特征。
* **Manifest 权限实测明细**：
  * 本地磁盘静态取证核验清单共声明 **13 项权限**（旧档案摘要曾误记为 12 项），关键权限包括 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`DUMP`、`READ_EXTERNAL_STORAGE` / `WRITE_EXTERNAL_STORAGE`。
  * 清单级 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE` 命中均为零，属于典型的零无障碍一阶段投递器；其声明普通三方应用无法获得的 `android.permission.DUMP` 属于异常清单配置特征。
* **签名与外联特征**：
  * ZIP 签名目录包含 `META-INF/BNDLTOOL.RSA`（Android App Bundle 构建工具 `bundletool` 打包痕迹）；旧档案另记载证书主体 `CN=Umair, OU=u, O=Umairco, L=Rwp, State/Province=Punjab, Country=0092`。
  * 本地静态字符串提取可见 URL 仅包含 `hxxps://play[.]google[.]com/store`，未暴露明文 C2 域名；旧档案另记录其 DEX 中存在 `a11y_find_by_text` 引用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为基于 MalwareBazaar 在野样本与本地实测整理的个案档案，关联母事件：`[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马`）。
* **真实下载样本**：
  * SHA-256：`4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_4c950bb7556d_4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_4c950bb7556d287b.apk`
