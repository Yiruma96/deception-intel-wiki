# [事件] Cleafy剖析Vultur安卓银行木马Google Play潜伏链：假应用更新诱导未知来源侧载、无障碍控屏与“不兼容已移除”假提示掩护

* **攻击类型**：两阶段官方商店潜伏诱导（Google Play 上架干净的 Brunhilda Dropper 释放器，通过隐写逃避查杀，弹窗诱导假应用更新并开启未知来源侧载 Vultur 银行木马，夺取无障碍后弹出虚假卸载报错掩护长期后台录屏盗刷）
* **活跃时间与地区**：2022 年 10 月初发现并向 Google 举报，2022 年 11 月 4 日公开披露（此前两个月内观测到客户侧 Vultur 感染量显著上升） · 全球（官方商店分发） · Google Play 涉事 Dropper 应用下载量已达 `100,000+`（4.4★，403 条评价）
* **涉事软件与样本**：
  * **Google Play 伪装 Dropper 应用**：`Recover Audio, Images & Videos`（伪装数据恢复工具，包名 `com.umac.recoverallfilepro`，开发者名称 `xed tech`，联系邮箱 `sherazulhaq60@gmail.com`，含广告，所属释放器家族为 `Brunhilda dropper`）
  * **Dropper MD5 与 C2**：`89a5ebab2b9458e0d31dca80c2cd3e02`；C2 域名 `frappucinos[.]shop`
  * **二阶段银行木马家族**：Vultur（需由 Dropper 安装并启动，直接单独安装分析时不会启动也不连接 C2）
  * **Vultur MD5 与 C2**：`95c8f5879f6d83d7c98a8d737cf2783e`；C2 域名 `flipstageparty[.]club`
  * **高危权限**：Dropper 阶段仅申请 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`ACCESS_FINE_LOCATION`、`READ/WRITE_EXTERNAL_STORAGE` 等常见少敏权限（`minSdkVersion="26"`，`targetSdkVersion="30"`）；二阶段 Vultur 索取 Android 无障碍服务（Accessibility Services）以实现键盘记录、屏幕录制与设置页拦截

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方应用商店干净上架与隐写载荷逃逸

* **行为序列与强迫交互**：
  1. 攻击者开发伪装成手机文件恢复工具的应用 `Recover Audio, Images & Videos`（`com.umac.recoverallfilepro`），仅申请少量常规及存储/安装请求权限，以极小体积通过 Google Play 审核并在官方商店上架，累计获得超过 10 万次下载。
  2. 应用内置多重反分析对抗：全部代码混淆、字符串采用 AES 算法加密、启动后先执行多轮模拟器与沙箱环境检测；真正用于连接 C2 下载 Vultur 的代码被隐写加密存放在应用 `assets` 目录的一张 PNG 图片中。
  3. 仅在真实手机环境中，Dropper 从 PNG 图像解密还原出 ZIP 压缩包与内含的 `.dex` 文件，完成内存加载后立即将磁盘上的 ZIP 和 `.dex` 文件删除以抹除痕迹。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店伪装应用详情页文案（图 1）】**
> * 应用名：`"Recover Audio, Images & Videos"`（“恢复音频、图片与视频”）
> * 开发者：`"xed tech"`（标注 `"Contains ads"`）
> * 商店截图功能标签：`"Recover Deleted Videos & Files"` / `"Scanning Photos & Videos"` / `"Restore Files"` / `"Restore Audios"` / `"Restore Videos"` / `"Start Scanning"`（“恢复已删除视频与文件” / “扫描照片与视频” / “还原文件” / “还原音频” / “还原视频” / “开始扫描”）

![阶段 1 实景（报告原图）：Vultur 释放器在 Google Play 商店伪装为数据恢复工具 Recover Audio, Images & Videos，已获 10 万以上下载](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-75ae88d77f_4e76ee2b.png)

#### 阶段 2：持续“假应用更新”弹窗诱导开启未知来源侧载

* **行为序列与强迫交互**：
  1. 受害者从受信任的 Google Play 商店安装并打开该恢复工具后，Dropper 利用其提前声明的 `REQUEST_INSTALL_PACKAGES` 权限，在应用界面向用户持续弹出逼真的“应用更新”提示，要求用户立即下载并安装一个新应用包。
  2. 为顺利装入未上架 Google Play 的真正银行木马，Dropper 引导受害者在 Android 系统权限弹窗中明确允许该应用「安装未知应用（来自非 Google Play 官方商店来源的 APK）」，从而完成二阶段 Vultur 载荷的本地侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Dropper 向受害者持续显示一个请求下载新应用的更新提示弹窗，将该更新伪装为合法应用升级，引导用户同意从非官方商店来源安装未知应用。

#### 阶段 3：诱导开启无障碍服务并弹出“不兼容已移除”假报错掩护

* **行为序列与强迫交互**：
  1. Vultur 经由 Dropper 安装并启动后（若单独安装则拒绝运行），立即向受害者弹出诱导窗口，索取 Android 无障碍服务（Accessibility Services）权限以接管设备控制权。
  2. 一旦受害者授予无障碍权限，Vultur 立即展开心理战掩护以消除怀疑：
     * 在界面上向用户弹出一条伪装成 Google Play 系统的错误警告：宣称该更新与当前 Play 商店版本不兼容并将被移除；
     * 紧接着在屏幕底部弹出短暂的系统 Toast 提示，告知用户「该应用已被移除」；
     * 同时在手机桌面隐藏自身应用图标。
  3. 当受害者信以为真、以为安装失败已自动卸载而放松警惕后，Vultur 利用已夺取的无障碍权限直接拦截并阻止用户打开系统「设置（Settings）」应用查看已安装软件列表。
* **真实诱骗原话 / 界面文案**：

> **【Vultur 获权后用于麻痹受害者的虚假 Play 商店报错弹窗】**
> * `"This update is incompatible with the current version of the Play Store and will be removed"`（“此更新与当前版本的 Play 商店不兼容，将被移除”）
>
> **【原文转述话术】**
> * 虚假报错弹窗之后紧跟一条 Toast 小弹窗提示，称该应用已被移除（`"saying that the application has been removed"`）。

#### 阶段 4：夜间静默录屏与键盘记录实施账户接管（ATO）

* **行为序列与强迫交互**：
  1. 隐匿驻留后，Vultur 持续利用无障碍击键记录（Keylogging）和实时屏幕录制（Screen Recording）能力采集受害者操作银行应用时的全部输入信息与屏幕画面，并回传至 C2 服务器 `flipstageparty[.]club`。
  2. 根据 Cleafy 调查观测，Vultur 背后的威胁操作者通常选择在受害者所在时区的**夜间时段**利用已获取的信息发起账户接管（ATO）与银行欺诈转账。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Dropper 清单权限与运行约束**：
  Google Play 端释放器（`com.umac.recoverallfilepro`）`AndroidManifest.xml` 声明 `compileSdkVersion="30"`、`minSdkVersion="26"`、`targetSdkVersion="30"`，仅包含 13 行常见权限声明，其中最核心的跨源安装跳板为 `android.permission.REQUEST_INSTALL_PACKAGES` 与 `android.permission.QUERY_ALL_PACKAGES`：
  ```xml
  <manifest android:compileSdkVersion="30" android:compileSdkVersionCodename="11">
      <uses-sdk android:minSdkVersion="26" android:targetSdkVersion="30"/>
      <meta-data android:name="android.support.VERSION" android:value="25.3.1"/>
      <uses-permission android:name="android.permission.ACCESS_WIFI_STATE"/>
      <uses-permission android:name="android.permission.INTERNET"/>
      <uses-permission android:name="android.permission.QUERY_ALL_PACKAGES"/>
      <uses-permission android:name="android.permission.INTERNET"/>
      <uses-permission android:name="android.permission.WAKE_LOCK"/>
      <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/>
      <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
      <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
      <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE"/>
      <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/>
      <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
      <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
      <uses-permission android:name="com.android.vending.BILLING"/>
  ```

![静态分析实景（报告原图）：Vultur 商店释放器 AndroidManifest 片段，仅申请少敏基础权限配合 REQUEST_INSTALL_PACKAGES 完成侧载跳板](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-75ae88d77f_67a9268d.png)

* **多重对抗与反沙箱链**：
  * **PNG 隐写与自删除**：将含第二阶段加载逻辑的加密 ZIP/DEX 隐藏于 `assets` 目录的 PNG 图片中，内存解密加载后即删除磁盘临时 ZIP 与 `.dex` 文件。
  * **反模拟器与联动启动校验**：全代码混淆 + AES 字符串加密 + 多重模拟器/沙箱检测；二阶段 Vultur 强制校验自身是否由 Dropper 安装并启动，直接单包安装时保持静默且不连 C2。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Android Malware's Journey: From Google Play to banking fraud - Cleafy Labs](https://www.cleafy.com/cleafy-labs/the-android-malwares-journey-from-google-play-to-banking-fraud)
