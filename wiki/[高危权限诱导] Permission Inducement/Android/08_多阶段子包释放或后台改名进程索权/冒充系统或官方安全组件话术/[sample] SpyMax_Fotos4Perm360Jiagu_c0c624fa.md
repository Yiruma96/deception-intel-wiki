# [sample] SpyMax 极简四权限「fotos」释放器恶意样本（c0c624fa）

* **攻击类型**：高危权限诱导 · 假冒相机/相册应用与仿冒 Google Play 更新诱导（极简四权限 Dropper）
* **活跃时间与地区**：2025–2026 · 葡萄牙语界面在野捕获（MalwareBazaar 在野样本池，具体感染量与波及区域未披露）
* **涉事软件与样本**：伪装应用名称 `fotos` · 包名 `rnc.rtmg.zszhhk.htcq` · 恶意家族 **SpyMax** · SDK 范围 `minSdk=21` 至 `targetSdk=29` · 声明权限数 `4` 项 · 加固指纹 `360Jiagu`（`assets/libjiagu.so`、`libjiagu_ls.so`、`libjiagu_x86.so`）· 签名证书主体 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国` · SHA-256 `c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c0c624faf2ba_c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c0c624faf2bafdcd.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒相册诱饵与更新诱导首页

* **行为序列与强迫交互**：
  1. 样本以常见系统工具名称「`fotos`」（葡萄牙语「照片」）及相机图标伪装成相册或拍照应用，冷启动后展示全屏深色页面。
  2. 页面中央放置相机图标与 `fotos` 字样，下方以葡萄牙语提示用户点击下方查看照片，并放置单个灰底 `UPDATE` 按钮，将正常查看照片的操作绑定至更新触发入口。
* **真实诱骗原话 / 界面文案**：

> **【主界面诱骗文案（葡萄牙语 / 英文按钮）】**
> * `"fotos"`（照片）
> * `"clique abaixo para ver as fotos"`（点击下方以查看照片）
> * `"UPDATE"`（更新）

![阶段 1 实景（本机实拍）：SpyMax 极简四权限样本（c0c624faf2ba）冷启动深色诱骗主页，居中展示相机图标、“fotos”名称、“clique abaixo para ver as fotos”提示及“UPDATE”按钮](../../../../assets/samples/android/c0c624faf2ba_emu_step1.png)

#### 阶段 2：高仿 Google Play 更新弹窗与释放器引导

* **行为序列与强迫交互**：
  1. 触发后，应用在 `fotos` 深色背景上叠加弹出高仿 `Google Play` 样式的底部半屏更新面板，营造官方商店更新的视觉假象（其中标题英文存在拼写错误 `Update availabile`）。
  2. 面板内附带“不要与任何人分享”提示、带 `Everyone` 分级标志的 `fotos` 图标，以及醒目的绿色 `continuar`（继续）按钮，诱导用户点击确认并经由 `PackageInstaller` 会话（`package_installer_session`）引导安装后续负载或授予进一步权限。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Google Play 底部更新弹窗文案】**
> * `"Google Play"`
> * `"Update availabile"`（有可用更新，原文拼写为 availabile）
> * `"nao compartilhe com ninguem"`（不要与任何人分享）
> * `"fotos"` / `"Everyone"`
> * `"clique abaixo"`（点击下方）
> * `"continuar"`（继续）

![阶段 2 实景（本机实拍）：SpyMax 样本（c0c624faf2ba）运行期叠加高仿 Google Play“Update availabile”面板，显示“nao compartilhe com ninguem”、带“Everyone”标志的“fotos”条目及绿色“continuar”按钮](../../../../assets/samples/android/c0c624faf2ba_emu_step2.png)

#### 阶段 3：锁屏口令探测、无障碍覆盖与二阶段载荷能力

* **行为序列与强迫交互**：
  1. 与传统一阶段直接申报数十项敏感权限的木马不同，该样本采用“个位数权限释放器”策略，仅保留极简基础权限以规避基于高危权限清单的静态初筛。
  2. 结合动态行为与敏感 API 指纹，其运行期解壳后指向 `PackageInstaller.Session` 安装会话引导、锁屏口令校验（`keyguard_pin_check`）以及无障碍节点检索与界面覆盖（`a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`）等远控窃密能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限足迹与两阶段释放架构**：APK 总大小 `8,001,678` 字节，全清单仅声明 `4` 项权限（`minSdk=21`、`targetSdk=29`），零常规特殊组件显式声明，与同类个位数权限 Dropper 一致，用于绕过传统“按高危权限数量判黑”的静态规则。
* **商业加固与异常 Zip 压缩对抗**：包内共有 `374` 个条目，DEX 层仅包含单个 `classes.dex`，同时在 `assets/` 目录携带三份 360 加固核心原生库（`libjiagu.so`、`libjiagu_ls.so`、`libjiagu_x86.so`）；并且 APK 压缩条目采用常规静态解析器不支持的压缩方式（触发 `That compression method is not supported` 解析异常），导致未脱壳状态下大量清单与证书明细在离线字节读取中不可直接还原。
* **异常 Manifest 组件结构与签名指纹**：两个 Launcher 入口 Activity 类名均被置为空字符串；签名证书采用公开/批量化制作特征的南京 NP 证书主体（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`）。
* **关联敏感 API 指纹**：逆向特征命中 `package_installer_session`、`keyguard_pin_check`、`a11y_find_by_id`、`a11y_find_by_text` 与 `type_accessibility_overlay`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本逆向与动态运行取证的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：MalwareBazaar 在野捕获样本（`2025–2026`）
  * 完整 SHA-256：`c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326`
  * 本地归档路径：
    * [SpyMax_c0c624faf2bafdcd.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c0c624faf2bafdcd.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_c0c624faf2bafdcd.apk`）
    * [SpyMax_c0c624faf2ba_c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c0c624faf2ba_c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_c0c624faf2ba_c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip`）
