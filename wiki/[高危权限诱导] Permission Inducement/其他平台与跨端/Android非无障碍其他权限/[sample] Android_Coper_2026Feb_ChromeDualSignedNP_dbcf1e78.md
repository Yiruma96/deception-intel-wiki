# [sample] Android_Coper_2026Feb_ChromeDualSignedNP_dbcf1e78（2026-02-03 Coper 仿冒 Google Chrome 银行木马：原生加载器外壳与 SMS 权限诱导实样）

* **攻击类型**：Android 移动银行木马（`Coper`）· 原生库动态解壳释放 + 仿冒 `Google Chrome` 身份诱导索取短信高危权限
* **活跃时间与地区**：2026-02-03（首次在野捕获）· 面向海外移动用户投放（动态实测界面为英文环境）· 在野单包实样分析，未披露感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用与品牌**：`Google Chrome`（原始交付文件名 `e5b7d3d_foto_9W`，桌面与运行时界面冒用 `Google Chrome` 名称及图标）
  * **恶意家族与登记标识**：`Coper` · 入库登记包名 `com.soongrowy`（`targetSdk=33`，APK 体积 `1,172,695` 字节，含 19 个包内条目）
  * **签名与容器特征**：容器实测含 `META-INF/ANDROIDD.RSA` 签名文件（对应通用调试证书 `CN=Android Debug`）；入库登记另记录其重打包携带南京 NP 管理器证书 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（受非标准 ZIP 压缩方式影响，该双签与完整清单未能通过常规静态解析器复验）
  * **原生壳库**：4 套 ABI 原生共享库 `lib/{arm64-v8a,armeabi-v7a,x86,x86_64}/libuoIN.so` 及单个 `classes.dex`
  * **登记声明组件与权限**：入库静态登记记录声明 `38` 项权限，包括无障碍服务 `com.soongrowy.p021k`、设备管理器（Device Admin）、`REQUEST_DELETE_PACKAGES`、`CALL_PHONE` 及 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` / `BROADCAST_SMS`
  * **样本 SHA-256**：`dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379`（原始加密归档 SHA-256：`d3480477a5504a746782ebf3b7f11d89fd394a4407acf8a53096f8d570422cd3`；样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_dbcf1e78a34e_dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_dbcf1e78a34e7428.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱饵文件投递与原生外壳加载

* **行为序列与强迫交互**：
  1. 攻击者通过侧载渠道分发名为 `e5b7d3d_foto_9W` 的安装包，安装后在设备端以 `Google Chrome` 名义及浏览器图标进行伪装，隐匿其与 Google 官方完全无关的真实来源。
  2. 应用启动后依赖内嵌的四架构原生库 `libuoIN.so` 动态解壳释放实际载荷，规避针对纯 DEX 字节码的常规静态检测；若作为前置释放器运行于高版本 Android（`targetSdk=33`）设备，同类两阶段分发流程亦常引导用户在系统“允许安装未知应用（Install unknown apps）”界面打开来源授权开关以完成后续载荷落地。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本在入库描述与运行伪装中冒用 `Google Chrome` 浏览器身份诱导用户安装与授权。

#### 阶段 2：端内自绘说明页配合系统短信权限连续诱授

* **行为序列与强迫交互**：
  1. 在真实设备/模拟器动态实测中，样本启动后首先在底屏渲染自绘权限说明页，界面展示“消息功能需要短信访问权限”的合规化理由，并配以 `SMS` 复选框（`Send and receive SMS messages`）及底部醒目的 `Allow`（允许）引导按钮。
  2. 紧接着在自绘说明页上方（背景隐约露出伪装的 Chrome 图标），样本直接拉起 Android 系统运行时权限弹窗，向用户索取“允许 Google Chrome 发送和查看短信”高危权限（提供 `Allow` 与 `Deny` 选项），利用品牌信任背书迫使或诱使用户点击 `Allow`。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍端内自绘 SMS 授权说明页与系统弹窗原话】**
> * `"SMS"` / `"Send and receive SMS messages"` / `"SMS access required for messaging features"` / `"Allow"`（短信 / 发送和接收短信 / 消息功能需要短信访问权限 / 允许）
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？——按钮：`Allow` / `Deny`）

![阶段 2 实景（本机实拍）：Coper 实样 dbcf1e78a34e 动态运行实采画面，底屏展示伪装 Chrome 图标与「SMS access required for messaging features」自绘权限引导页，上方叠加系统弹窗「Allow Google Chrome to send and view SMS messages?」](../../../assets/samples/android/dbcf1e78a34e_emu_step1.png)

![阶段 2 实景（本机实拍 · 同序列系统权限页参照）：Android 两阶段释放器诱导流程中跳转「Install unknown apps（允许安装未知应用）」系统特殊访问授权页以放行「Allow from this source」开关的真实界面流转参照（图示为同序列参照样本 Dixmax Tv 的更新伪装与未知来源放行序列）](../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 3：高敏系统控制权扩展与受限设置应对（入库登记能力）

* **行为序列与强迫交互**：
  1. 根据该样本入库登记档案，其完整权限体系旨在进一步诱导用户授予无障碍服务（`com.soongrowy.p021k`）及设备管理器（Device Admin）控制权，并针对 `SDK 33`（Android 13）引入的受限设置机制设计拆解引导。
  2. 需说明静态分析边界：由于该实样 APK 容器采用了非标准 ZIP 压缩方式并由 `libuoIN.so` 加壳，常规离线 AXML 清单解析器在解析阶段中断，因此“无障碍服务与设备管理器清单声明”无法由独立静态字节解析器二次复核，上述深层诱导链路需依赖二阶段解壳或完整动态运行进一步触发观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：短信劫持与持久防卸载（入库登记能力）

* **行为序列与强迫交互**：
  1. 在取得阶段 2 实测验证的短信收发权限后，木马具备读取与截获银行一次性验证码（OTP）及向外发送恶意短信的能力。
  2. 结合入库登记的 `CALL_PHONE`、`REQUEST_DELETE_PACKAGES`、无障碍服务与设备管理器权限组合，实现通话控制、金融凭据窃密与对抗卸载的持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **原生加载器外壳与非标准容器对抗**：
  * 本地落盘 APK（`1,172,695` 字节）包含 `19` 个条目、单个 `classes.dex` 与完整 4 套 ABI 原生共享库（`lib/x86/libuoIN.so`、`lib/arm64-v8a/libuoIN.so`、`lib/armeabi-v7a/libuoIN.so`、`lib/x86_64/libuoIN.so`），由原生 `.so` 承担动态解壳加载职责以隐蔽载荷逻辑。
  * APK 压缩结构存在非标准 ZIP 压缩方法，导致标准静态清单解析器读取 `AndroidManifest.xml` 失败，无法直接从离线字节流还原完整权限清单及 `classes.dex` 明文逻辑。
* **签名证书指纹记录与可复核边界**：
  * 本地容器签名目录下可见单证书文件 `META-INF/ANDROIDD.RSA`（对应调试签名 `CN=Android Debug`）。
  * 入库原始档案另记录该样本同时携带国内逆向工具默认签名 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（与同日捕获的同家族变种 `90ac6435` 一致），以及登记包名 `com.soongrowy`、服务类 `com.soongrowy.p021k` 和 38 项高危权限；因前述压缩方法对抗导致清单与双签名特征未能通过常规离线解析工具链独立提取，归属静态不可完全穿透外壳样本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告；本篇为在野单包实样逆向与真机动态分析档案，关联主事件档案：[Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码](../../Android/06_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%86%85%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E6%95%99%E8%A7%A3%E9%94%81%E5%8F%97%E9%99%90%E9%97%A8%E7%A6%81/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Coper%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BB%BF%E5%86%92%E5%BA%94%E7%94%A8%E5%BC%B9%E5%87%BA%E8%AE%BE%E7%BD%AE%E6%8E%88%E6%9D%83%E6%8C%87%E5%BC%95%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%88%AA%E7%A0%81.md)
* **真实下载样本**：
  * `Coper_dbcf1e78a34e7428.apk`（原始归档 `Coper_dbcf1e78a34e_dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`，密码 `infected`）：SHA-256 `dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_dbcf1e78a34e_dbcf1e78a34e742832a2dbe46eec985ede3ff659c7f5801611c3b22b5a5cd379.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_dbcf1e78a34e7428.apk`
