# [事件] Zimperium披露GoldPickaxe回归版生物特征窃密木马（2026-07）：无障碍JSON抓屏、MediaProjection直播与伪造刷脸循环录播人脸视频

* **攻击类型**：安卓高级银行木马与生物特征窃密——仿冒视频站引流、`SessionInstaller` 两阶段拆盾、无障碍抓屏与 `MediaProjection` 实时投屏、生物认证降级钓密及伪造刷脸/证件核验采集
* **活跃时间与地区**：2026 年 7 月披露（归因于亚太网络犯罪组织 `GoldFactory`） · 主攻东南亚移动银行与电子钱包市场（分析样本内嵌 118 款印尼银行应用目标列表） · 遥测在野捕获 19 个独立样本，波及 5 个国家：印度尼西亚、马来西亚、美国、新加坡、沙特阿拉伯
* **涉事软件与样本**：恶意家族 `GoldPickaxe`；初期钓鱼站伪装中文视频播放应用 `KuaiBo`，端内诱骗界面仿冒印尼官方部委应用及本机已装应用弹窗；核心文件与组件包括加密载荷 `payload_dex.bin`（配 `dex_IV.bin`、`dex_key.bin`）、原生加密通信库 `libnaLib.so` 及清单别名 `com.go.Permissions`（指向 `com.sup.hop.ui.activity.PermissionsActivity`）、`com.go.control.IdentityVerifyPhotoActivity`（指向 `com.sup.hop.ui.activity.IdentityVerifyPhotoActivity`）；高危能力涵盖 `SessionInstaller` 安装、无障碍服务、`MediaProjection` 投屏、摄像头、覆盖层与短信/通讯录/通话记录读取；完整 IOC 归档于 Zimperium GitHub 仓库（正文未列单个哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒视频应用多语种钓鱼站引流

* **行为序列与强迫交互**：
  1. 攻击者搭建仿冒 `KuaiBo` 的多语言钓鱼网站（提供 `EN` / `ID` / `PT` / `MS` 语言切换），以免费官方 Android 客户端及安装指引为诱饵，诱骗受害者手动下载初始释放器（Dropper APK）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 KuaiBo 钓鱼下载页文案】**
> * `"KuaiBo — Fast, Secure, Trusted"`（KuaiBo——快速、安全、可信）
> * `"Official Android Client — Download the latest version now"`（官方 Android 客户端——立即下载最新版本）
> * `"Download Android Version"`（下载 Android 版本）
> * `"Installation Guide — Follow these steps to get started"`（安装指南——按以下步骤开始）

![阶段 1 实景（报告原图）：仿冒 KuaiBo 官方安卓客户端的多语种钓鱼下载页，引导用户下载初始释放器 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-640fe85cb3_bae01abb.png)

#### 阶段 2：三阶段释放器与 SessionInstaller 拆盾部署

* **行为序列与强迫交互**：
  1. 受害者先安装剥离重型恶意功能的低特征 Dropper APK 以绕过静态初检。
  2. Dropper 激活后滥用 Android 原生 `SessionInstaller` API 引导部署二阶段载荷包，以此绕过新版 Android 对侧载应用施加的受限设置与无障碍限制。
  3. 载荷应用在运行期通过 AES 算法从 `dex_key.bin`、`dex_IV.bin` 提取密钥解密 `payload_dex.bin` 并动态加载至内存，同时隐藏桌面图标以阻碍常规卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：GoldPickaxe 三阶段安装架构图（用户安装 Dropper APK → 借 SessionInstaller 部署二阶段包 → 运行期内存解密加载 DEX）](../../../../assets/report_screenshots/p1_perm/zimperium-com-640fe85cb3_63bea0fe.png)

#### 阶段 3：仿冒政务/应用界面索权与生物认证降级

* **行为序列与强迫交互**：
  1. **仿冒部委页诱导授权**：展示伪装为印尼官方部委应用的身份核验界面，诱导用户点击确认按钮，借 `activity-alias` 静默跳转至 `PermissionsActivity` 收割权限。
  2. **借真图标动态钓鱼弹窗**：动态提取设备已装目标应用的高清图标渲染伪造 `AppDialog`，在用户点击 `"OK"` 后劫持跳转至远端指定的恶意网页。
  3. **强制刷脸降级窃取锁屏口令**：劫持摄像头并禁用系统原生人脸解锁，迫使设备回退至 PIN/图案认证，进而展示伪造锁屏核验界面捕获解锁凭据。
* **真实诱骗原话 / 界面文案**：

> **【动态伪造应用弹窗按钮文本】**
> * `"OK"`（确定）
>
> **【原文转述话术】**
> * 仿冒印尼官方部委应用界面要求受害者点击指定确认按钮以核验个人数据；动态应用弹窗可由远端填充标题、正文及目标应用名并附带本机真实应用图标。

#### 阶段 4：目标画像摸排、无障碍 JSON 抓屏与 MediaProjection 实时共享

* **行为序列与强迫交互**：
  1. 木马枚举设备内所有带界面应用的名称、包名与图标并回传（针对内嵌的 118 款印尼银行目标精准匹配），同步窃取短信、通讯录、通话记录与键盘输入。
  2. 借助 Android 无障碍服务实时抓取前台界面元素树并以 JSON 格式经 WebSocket 回传，同时调用原生 `MediaProjection` API 开启无限制实时屏幕共享，并可模拟点击与手势接管操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：身份证件采集与伪造刷脸循环录播人脸视频

* **行为序列与强迫交互**：
  1. 拉起伪造身份核验界面诱导受害者拍摄并上传身份证件照片。
  2. 启动专用伪造人脸识别界面诱骗受害者录制面部视频并外传，供攻击者绕过金融机构的 e-KYC 生物认证；期间远端可交替触发“识别失败”与“验证成功”提示，使受害者反复配合录制高质量活体素材。
  3. 配合全黑屏、伪造系统更新覆盖层掩盖后台动作，或以伪造指纹请求界面诱骗用户完成高危操作认证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反静态分析与隐蔽驻留**：Dropper 与二阶段载荷共享加壳机制并在运行时动态加载加密 DEX（`payload_dex.bin`）；二阶段载荷刻意省略 `AndroidManifest` 中的 `MAIN` / `LAUNCHER` 过滤器以隐匿桌面图标并阻断沙箱自动启动；同时篡改清单 XML 结构使 JADX、Apktool 等反编译工具解析崩溃而不影响系统运行。
* **组件别名兼容与原生加密通信**：利用 `activity-alias`（将旧版组件名 `com.go.Permissions`、`com.go.control.IdentityVerifyPhotoActivity` 映射至新包内对应 `Activity`）保持指令兼容；通过原生共享库 `libnaLib.so` 实施 AES 流量加密并结合请求时间戳动态生成 IV 以规避静态网络特征检测，且支持远端下发 URL 动态下载额外 APK。
* **核心安全战术归类**：整体技术栈集中于三大高阶战术——**防御规避与持久化**（`SessionInstaller` 绕过、动态加载、图标隐匿、畸形清单与强制禁用人脸解锁）、**凭据访问与信息收集**（仿冒界面钓密、无障碍 JSON 抓屏、`MediaProjection` 录屏、证件照与人脸活体视频采集）以及**命令控制与外传**（原生动态加密信道与远端界面注入）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GoldPickaxe Returns: When Your Biometric Information is as Important as Your Money - Zimperium](https://zimperium.com/blog/goldpickaxe-returns-when-your-biometric-information-is-as-important-as-your-money)
  * [Zimperium GoldPickaxe 2026-07 IOCs Repository - GitHub](https://github.com/Zimperium/IOC/tree/master/2026-07-GoldPickaxe)
