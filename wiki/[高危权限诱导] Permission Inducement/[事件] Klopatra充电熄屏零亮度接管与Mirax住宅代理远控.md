# [事件] Klopatra 充电熄屏零亮度接管与 Mirax、Albiriox 远控木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 欧洲（西班牙、意大利等）及全球（Android）
* **涉事软件与样本**：Klopatra（40+ 快速迭代私有构建版，商业级加壳混淆）、Mirax MaaS（RAT + 动态 HTML 覆盖层 + SOCKS5/Yamux 住宅代理）、Albiriox MaaS（金融与加密钱包 ODF 远控）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Meta 社交平台恶意广告（Mirax 单波触达超 20 万账号）、仿冒 Google Play 下载页或钓鱼链接诱导用户侧载伪装工具/金融类 APK。 | — |
| **2. 诱导进入/下载** | 采用商业级加固壳与分阶段释放器规避静态查杀，安装后引导用户授予无障碍服务权限。 | — |
| **3. 端内强迫交互** | 持续诱导开启无障碍服务以自授其余敏感权限；前期潜伏阶段静默运行全局键盘记录器，专门捕获并向 C2 面板（如 Klopatra 的 `bot_notu` 字段与 Mirax 的 Keyguard 采集模块）回传受害者锁屏 PIN 码长度、九宫格图案结构及网银密码。 | **【潜伏期无感侧录】**<br>获权后不立即触发异常转账，先静默记录用户日常解锁 PIN 与银行登录凭据。 |
| **4. 盗刷/收割** | • **Klopatra 充电休眠零亮度接管**：木马轮询 `BatteryManager`（检测正在充电）与 `PowerManager.isInteractive()`（确认屏幕熄灭、受害者熟睡），条件满足后下发 `action_blackscreen` 将屏幕亮度设为 `0.0f` 并叠加纯黑图层（`R.drawable.blsc`），再用已窃 PIN 执行 `unlock_pin` 解锁手机，在貌似关机的状态下自动操作银行转账；<br>• **Mirax 住宅代理寄生**：除动态 HTML 覆盖层盗刷外，通过 SOCKS5 + Yamux 将受害者手机变为攻击者的真实住宅 IP 代理跳板以绕过银行异地登录风控。 | — |

### 汇聚信源与样本
* [Cleafy Labs: Klopatra — Exposing a New Android Banking Trojan Operation (2025-09-30)](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
* [Cleafy Labs: Mirax — A New Android RAT Turning Infected Devices into Potential Residential Proxy Nodes (2026-10-04)](https://www.cleafy.com/cleafy-labs/mirax-a-new-android-rat-turning-infected-devices-into-potential-residential-proxy-nodes)
* [Cleafy Labs: Albiriox Exposed — A New RAT Mobile Malware Targeting Global Finance and Crypto Wallets (2025-11-27)](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
