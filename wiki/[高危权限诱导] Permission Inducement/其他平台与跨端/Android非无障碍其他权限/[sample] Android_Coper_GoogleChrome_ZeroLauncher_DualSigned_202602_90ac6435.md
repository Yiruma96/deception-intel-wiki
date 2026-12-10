# [sample] Android_Coper_GoogleChrome_ZeroLauncher_DualSigned_202602_90ac6435（2026-02-03 Coper 仿冒 Google Chrome 银行木马：原生库外壳与 SMS 权限诱导实样）

* **攻击类型**：Android 移动银行木马（`Coper`）· 原生库动态解壳外壳 + 仿冒 `Google Chrome` 身份诱导索取短信权限（入库登记无桌面图标隐匿与三高危组件能力）
* **活跃时间与地区**：2026-02-03（首次在野捕获）· 面向拉美/欧洲等海外移动用户投放（动态实测界面为英文环境）· 在野单包实样分析，未披露感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用与品牌**：`Google Chrome`（原始交付文件名 `e2a3c87_foto_9W`，桌面与运行时界面冒用 `Google Chrome` 名称及图标）
  * **恶意家族与登记标识**：`Coper` · 入库登记包名 `com.selfwoodk`（`targetSdk=33`，APK 体积 `1,172,703` 字节，含 19 个包内条目）
  * **签名与容器特征**：容器实测含 `META-INF/ANDROIDD.RSA` 签名文件（对应调试证书 `CN=Android Debug`）；入库登记另记录其携带南京 NP 管理器证书 `CN=np, L=南京, ST=江苏, C=中国` 双重签名（受非标准 ZIP 压缩方式影响，该双签与完整清单未能通过常规静态解析器复验）
  * **原生壳库**：4 套 ABI 原生共享库 `lib/{arm64-v8a,armeabi-v7a,x86,x86_64}/libSxnHDX.so` 及单个 `classes.dex`
  * **登记声明特征**：入库静态登记记录声明 `39` 项权限，包含无障碍服务、设备管理器（Device Admin）、通知监听（Notification Listener）三大控制组件及 `launcher_activities=0`（无桌面启动图标），ARSC 单字符键 `a` 存 `"Google Chrome"`
  * **样本 SHA-256**：`90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255`（样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_90ac64358498_90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_90ac64358498e62a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵投递、伪装侧载与原生外壳加载

* **行为序列与强迫交互**：
  1. 攻击者通过侧载渠道分发原始交付名为 `e2a3c87_foto_9W` 的安装包（入库档案记录其以“Google Chrome 安全更新”话术诱骗安装，并移除 `CATEGORY_LAUNCHER` 入口实现安装即隐藏桌面图标）。
  2. 应用运行后依赖 4 套 ABI 原生共享库 `libSxnHDX.so` 解密执行二阶段载荷，规避纯 DEX 静态特征扫描；同类两阶段投放流程在 Android 13（`targetSdk=33`）环境下亦常前置引导用户在系统“允许安装未知应用（Install unknown apps）”设置页放行来源开关。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 入库登记信息指出该样本以“Google Chrome 安全更新”名义诱导用户完成侧载安装。

#### 阶段 2：端内短信说明页配合系统运行时权限弹窗诱授

* **行为序列与强迫交互**：
  1. 在真机/模拟器动态实测中，样本启动后在底屏渲染自绘权限说明页，列出 `SMS` 复选框及“消息功能需要短信访问权限”的诱导理由，底部提供 `Allow`（允许）按钮，背景上方露出部分伪装的 Chrome 图标。
  2. 随后样本在前景直接拉起 Android 系统运行时权限弹窗，以 `Google Chrome` 名义请求“发送和查看短信”高危权限（`Allow` / `Deny`），引导用户误以为是浏览器正常功能而予以放行。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍端内自绘 SMS 授权说明页与系统弹窗原话】**
> * `"SMS"` / `"Send and receive SMS messages"` / `"SMS access required for messaging features"` / `"Allow"`（短信 / 发送和接收短信 / 消息功能需要短信访问权限 / 允许）
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？——按钮：`Allow` / `Deny`）

![阶段 2 实景（本机实拍）：Coper 实样 90ac64358498 动态运行实采画面，底屏展示伪装 Chrome 图标与「SMS access required for messaging features」自绘权限引导页，前景弹出系统权限框「Allow Google Chrome to send and view SMS messages?」](../../../assets/samples/android/90ac64358498_emu_step1.png)

![阶段 2 实景（本机实拍 · 同序列系统权限页参照）：Android 两阶段释放器诱导流程中跳转「Install unknown apps（允许安装未知应用）」系统特殊访问授权页以放行「Allow from this source」开关的真实界面流转参照（图示为同序列参照样本 Dixmax Tv 的更新伪装与未知来源放行序列）](../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 3：后台高敏权限激活与隐蔽驻留（入库登记能力）

* **行为序列与强迫交互**：
  1. 根据该样本入库登记档案，其设计意图在于由前置投放器或首次启动激活无障碍服务、设备管理器（Device Admin）与通知监听权限，并借助无桌面图标（`launcher_activities=0`）机制驻留后台以对抗用户手动查找卸载。
  2. 需说明静态分析边界：由于该实样 APK 容器采用了非标准 ZIP 压缩方式并由 `libSxnHDX.so` 加壳，常规离线静态解析器读取清单时发生中断，因此“39 项权限、无桌面图标及无障碍/通知监听声明”无法由离线 AXML 解析器直接复核，相关深层行为仍待解壳或完整运行态触发观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：动态解密目标清单与金融凭据/OTP 窃取（入库登记能力）

* **行为序列与强迫交互**：
  1. 结合阶段 2 实测确认的短信权限请求及入库登记的覆盖层窃密能力，木马在二阶段载荷解密执行后可动态拉取目标银行清单，通过覆盖层界面窃取银行登录凭据，并截获短信与通知栏中的一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **四架构原生壳库与非标准容器解析阻断**：
  * 本地落盘 APK 实体（`1,172,703` 字节）包含 `19` 个条目、单个 `classes.dex` 及全套 4 架构原生库（`lib/x86/libSxnHDX.so`、`lib/arm64-v8a/libSxnHDX.so`、`lib/armeabi-v7a/libSxnHDX.so`、`lib/x86_64/libSxnHDX.so`），运行逻辑高度封装于壳后。
  * 与同日（`2026-02-03`）捕获的变种 `dbcf1e78` 类似，该 APK 采用非标准 ZIP 压缩方法，导致标准离线解析器无法展开 `AndroidManifest.xml` 与完整 DEX 字节流。
* **签名指纹与入库登记特征边界**：
  * 容器签名目录下实测可见 `META-INF/ANDROIDD.RSA`（`Android Debug` 证书）。
  * 入库原始档案另登记其包名为 `com.selfwoodk`、`targetSdk=33`、`39` 项权限（含无障碍、设备管理与通知监听）、`launcher_activities=0`、ARSC 单字符键 `a` 存 `"Google Chrome"`，以及 `Android Debug` 与南京 `CN=np, L=南京, ST=江苏, C=中国` 双重签名；上述清单与双签细节受限于前述容器压缩对抗未能通过常规离线字节解析器独立核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告；本篇为在野单包实样逆向与真机动态分析档案，关联主事件档案：[Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码](../../Android/06_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%86%85%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E6%95%99%E8%A7%A3%E9%94%81%E5%8F%97%E9%99%90%E9%97%A8%E7%A6%81/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Coper%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BB%BF%E5%86%92%E5%BA%94%E7%94%A8%E5%BC%B9%E5%87%BA%E8%AE%BE%E7%BD%AE%E6%8E%88%E6%9D%83%E6%8C%87%E5%BC%95%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%88%AA%E7%A0%81.md)
* **真实下载样本**：
  * `Coper_90ac64358498e62a.apk`（原始归档 `Coper_90ac64358498_90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip`，原始文件名 `e2a3c87_foto_9W`）：SHA-256 `90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_90ac64358498_90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_90ac64358498e62a.apk`
