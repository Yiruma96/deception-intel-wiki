# [sample] Octo（com.palm.grab / 09dcc7dc）伪装 Chrome 申请小米安全中心特权与伪 JSON 加密载荷逆向剖析

* **攻击类型**：高危权限诱导 · 仿冒浏览器诱导授予通话/短信等高敏权限、国产 OEM（小米）安全中心特权、设备管理器（Device Admin）与后台持久化权限
* **活跃时间与地区**：2025-02-26 16:26:15 于 MalwareBazaar 首次捕获 · 重点针对欧洲及全球流通的小米/红米（MIUI / HyperOS）Android 设备，同时混入葡语 MathJax 脚本与亚马逊购物链接
* **涉事软件与样本**：伪装应用名 `Chrome` ｜ 恶意家族 `Octo`（关联事件：`[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md`） ｜ 包名 `com.palm.grab` ｜ 版本 `9.1 (9)`（`minSdk=26` / `targetSdk=28`） ｜ 签名证书 `CN=Android Debug, OU=Android, O=Unknown, C=US`（SHA-256 前缀 `FA:C6:17:45:DC:09:03:78...`，`META-INF/ANDROIDD.RSA` 公开调试密钥） ｜ 核心组件 `com.mimic.p045l`（启动入口）、`com.mimic.p024l`（无障碍服务声明 `@7F050001`）、`com.mimic.p078p`（设备管理器 `@7F050000`）、`com.mimic.p092o`（通知监听） ｜ 原生加载库 `libvixt.so`（`arm64-v8a` / `armeabi-v7a` / `x86_64` / `x86` 四架构） ｜ 加密载荷 `assets/xBI.json`（156,961 字节高熵密文） ｜ 噪声资产 `assets/MathMenu.js`、`assets/HelpDialog.js` 及 `com.amazon.mobile.shopping.web` URL ｜ 小米专属权限 `com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`com.xiaomi.permission.ACCESS_SECURE_ELEMENT`、`com.xiaomi.permission.AUTH_SERVICE` ｜ 其他声明权限（共 33 项）含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`USES_POLICY_FORCE_LOCK`、`USE_FINGERPRINT`、`ACCESS_NOTIFICATION_POLICY`、`REORDER_TASKS`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`INSTALL_SHORTCUT` ｜ SHA-256 `09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_09dcc7dcdb48_09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_09dcc7dcdb4827bc.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 浏览器安装与 `libvixt.so` 伪 JSON 内存解密

* **行为序列与强迫交互**：
  1. 样本将应用图标与显示名伪装为 `Chrome`（`res/values` 唯一保留字符串 `a = "Chrome"`，包名实为 `com.palm.grab`，APK 总大小 `1,716,166` 字节），诱导受害者作为浏览器或更新包侧载安装。
  2. 冷启动时，入口组件 `com.mimic.p045l` 加载四架构原生库 `libvixt.so`，解密伪装为前端配置文件的高熵二进制载荷 `assets/xBI.json`（`156,961` 字节），避开对明文 DEX 的静态识别。
  3. 样本启动后立即在桌面或前台弹出运行时权限申请框，以 `Chrome` 名义索要拨打与管理通话权限（`Allow Chrome to make and manage phone calls?`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒身份与首次运行时权限弹窗文案】**
> * `"Chrome"`（中文直译：谷歌浏览器——应用伪装显示名）
> * `"Allow Chrome to make and manage phone calls?"`（中文直译：“允许 Chrome 拨打和管理电话吗？”——系统权限申请框，含 `Allow` 与 `Deny` 选项）

![阶段 1 实景（本机实拍）：真机运行时实采界面，在系统桌面之上以 `"Chrome"` 名义直接弹出权限框 `"Allow Chrome to make and manage phone calls?"`（含 `Allow` 与 `Deny` 按钮）](../../../../assets/samples/android/09dcc7dcdb48_emu_step1.png)

#### 阶段 2：诱导放行无障碍与突破小米安全中心 OEM 后台限制

* **行为序列与强迫交互**：
  1. 在标准 Android 运行时权限之后，样本通过无障碍组件 `com.mimic.p024l` 结合显式声明的三项小米 MIUI / HyperOS 专属权限（`com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE`），针对国产 OEM 设备的后台弹出界面、自启动与省电拦截进行定向突破。
  2. 以 `Chrome` 名义引导用户在无障碍或安全中心界面放行后台常驻与自启动白名单，随后利用无障碍权限自动操作安全中心开关。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文字内容。

#### 阶段 3：设备管理器防卸载锁屏与通知监听三权联锁

* **行为序列与强迫交互**：
  1. 样本在设计上通过组件 `com.mimic.p078p` 引导激活系统设备管理器（`DeviceAdminReceiver`），获取防卸载与远程强制锁屏策略（`USES_POLICY_FORCE_LOCK`），并辅以 `REQUEST_DELETE_PACKAGES` 等控制权限。
  2. 同步依托 `com.mimic.p092o`（`NotificationListenerService`）实时截获短信、银行推送与 2FA 验证码，并调用 `ACCESS_NOTIFICATION_POLICY`（勿扰模式控制）与 `MODIFY_AUDIO_SETTINGS` 将手机强制静音，屏蔽来电与通知提示音以降低受害者警觉。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统激活设备管理器标准确认页参照文案】**
> * `"Activate device admin app?"`（中文直译：“激活设备管理应用吗？”）
> * `"Activating this admin app will allow the app ... to perform the following operations: Erase all data / Change the screen lock / Set password rules / Monitor screen unlock attempts / Lock the screen / Set screen lock password expiration / Set storage encryption / Disable cameras"`（中文直译：“激活此管理应用将允许该应用执行以下操作：清除所有数据 / 更改屏幕锁定 / 设置密码规则 / 监控屏幕解锁尝试 / 锁定屏幕 / 设置锁屏密码有效期 / 设置存储加密 / 停用相机”）

![阶段 3 参照实景（Android 系统设备管理器确认机制参照图）：同机制 8 步 UTG 参照轨迹（采集自对比样本 `media player / SpyMax`），展示在运行时权限后弹出 Android 系统 `"Activate device admin app?"` 页面索要擦除数据、更改锁屏与监控解锁等防卸载权限的完整系统交互页](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：静音黑屏 VNC 接管与 WebView 凭证窃密

* **行为序列与强迫交互**：
  1. 解密后的 Octo 远控载荷结合 `REORDER_TASKS`（后台任务重排）与低亮度/黑屏遮罩，在受害者误以为设备处于待机或更新状态时实时回传屏幕并下发远程点击手势。
  2. 利用 `webview_js_interface` 投递银行或金融应用覆盖层并注入窃密脚本，同时通过通知监听与短信权限截获交易验证码完成盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段覆盖层网页的具体文字内容。

---

### 真实样本静态逆向与代码对抗特征

* **基础二进制与签名锚点**：
  * APK 大小 `1,716,166` 字节，`minSdk=26`、`targetSdk=28`，版本号 `9.1 (9)`，内含 `1` 个 `classes.dex`。
  * 签名使用公开的 Android Debug 调试证书：`CN=Android Debug, OU=Android, O=Unknown, C=US`（SHA-256 前缀 `FA:C6:17:45:DC:09:03:78...`，有效期 `2013–2052`，签名块文件 `META-INF/ANDROIDD.RSA`）。
* **伪 JSON 密文与开源库噪声混杂**：
  * 原生层内置 `arm64-v8a`、`armeabi-v7a`、`x86_64`、`x86` 四架构 `libvixt.so`。
  * 核心载荷伪装为普通前端配置文件 `assets/xBI.json`（`156,961` 字节高熵二进制密文），规避单纯针对 `res/raw/` 无后缀二进制块的检测。
  * 包内刻意混入开源 MathJax 葡语脚本（`assets/MathMenu.js`、`assets/HelpDialog.js`）及 20 余条亚马逊购物 URL（`com.amazon.mobile.shopping.web`）干扰静态特征统计；且实测解包时部分资产（如 `MathMenu.js`、`HelpDialog.js`）存在加密/口令保护导致纯静态解析中断。
* **组件模板与 OEM 专属权限**：
  * 启动入口 `com.mimic.p045l`，与无障碍组件 `com.mimic.p024l`（`@7F050001`）、设备管理器 `com.mimic.p078p`（`@7F050000`）、通知监听 `com.mimic.p092o` 构成统一前缀的模块化模板。
  * 显式声明 3 项小米专属权限：`com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`com.xiaomi.permission.ACCESS_SECURE_ELEMENT`、`com.xiaomi.permission.AUTH_SERVICE`，共声明 `33` 项权限（明文 DEX 仅直接暴露 `webview_js_interface` 等有限特征，完整行为链路依赖动态脱壳还原）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 捕获样本本地独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E6%9D%A1%E6%88%96%E9%80%9A%E7%9F%A5%E5%BC%95%E5%AF%BC/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E5%80%9F%E4%BB%BF%E5%86%92Chrome%E4%B8%8ENordVPN%E5%8F%A0%E5%8A%A0Zombinder%E8%AF%B1%E8%A3%85plugin%E6%8F%92%E4%BB%B6%E9%BB%91%E5%B1%8F%E8%BF%9C%E6%8E%A7.md)）
* **真实下载样本**：
  * 完整 SHA-256：`09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490`
  * 样本总库路径（加密归档包，密码 `infected`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_09dcc7dcdb48_09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.zip`
  * 样本总库路径（解包 APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_09dcc7dcdb4827bc.apk`
  * 本地原落盘样本：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\09dcc7dcdb4827bc\09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490.apk`
