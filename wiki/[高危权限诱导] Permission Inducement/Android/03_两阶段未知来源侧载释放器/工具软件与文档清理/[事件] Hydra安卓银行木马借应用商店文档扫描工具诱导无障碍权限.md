# [事件] Hydra 安卓银行木马借应用商店文档扫描工具诱导无障碍权限

* **攻击类型**：高危权限诱导 · Google Play 上架恶意下载器（Hostile Downloader）、`REQUEST_INSTALL_PACKAGES` 二阶段侧载、无障碍服务与设备管理器劫持、Tor 洋葱路由 C2 通信及银行/加密钱包覆盖层窃密
* **活跃时间与地区**：2019 年初首次发现，2022-05 至 2022-06 借 Google Play 上架爆发（2022-05-30 更新、2022-06-03 发布），2023–2024 年持续出现多国变体 · 早期聚焦哥伦比亚与欧洲（含德国商业银行 Commerzbank 用户），经官方应用商店扩散后波及全球 Android 用户 · 披露定量指标：Cyble 披露伪装上架 Google Play 的 `Document Manager` 下载器在短时间内获得 **10,000+ 次安装**，此前 2022 年 4 月起 Hydra 已先通过钓鱼站点攻击哥伦比亚并长期活跃于欧洲银行目标。
* **涉事软件与样本**：
  * **威胁家族**：`Hydra`（Android 银行木马，常借助自定义加壳器或商业壳如 `DexProtector` 保护，运行时释放 DEX `rfrNI.json`）。
  * **恶意下载器（Play Store 上架载体）**：`Document Manager`（开发者账号 `anatolijserba4`，联系邮箱 `anatolijserba487@gmail.com`，站点 `https://green-elephant.space/`，包名 `com.anatolijserba.docscanner`，版本 `8.8.4`，仅声明 6 项权限并利用 `REQUEST_INSTALL_PACKAGES`）| SHA-256 `70b9e0094ccb6a3e47bcb6fe66946dea4c233b5a6e9d7c5de29bfd852666a235`（SHA-1 `3a1bcdb56fa736d25221e5a9ded91172ff96e0e5`、MD5 `dc4a4995535d628102ef4f286b867e49`）。
  * **二阶段投递与在野仿冒载体**：`doc_hy_0806_obf_3.apk`（SHA-256 `c7300e6de3d9c6f1ad622a1e884f00d43340c381fb87c87514ef3ca2156fdf5b`、SHA-1 `4155c71ee1e03cefe5b67bc89c2235266327baa4`、MD5 `116fea8c63bce4908ec1307e20ed96ba`）；在野关联变体仿冒德国商业银行 `Commerzbank Sicherheitsupdate` / `Commerzbank Banking Update`、`Play Store`、`Chrome` 及系统 `Settings`。
  * **C2 与下载基础设施**：下载器端点 `hxxps://trackerpdfconnect[.]com/get_random_file`（从托管池随机拉取 Hydra APK）；Tor 代理接口 `hxxp://newdb5ge5dz5schqawxsxuomspxsyb5xqk65v4j2fdeynds4vsgstrad[.]onion/api/mirrors`；明网 C2 服务器 `hxxp://servservfreeupdate[.]top`、`hxxp://wayneconnectingservice[.]hk`、`hxxp://allupdatesecuretynow[.]com`。
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`（下载器核心权限）、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`NotificationListenerService`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
  * **关联本地实样（SHA-256）**：
    1. `Hydra`（`com.grand.snail` / `Commerzbank Sicherheitsupdate`）SHA-256：`c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c0e391e254b74359.apk`
    2. `Hydra`（`com.grand.thinpad` / `Chrome`）SHA-256：`c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_c565f4b9b3c6_c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c565f4b9b3c6bb09.apk`
    3. `Hydra`（`com.bafraawva.tosljjouv` / `Play Store`）SHA-256：`fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_fb61404d33ac_fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_fb61404d33ac0737.apk`
    4. `Hydra`（`Commerzbank Banking Update`）SHA-256：`3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra-Commerzbank-TripleCrown-AP_3779e67d696b_3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra-Commerzbank-TripleCrown-AP_3779e67d696ba3ef.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借 Google Play 实用工具上架与银行/浏览器更新钓鱼）

* **行为序列与强迫交互**：
  1. **极简权限实用工具上架 Google Play（Hostile Downloader 策略）**：攻击者以 `anatolijserba4` 开发者名义在 Google Play 上架伪装为 PDF 文档扫描管理工具的 `Document Manager`（`com.anatolijserba.docscanner`）。应用本身具备基础的 PDF 转换、扫描与二维码识别界面，清单仅声明 6 项权限，以此绕过应用商店自动化审核与机器学习风控模型，短时间内累计 **10,000+ 次下载**。
  2. **钓鱼页与品牌更新伪装**：在独立侧载链中（如 2022 年 4 月哥伦比亚行动及 2023–2024 年欧洲变体），攻击者则通过钓鱼网站宣称手机存在病毒或需要安装安全更新，诱导直接下载伪装成 `Commerzbank Sicherheitsupdate`、`Commerzbank Banking Update`、`Chrome` 或 `Play Store` 的安装包。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店 `Document Manager` 简介文案（Cyble 报告截图）】**
> * `"The Document Manager lets you simplify your work: 1. Scanning documents, receipts and checks. 2. Fine-tune the image using filters to enhance 3. Easy document management 4. Free text recognition from the scanner directly...."`（直译：Document Manager 可简化您的工作：1. 扫描文档、收据与支票。2. 使用滤镜微调图像以增强效果。3. 便捷的文档管理。4. 直接从扫描仪免费识别文本……）

![阶段 1 实景（报告原图）：Hydra 下载器 Document Manager 在 Google Play 商店页面已获 10K+ 下载](../../../../assets/report_screenshots/p1_perm/cyble-com-f020ad4c66_2f6c46c9.png)

#### 阶段 2：诱导进入与二阶段侧载（假更新弹窗骗取「安装未知应用」权限）

* **行为序列与强迫交互**：
  1. **应用内弹出假更新确认框**：用户在打开 `Document Manager` 后，界面弹出伪造的 `"Installing the update"` 对话框，提示必须安装更新包并要求点击 `"OK!"`。
  2. **引导开启 `Allow from this source` 并随机拉取载荷**：利用声明的 `REQUEST_INSTALL_PACKAGES` 权限触发系统弹窗，以「安全限制」为由引导用户跳转至系统 **Install unknown apps（安装未知应用）** 设置页开启 `Allow from this source`。
  3. **后台请求 C2 并安装同名二阶段木马**：获得授权后，下载器向 `hxxps://trackerpdfconnect[.]com/get_random_file` 发起请求，从 C2 托管池中随机拉取加壳后的 Hydra APK（如 `doc_hy_0806_obf_3.apk`）提示安装（系统安装框显示无需特殊权限），安装完成后桌面会出现第二个同名 `Document Manager` 图标。
* **真实诱骗原话 / 界面文案**：

> **【应用内假更新弹窗原话（Cyble 报告 Figure 3 实录）】**
> * `"Installing the update"`（正在安装更新）
> * `"Update package should to be installed. Please, confirm it"`（需要安装更新包。请确认）
> * `"OK!"`（确定！）
>
> **【Android 系统侧载拦截与安装确认提示（Cyble 报告 Figure 3 实录）】**
> * `"For your security, your phone is not allowed to install unknown apps from this source."`（为了您的安全，您的手机不允许安装来自此来源的未知应用。）
> * `"Do you want to install this application? It does not require any special access."`（是否安装此应用？它不需要任何特殊权限。）

![阶段 2 实景（报告原图）：Cyble 还原 Document Manager 假更新诱导开启未知来源并释放 Hydra 木马完整执行流](../../../../assets/report_screenshots/p1_perm/cyble-com-f020ad4c66_9cb08ece.png)

#### 阶段 3：端内强迫交互与特权闭环（禁返回多步教学 + 厂商专页 + 拆盾 Play Protect）

* **行为序列与强迫交互**：
  1. **三步 / 四步白底无障碍教学页与「禁返回」重拉机制**：
     * Cyble 披露的 `Document Manager` 二阶段 Hydra 载荷在启动后展示 3 步教学页，列出 `"Step 1. - Go to Settings"` → `"Step 2. - Open "Downloaded Services" menu"` → `"Step 3. - Activate services for the Document Manager"`，底部配 `"Enjoy your new opportunities"` 与蓝色 `"GO TO SETTINGS"` 按钮；
     * 在本地实测的 2023–2024 年多款变体（`com.grand.snail` `c0e391e2`、`com.grand.thinpad` `c565f4b9`、`com.bafraawva.tosljjouv` `fb61404d` 及 `3779e67d`）中，该套路进一步标准化为「品牌图标 + 4 步横线清单 + `GO TO SETTINGS`」模板（仅动态替换品牌名为 `Commerzbank Sicherheitsupdate`、`Commerzbank Banking Update`、`Chrome` 或 `Play Store`）。其中 `com.grand.snail` 通过透明 `RootMainActivity` 拉起 `PermissionsActivity` 弹出 `InstructionDialog`，不仅空实现 `onBackPressed` 彻底屏蔽返回键，还在 `OnCancelListener` 中一旦被外部取消就立刻自重拉弹窗。
  2. **MIUI / 三星差异化悬浮弹窗与 120 秒闹钟常驻催权**：在 `com.grand.snail` 中，针对小米手机首启额外弹出 `XiaomiEnableBackgroundActivityDialog` 诱导允许后台弹出界面，针对三星弹出 `SamsungShowTopDialog` 诱导开启「出现在顶部」；点击 `GO TO SETTINGS` 后挂起常驻通知栏横幅施压（`"Please enable Portal service under Accessibility settings"` / `"In order for the latest version of ..."`），并注册每 120 秒唤醒一次 `MainReceiver` 的 `AlarmManager` 定时复检。
  3. **显式教唆关闭 Google Play Protect 与冒名 Google 设备管理器**：获授无障碍后，`checkAllPermissions` 顺次收割悬浮窗、`MediaProjection` 录屏、通知监听、默认短信、电池白名单与设备管理器（`HelperAdmin$MyHomeReceiver` 将其名称与描述伪造为 `"Google - do not disable this app"`），并通过 `requestPlayProtect` 直接要求用户关闭设备扫描（`Scan device`）以完成「安全更新」。
* **真实诱骗原话 / 界面文案**：

> **【Cyble 报告 `Document Manager` 二阶段无障碍教学页原话】**
> * `"Activate accessibility services for the correct application work:"`（启用无障碍服务以使应用正常运行：）
> * `"Step 1. - Go to Settings"`（第 1 步 - 前往设置）
> * `"Step 2. - Open "Downloaded Services" menu"`（第 2 步 - 打开「已下载的服务」菜单）
> * `"Step 3. - Activate services for the Document Manager"`（第 3 步 - 启用 Document Manager 服务）
> * `"Enjoy your new opportunities"`（享受全新功能体验）
> * `"GO TO SETTINGS"`（前往设置）
>
> **【本地实样四步通用无障碍教学与拆盾话术原话（`c0e391e2` / `c565f4b9` / `fb61404d` / `3779e67d`）】**
> * `"In order for the latest version of Commerzbank Sicherheitsupdate to work, you will need to enable accessibility. Please follow the steps below:"`（以及将品牌分别替换为 `Commerzbank Banking Update`、`Chrome`、`Play Store` 的同模板文本）
> * `"Step 1 - Go to "Settings""` / `"Step 2 - Open "Accessibility""` / `"Step 3 - Open "Installed Services""` / `"Step 4 - Turn "Commerzbank Sicherheitsupdate" on"`（第 1–4 步：设置 → 无障碍 → 已安装的服务 → 开启对应伪装服务）
> * `"Step 2 - Allow to display pop-up windows from background mode"`（小米后台弹窗诱导）
> * `"Give permission to 'Appear on top'"`（三星悬浮顶层诱导）
> * `"To install Security update you must disable 'Scan device' option!"`（直译：要安装安全更新，您必须禁用「扫描设备」选项！——教唆关闭 Play Protect）
> * `"Enable control over your battery usage. Press 'Activate' button in the next window"`（直译：启用电池用量控制。请在下一窗口点击「激活」按钮）
> * `"Please enable Portal service under Accessibility settings"` / `"Check in 'Downloaded Services' list: Commerzbank Sicherheitsupdate"`（常驻通知与提示文案）
> * `"Google - do not disable this app"`（`HelperAdmin$MyHomeReceiver` 假冒 Google 的设备管理器文案）

![阶段 3 实景（本机实拍）：Hydra 实样 fb61404d 伪装 Play Store 弹出四步无障碍引导界面](../../../../assets/samples/android/fb61404d33ac_emu_step1.png)

![阶段 3 实景（本机实拍）：Hydra 实样 c0e391e2 伪装德国商业银行 Commerzbank Sicherheitsupdate 完整无障碍诱导与系统授权 UTG 流转](../../../../assets/samples/android/c0e391e254b7_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Hydra 实样 c0e391e2 伪装 Commerzbank Sicherheitsupdate 四步教学单帧](../../../../assets/samples/android/c0e391e254b7_raw_frame.png)

![阶段 3 实景（本机实拍）：Hydra 实样 c565f4b9 伪装 Chrome 完整无障碍诱导与系统授权 UTG 流转](../../../../assets/samples/android/c565f4b9b3c6_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Hydra 实样 c565f4b9 伪装 Chrome 四步教学单帧](../../../../assets/samples/android/c565f4b9b3c6_raw_frame.png)

![阶段 3 实景（本机实拍）：Hydra 实样 3779e67d 伪装 Commerzbank Banking Update 四步教学界面与顶部常驻通知施压](../../../../assets/samples/android/3779e67d696b_emu_step1.png)

![阶段 3 实景（本机实拍）：Hydra 实样 3779e67d 顶部通知横幅叠压 Commerzbank Banking Update 引导画面](../../../../assets/samples/android/3779e67d696b_emu_step2.png)

#### 阶段 4：Tor 隐蔽回连、防卸载锁死与金融/加密应用覆盖窃密

* **行为序列与强迫交互**：
  1. **自定义加壳释放 DEX 与 Tor 洋葱路由寻址**：二阶段包 `doc_hy_0806_obf_3.apk` 在运行期动态释放 DEX 文件 `rfrNI.json`，并主动发起 **Tor 连接**访问 `.onion` 代理接口（`/api/mirrors`）以获取活跃 C2 地址列表，同时向后台面板上报设备 ID、设备名称、安装日期与在线状态。
  2. **利用无障碍与设备管理器阻止卸载**：一旦检测到用户尝试进入应用管理或卸载界面，木马即利用已获得的无障碍点击/返回权限及 `DeviceAdmin` 权限阻止卸载。
  3. **金融覆盖层、Cookie 与加密钱包洗劫**：持续监控目标银行及加密货币应用启动，弹出钓鱼覆盖层注入加密钱包应用与网银登录页，配合无障碍读屏、短信与通知拦截窃取通讯录、短信内容、浏览器/应用 Cookie、OTP 验证码以及设备锁屏 PIN，完成账户接管与资金转移。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段覆盖层逐字话术（各银行与钱包覆盖层由 C2 动态下发）。

---

### 真实样本静态逆向与代码对抗特征

1. **Cyble 披露载体的两阶段释放与 Tor 通信特征**：
   * 第一阶段下载器 `com.anatolijserba.docscanner` 仅申明 6 项权限，关键仅利用 `REQUEST_INSTALL_PACKAGES` 访问 `hxxps://trackerpdfconnect[.]com/get_random_file` 随机拉取二阶段载荷；
   * 二阶段载荷 `doc_hy_0806_obf_3.apk` 使用自定义加壳并在运行期释放 `rfrNI.json` DEX 载荷，通过 Tor 代理访问 `newdb5ge5dz5schqawxsxuomspxsyb5xqk65v4j2fdeynds4vsgstrad[.]onion/api/mirrors` 动态获取 C2 镜像地址。

2. **本地已落盘实样静态与动态对抗特征**：
   * **`com.grand.snail`（`c0e391e2`，2023，`1,074,122` 字节，未加壳 1 DEX `2,319,820` 字节）**：
     * 清单声明 34 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS` 等）；桌面对外伪装 `Commerzbank Sicherheitsupdate` 并隐藏第二别名 `Settings`；无障碍服务 `com.grand.snail.bot.components.injects.system.InjAccessibilityService` 刻意留空 `label` 与 `description`。
     * `PermissionsActivity` / `InstructionDialog` 空实现 `onBackPressed` 并通过 `OnCancelListener` 自动重拉弹窗；针对小米（`XiaomiEnableBackgroundActivityDialog`）和三星（`SamsungShowTopDialog`）提供独立引导分支；`AlarmManager` 每 120 秒唤醒 `MainReceiver` 复查；`HelperAdmin$MyHomeReceiver` 伪装为 `"Google - do not disable this app"`。
   * **`com.grand.thinpad`（`c565f4b9`，2024-03-11，`1,123,311` 字节）**：
     * 与 `com.grand.snail` 血缘直接同源，设备管理器类名仍保留 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver`；桌面伪装为 `Chrome`（含 5 个 Launcher 入口及备用名 `Settings`），证书主题为 `CN=Zhengfa Dang, OU=Zhengfa, L=Beijing, ST=Beijing, C=CN`；在采用加密外壳对抗分析的同时，`resources.arsc` 仍明文保留 `enablePlayProtect_message` 等 26 条英文四步引导与拆盾文本。
   * **`com.bafraawva.tosljjouv`（`fb61404d`，2024，`4,488,031` 字节）**：
     * 实机动态运行明确弹出仿冒 `Play Store` 的四步无障碍引导页面；在静态二进制层面，该样本首条目采用非标准 ZIP 压缩方法 `0x8646` 导致标准解压器（如 Python `zipfile`）报 `"That compression method is not supported"`，以此阻碍批量静态解包与 Manifest 提取（包含 `META-INF/ANDROID.RSA` 签名）。
   * **`Hydra`（`3779e67d`，`Commerzbank Banking Update`）**：
     * 实机运行同样复用标准四步无障碍引导界面并配合顶部常驻通知横幅持续施压提示授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble: Hydra Android Malware Distributed via Play Store](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store)
* **真实下载样本**：
  * `Hydra`（`com.grand.snail` / `Commerzbank Sicherheitsupdate`）：SHA-256 `c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c0e391e254b74359.apk`
  * `Hydra`（`com.grand.thinpad` / `Chrome`）：SHA-256 `c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_c565f4b9b3c6_c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c565f4b9b3c6bb09.apk`
  * `Hydra`（`com.bafraawva.tosljjouv` / `Play Store`）：SHA-256 `fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_fb61404d33ac_fb61404d33ac0737ff718c80082abdbf5bd9883ac5683c9f50dd71728d1805e3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_fb61404d33ac0737.apk`
  * `Hydra`（`Commerzbank Banking Update`）：SHA-256 `3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra-Commerzbank-TripleCrown-AP_3779e67d696b_3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra-Commerzbank-TripleCrown-AP_3779e67d696ba3ef.apk`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马.md`）：`d5ac8e081298e3b14b41f2134dae68535bcf740841e75f91754d3d0c0814ed42`、`e05dac61b4b27e90d3f4c832a76fa52e9065e894b8b8cad8e66a2d33869b2bb6`
* [ThreatFabric: Mobile Threat Landscape Update — Hydra Modular Banker](https://www.threatfabric.com/blogs/h1-2022-mobile-threat-landscape)
* 本地真实样本总库归档（SHA-256 `c7300e6de3d9c6f1ad622a1e884f00d43340c381fb87c87514ef3ca2156fdf5b`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_c7300e6de3d9c6f1ad622a1e884f00d43340c381fb87c87514ef3ca2156fdf5b.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS
