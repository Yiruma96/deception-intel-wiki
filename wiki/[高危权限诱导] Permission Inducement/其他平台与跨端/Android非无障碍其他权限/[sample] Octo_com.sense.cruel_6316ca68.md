# [sample] Octo / Coper（com.sense.cruel / 6316ca68）复用小米安全中心权限与 157 KB 伪 JSON 密文工厂变体逆向剖析

* **攻击类型**：高危权限诱导 · 黑产构建工厂量产的仿冒浏览器 APK，诱导授予通话/短信权限、国产 OEM（小米）安全中心特权及设备管理器（Device Admin）权限
* **活跃时间与地区**：2025-02-08 捕获（与同工厂姐妹样本 `com.palm.grab / 09dcc7dc` 仅隔 18 天）· 面向全球流通的 Android 设备及小米/红米（MIUI / HyperOS）用户
* **涉事软件与样本**：伪装应用名 `Chrome` ｜ 恶意家族 `Octo / Coper`（关联事件：`[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md`） ｜ 包名 `com.sense.cruel` ｜ 版本 `9.1 (9)`（`targetSdk=28`） ｜ 签名证书 AOSP 公开测试密钥 `META-INF/TESTKEY.RSA`（`android@android.com`） ｜ 核心组件模板 `com.taxi.p045l`（启动）、`com.taxi.p024l`（无障碍）、`com.taxi.p078p`（设备管理器）、`com.taxi.p092o`（通知监听） ｜ 原生加载库 `libvixt.so`（`arm64-v8a` / `armeabi-v7a` / `x86_64` / `x86` 四架构） ｜ 加密载荷 `assets/JRY.json`（156,934 字节高熵密文） ｜ 噪声资产 `assets/astmediationmanager.js`、`apn_omsdk.js`、`native-bridge.js` 等 12 份 AppNexus / Juspay（`Hyper OS`）/ GTM / Grindr 配置 ｜ 小米专属权限 `com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`com.xiaomi.permission.ACCESS_SECURE_ELEMENT`、`com.xiaomi.permission.AUTH_SERVICE`（共 33 项权限） ｜ 本样本 SHA-256 `6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_Coper_6316ca685bcf_6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_Coper_6316ca685bcf327e.apk`（同工厂姐妹样本 `09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490` 归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_09dcc7dcdb4827bc.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 投递与 `libvixt.so` 解密 `assets/JRY.json`

* **行为序列与强迫交互**：
  1. 攻击者使用自动化构建工厂将包名随机生成为 `com.sense.cruel`、应用显示名固定为 `Chrome`（版本号 `9.1 (9)`，包体积 `2.28 MB`），轮换为 AOSP 测试密钥签名并塞入 12 份广告与支付 SDK 噪声资源以规避查杀。
  2. 启动入口 `com.taxi.p045l` 加载四架构 `libvixt.so`，解密伪装为随机 3 字母 JSON 文件的 `assets/JRY.json`（`156,934` 字节高熵密文）释放远控载荷。
  3. 样本运行即在系统桌面弹出运行时权限弹窗，以 `Chrome` 名义索要拨打与管理电话权限。
* **真实诱骗原话 / 界面文案**：

> **【仿冒身份与首次运行时权限弹窗文案】**
> * `"Chrome"`（中文直译：谷歌浏览器——应用伪装显示名）
> * `"Allow Chrome to make and manage phone calls?"`（中文直译：“允许 Chrome 拨打和管理电话吗？”——系统权限申请框，含 `Allow` 与 `Deny` 按钮）

![阶段 1 实景（本机实拍）：真机运行时实采界面，在 Android 桌面之上以 `"Chrome"` 名义弹出标准系统权限框 `"Allow Chrome to make and manage phone calls?"`（含 `Allow` 和 `Deny`）](../../../assets/samples/android/6316ca685bcf_emu_step1.png)

#### 阶段 2：小米安全中心 OEM 定向放行与权限拓展

* **行为序列与强迫交互**：
  1. 与 18 天后捕获的同工厂变体 `com.palm.grab`（`09dcc7dc`）完全一致，本样本在权限模板中完整写入 3 项小米专属权限（`ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE`），用于配合高危控制链路自动绕过 MIUI / HyperOS 的自启动与后台弹出限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文字内容。

#### 阶段 3：设备管理器防卸载锁屏与勿扰静音联锁

* **行为序列与强迫交互**：
  1. 模板结构对应 `com.taxi.p024l`、`com.taxi.p078p`（设备管理器）与 `com.taxi.p092o`（通知监听）三件套，共配置完全一致的 `33` 项权限，诱导激活设备管理器防卸载与远程锁屏策略。
  2. 结合 `ACCESS_NOTIFICATION_POLICY` 与 `MODIFY_AUDIO_SETTINGS` 将手机调至静音/勿扰状态，屏蔽银行短信、验证码及通话提示。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统激活设备管理器标准确认页参照文案】**
> * `"Activate device admin app?"`（中文直译：“激活设备管理应用吗？”）
> * `"Activating this admin app will allow the app ... to perform the following operations: Erase all data / Change the screen lock / Set password rules / Monitor screen unlock attempts / Lock the screen / Set screen lock password expiration / Set storage encryption / Disable cameras"`（中文直译：“激活此管理应用将允许该应用执行以下操作：清除所有数据 / 更改屏幕锁定 / 设置密码规则 / 监控屏幕解锁尝试 / 锁定屏幕 / 设置锁屏密码有效期 / 设置存储加密 / 停用相机”）

![阶段 3 参照实景（Android 系统设备管理器确认机制参照图）：同机制 8 步 UTG 参照轨迹（采集自对比样本 `media player / SpyMax`），展示运行时权限之后系统弹出 `"Activate device admin app?"` 确认页以获取擦除数据与锁屏密码控制权限的交互界面](../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：黑屏抢焦（`REORDER_TASKS`）与远控窃密

* **行为序列与强迫交互**：
  1. 解密后的核心载荷结合 `REORDER_TASKS` 后台任务重排与 WebView JS 桥接资产，实现远程点击控制与凭据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段覆盖层页面的具体文字内容。

---

### 真实样本静态逆向与代码对抗特征

* **黑产构建工厂（Builder Factory）同源对照证据**：
  * 将本样本 `6316ca68`（`2025-02-08`）与同源姐妹样本 `09dcc7dc`（`2025-02-26`，`com.palm.grab`）对照，可见高度标准化的自动换壳模板：
    1. **固定版本与组件编号后缀**：均使用版本号 `9.1 (9)`，包前缀虽从 `com.taxi.*` 变为 `com.mimic.*`，但后缀 `p024l`（无障碍）、`p078p`（设备管理）、`p092o`（通知监听）、`p045l`（启动入口）完全一致。
    2. **固定原生库与随机 3 字母伪 JSON 载荷**：均内嵌 `arm64-v8a`、`armeabi-v7a`、`x86_64`、`x86` 四架构 **`libvixt.so`**，并将约 `157 KB` 核心密文分别伪装为 `assets/JRY.json`（`156,934` 字节）与 `assets/xBI.json`（`156,961` 字节）。
    3. **签名与噪声资产批量轮换**：本样本使用 AOSP 公开测试密钥（`META-INF/TESTKEY.RSA`，`android@android.com`），而姐妹样本轮换为 `Android Debug` 密钥（`META-INF/ANDROIDD.RSA`）；良性噪声资产由本样本的 12 份 AppNexus / Juspay（`Hyper OS`）/ GTM / Grindr 配置（含 `astmediationmanager.js`、`apn_omsdk.js`、`native-bridge.js`）轮换为 MathJax 葡语脚本与 Amazon URL。
    4. **固定 33 项权限模板**：均完整声明 `com.xiaomi.permission.ACCESS_SECURITY_CENTER`、`ACCESS_SECURE_ELEMENT`、`AUTH_SERVICE` 三项小米安全中心权限。
* **静态解析边界**：
  * 样本仅含 `1` 个 `classes.dex`（APK 共 60 个 ZIP 条目）；部分内嵌 JS 资产（如 `assets/astmediationmanager.js`）存在密码加密保护导致静态资源提取中断，且可见资产以 WebView JS 桥接与广告 SDK 为主，核心窃密逻辑需在脱壳后运行期确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 捕获样本本地独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控](../../Android/03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E6%9D%A1%E6%88%96%E9%80%9A%E7%9F%A5%E5%BC%95%E5%AF%BC/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E5%80%9F%E4%BB%BF%E5%86%92Chrome%E4%B8%8ENordVPN%E5%8F%A0%E5%8A%A0Zombinder%E8%AF%B1%E8%A3%85plugin%E6%8F%92%E4%BB%B6%E9%BB%91%E5%B1%8F%E8%BF%9C%E6%8E%A7.md)）
* **真实下载样本**：
  * 主样本完整 SHA-256：`6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b`
  * 主样本总库路径（加密归档包，密码 `infected`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_Coper_6316ca685bcf_6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.zip`
  * 主样本总库路径（解包 APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_Coper_6316ca685bcf327e.apk`
  * 主样本原落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6316ca685bcf327e\6316ca685bcf327e12bd0494395315c2a30d12c3031ba0cabe6f75bdb1a4ac0b.apk`
  * 关联同工厂对照样本（`09dcc7dc`）SHA-256：`09dcc7dcdb4827bcb6e8750016a8faabdc956902d55451e208d777064f634490`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_09dcc7dcdb4827bc.apk`）
