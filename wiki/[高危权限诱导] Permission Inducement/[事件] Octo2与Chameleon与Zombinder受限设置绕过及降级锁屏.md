# [事件] Octo2、Chameleon 与 Zombinder 受限设置绕过及降级锁屏

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 欧洲及全球（Android）
* **涉事软件与样本**：Octo2（`83eea636c3f04ff1b46963680eb4bac7177e77bbc40b0d3426f5cf66a0c647ae`、`6cd0fbfb088a95b239e42d139e27354abeb08c6788b6083962943522a870cb98`、`117aa133d19ea84a4de87128f16384ae0477f3ee9dd3e43037e102d7039c79d9`）、Chameleon（伪装企业 CRM / Chrome）、Zombinder 捆绑器

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过伪造浏览器更新页、恶意广告或企业办公工具推广页分发经 Zombinder 捆绑的 APK（如仿冒 Google Chrome、企业 CRM 或清理工具）。 | **【伪装系统或应用更新 / 办公工具】**<br>诱导用户下载所谓新版浏览器或企业 CRM 客户端。 |
| **2. 诱导进入/下载** | 侧载安装壳 App 后，利用 Session-based Installer 等投递器机制释放二阶段恶意载荷，试图绕过 Android 13+「受限设置（Restricted Settings）」对侧载应用无障碍开关的默认锁定。 | **【伪装插件或组件更新】**<br>以「安装必要更新组件」为由诱导点击确认安装二阶段 APK。 |
| **3. 端内强迫交互** | • **受限设置分步引导**：若触发 Android 13+ 受限设置拦截，Chameleon 等样本在应用内弹出 HTML 图文教程页，手把手引导用户跳转「应用信息 → 右上角三点 → 允许受限设置」再返回开启无障碍服务；<br>• **强迫阻断循环**：冷启动持续弹出无障碍授权引导，拒权后反复拉起系统设置页。 | **【系统权限解锁教学 / 功能阻断】**<br>以「需开启无障碍服务以完成配置/保护设备安全」为由反复引导用户手动解锁受限设置并授权。 |
| **4. 盗刷/收割** | • **降级锁屏窃取 PIN**：Chameleon 借助无障碍权限主动拦截并禁用指纹/人脸生物识别，迫使受害者回退使用 PIN 码解锁手机，同时静默记录明文 PIN；<br>• **黑屏远控与覆盖层**：Octo2 通过增强型 DGA 与屏幕流控制（VNC/黑屏遮罩）在设备端静默操作网银 App 完成盗刷。 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Chameleon` / `com.stub` | `b8ea74902684dcce...` | 高危权限: `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Chameleon_com.stub_b8ea7490.md) |
| `Chameleon` / `com.top.omit` | `153410238d01773e...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS` | [查看完整逆向](./samples/%5Bsample%5D%20Chameleon_com.top.omit_15341023.md) |

### 汇聚信源与样本
* [ThreatFabric: Octo2 — European Banks Already Under Attack by New Malware Variant (2024)](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)
* [ThreatFabric: Chameleon Is Now Targeting Employees Masquerading as CRM App (2024)](https://www.threatfabric.com/blogs/chameleon-is-now-targeting-employees-masquerading-as-crm-app)
- [`[sample] Octo_com.standhave03_144cb58b.md`](./samples/%5Bsample%5D%20Octo_com.standhave03_144cb58b.md) — 原生壳解密 + 真机 UTG 实测（7.3 KB 极简 DEX + `libdkbfWjqXt.so` 解密熵 8.0 `res/raw/pdledcnq` + 电池优化拒权双连逼宫 + **零文本密度引导页 `p069f` OCR 盲区** + `RELAUNCHED_LURE_DIALOG` 死循环）
- [Octo (`com.broughtbluea` / `5ad51d42`) — 伪装土耳其电商Trendyol+原生壳解密460KB全熵DEX与拒权循环重弹引导实测逆向](samples/[sample]%20Octo_Trendyol_com.broughtbluea_5ad51d42.md)
- [[[sample] Octo_InstallApp_d079d95e]] — 2025-01-25 捕获的 Octo 样本（8.13 MB，SDK 33，`Install-app`），借 22 份国产美颜滤镜 SDK 配置文件（`vip_huanfu.json` 等）做良性资产膨胀伪装，以安全防护话术 `Enable this service to protect your device.` 诱开无障碍并经 `InMemoryDexClassLoader` 动态加载远控载荷。
- [[[sample] Octo_ChromeLibRmzh_20124748]] — 真机 UTG 实测 Octo 样本（`com.freeroad11`），以 `Chrome` 同名注册无障碍并套用泛化安全语 `'Enable this service to protect your device'`，全部引导与银行控屏逻辑均封存于由 `libRmzh.so` 运行期解密的 450 KB 高熵二阶段载荷中。
- [[[sample] Octo_ChromeAESProtect_5f3ccbc1]] — 真机 UTG 实测 Octo 样本（`com.earlysince27`），桌面与无障碍同名伪装 `Chrome` 并以“保护设备”泛化话术申请全屏读窗与控件 ID 权限，含空白标签 Activity（`p040j`）及 AES 加密二阶段 DEX 隐藏真实控屏流程。
- [[[sample] Octo_ChromeTransparentJump_846a04a5]] — 真机 UTG 实测 Octo 池 01 收官样本（`com.riverfront8`），桌面与无障碍同名伪装 `Chrome`，仅以“保护您的设备”一句空话索取全窗口读取权限，启动入口采用透明不留痕跳板并由运行期解密载荷接管诱导流程。
- [[[sample] Octo_ChromeServisileriNative_ca3da13d]] — 2024 年 Pool-02 实测 Octo 样本（`com.atlotzowj`，`Google Chrome`），经 Native 壳解密二阶段 DEX 并混淆全部类名为两字符短名，与 2025 Coper `fd1b4b38` 共享完全相同的土耳其语拼错描述 `Servisileri`。
