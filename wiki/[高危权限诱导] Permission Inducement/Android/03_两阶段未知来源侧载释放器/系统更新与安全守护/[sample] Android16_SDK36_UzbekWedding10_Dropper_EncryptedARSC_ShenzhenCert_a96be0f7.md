# [sample] Android 16（SDK 36）乌兹别克婚礼照 `Tօ ’ ʏdan arxivi(10).jpeg` 一阶段投放器实样（`run.our.world` / `a96be0f7`）

* **攻击类型**：高危权限诱导 · Android 同形字假相册文件名伪装、两阶段零无障碍会话投放器（Stage-1 Dropper）与图标隐身换标
* **活跃时间与地区**：2026-12-06（MalwareBazaar 实时捕获 `Toydan_arxivi_10_EVANGELION_Dropper_a96be0f707bc.apk`）· 面向乌兹别克语地区用户（适配 Android 16）· 样本大小 `1,508,092` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`Tօ ’ ʏdan arxivi(10).jpeg`（乌兹别克语“婚礼相册”文件名伪装，采用亚美尼亚字母 `օ` 与小型大写字母 `ʏ` 同形字混排，包名 `run.our.world`，`targetSdk=36`，`minSdk=26`；上游逆向记录含 `hidden_app_name = Chrome` 与 `Launchers=2` 双入口配置）
  * **签名证书**：`META-INF/ONEDROID.RSA`；伪造中国企业主体 `CN=Shenzhen Qingge Technology, OU=IT, O=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`（有效期 2026–2125，SHA-256 指纹 `F3 1C 76 82 14 EB 89 28 14 B3 FF 18 05 32 78 BC FE FB F9 30 2E 6A D5 19 CC A9 C9 DE AE 1E 7D BF`）
  * **恶意家族**：`Evangelion-Dropper-Uzbek`（MalwareBazaar 标签 `apk, banker, dropper, EVANGELION, signed, stealer`；配对二阶段载荷 `9d0e8b4d`）
  * **高危组件与权限**：`AndroidManifest.xml` 实测声明 24 项权限（原始摘要曾记作 25 项），含 `REQUEST_INSTALL_PACKAGES`、`BIND_VPN_SERVICE`，无任何 `BIND_ACCESSIBILITY_SERVICE` 或无障碍服务声明（`Accessibility=0`）；DEX 命中 `package_installer_session` 与 `vpn_service_prepare`
  * **混淆与密文特征**：ARSC 更新资源键（`available_update`、`update`、`update_app_size`、`update_btn_done`）采用每次构建独立生成的 `=d2bm+jw=` 前缀密文
  * **SHA-256**：`a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_a96be0f707bc_a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Evangelion-Dropper-Uzbek_a96be0f707bcca28.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：即时通讯平台投递同形字假 `.jpeg` 婚礼相册

* **行为序列与强迫交互**：
  1. 攻击者经 Telegram 向乌兹别克语目标人群发送伪装为婚礼照片压缩包的安装包 `Tօ ’ ʏdan arxivi(10).jpeg`（实际为 APK 文件，文件名采用亚美尼亚字母 `օ` 与小型大写字母 `ʏ` 混排以规避常规字符匹配）。
  2. 样本面向 Android 16（`targetSdk=36`）编译并在清单中完全剥离无障碍服务声明（无 `BIND_ACCESSIBILITY_SERVICE`），以此绕过侧载应用触发的受限设置拦截顺利落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话原话，仅利用文件名 `Tօ ’ ʏdan arxivi(10).jpeg`（乌兹别克语“婚礼档案 (10).jpeg”）实施社工伪装。

#### 阶段 2：运行期解密更新弹窗并诱导放行「允许安装未知应用」

* **行为序列与强迫交互**：
  1. 应用启动后在运行期解密 ARSC 中以 `=d2bm+jw=` 前缀加密存储的更新弹窗文案，向受害者展示虚假应用更新提示（`available_update`、`update_app_size`、`update_btn_done`）。
  2. 当触发系统安全拦截时，引导用户前往系统 `Install unknown apps` 设置页开启 `Allow from this source` 开关，随后弹出系统确认安装框诱导点击安装。
* **真实诱骗原话 / 界面文案**：原文未披露解密后的明文更新弹窗句子（相关文本在静态资源中以 `=d2bm+jw=` 前缀密文形态存储）。

![阶段 2 实景（同机制系统界面参照）：前 4 帧展示 Android 系统拦截未知来源安装后诱导跳转「Install unknown apps」开启「Allow from this source」开关并弹出「Do you want to install this application?」确认安装页的完整流程](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：释放二阶段载荷并切换 Chrome 假图标隐身

* **行为序列与强迫交互**：
  1. 借助清单授权的 `REQUEST_INSTALL_PACKAGES` 与 `PackageInstaller$Session` 释放并安装二阶段窃密主体（`9d0e8b4d`）。
  2. 利用 `Launchers=2` 双入口与 `hidden_app_name = Chrome` 机制，在安装完成后隐藏原有婚礼照片伪装图标并切换为系统浏览器 `Chrome` 假图标以降低用户警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单 DEX 静态结构与权限边界**：
  * APK 共含 142 个条目，仅包含 1 个 `classes.dex`（`1,116,720` 字节），无 `.so` 原生库、无商用加壳特征、无硬编码 URL。
  * `AndroidManifest.xml` 实测声明 24 项权限，包含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`，无任何无障碍服务或绑定声明；DEX 文本命中中包含 `password`/`signin`/`cvv`/`webview` 等字符串字面量，但无静态可直接证实的假密码 UI 布局证据。
* **一包一密多态 ARSC 资源前缀轮换**：
  * 对比同家族配对二阶段样本（前缀 `*lue*77m_`）及同日另一乌兹别克婚礼照变种 `To'ydan arxivi (8)`（前缀 `#l88Y7*5r6#`），本样本将 `available_update`、`update`、`update_app_size`、`update_btn_done` 等核心诱骗提示改用 `=d2bm+jw=` 前缀加密存储（注：纯静态字节字段提取无法直接还原加密后明文内容）。
* **双入口换标与伪造企业自签证书**：
  * 清单设置 `Launchers=2` 配合 `hidden_app_name = Chrome` 用于桌面伪装切换；签名文件 `META-INF/ONEDROID.RSA` 伪造中国深圳企业主体 `CN=Shenzhen Qingge Technology, O=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`，证书有效期长达 99 年（2026–2125）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 MalwareBazaar 实时捕获单包实样逆向分析；关联统计事件档案见同目录 `[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md`）
* **真实下载样本**：
  * SHA-256：`a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_a96be0f707bc_a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Evangelion-Dropper-Uzbek_a96be0f707bcca28.apk`
