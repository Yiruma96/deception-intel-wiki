# [事件] FluBot / Cabassous 假快递短信侧载无障碍覆盖层与通讯录短信蠕虫

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2021–2026（2022 年 6 月 Europol 端掉主基础设施，但其“假快递短信侧载+无障碍覆盖层”范式持续被 2024–2026 年银行木马复刻）· 欧洲多国
* **涉事软件与样本**：`FluBot / Cabassous`（伪装 `DHL`、`FedEx`、`UPS`、`Correos`、`NACEX` 快递应用，复用包名 `com.tencent.mobileqq` 等）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 群发假冒国际快递包裹派送异常短信（Smishing），诱导 Android 访客侧载 APK（iOS 访客跳假 Amazon 问卷窃信用卡）。 | **【假冒 UPS/国际快递追踪短信原文】**<br>「Your package is arriving, track it here.」<br>「Please confirm your delivery details today, or your package will be returned」<br>「We weren't able to deliver your package. Click on the link to create a new delivery date」 |
| **2. 诱导进入/下载** | 根据系统语言动态本地化界面，分步强迫诱导开启 Android 无障碍服务与通知读取权限，随后阻断用户卸载及安装安全软件。 | — |
| **3. 端内强迫交互** | 通过 DGA 与 DoH DNS 隧道连回 C2，对银行与加密钱包投送假登录覆盖层窃取账密与信用卡号，并滥用通知快捷回复（Notification Direct Reply）操控消息。 | — |
| **4. 盗刷/收割** | 窃取本机全量通讯录联系人，将受害手机变为短信发信肉鸡，向通讯录亲友病毒式群发同款假快递钓鱼短信。 | — |

### 汇聚信源与样本
* [ESET Research: Android Banking Trojan FluBot Impersonates International Logistics Companies](https://www.eset.com/blog/en/home-topics/device-protection/flubot-android-logistics-scam/)
* [ThreatFabric: Partners-in-Crime — Medusa and Cabassous (FluBot) Attack Banks Side-by-Side](https://www.threatfabric.com/blogs/partners-in-crime-medusa-cabassous)
* [Europol: Takedown of SMS-Based FluBot Spyware Infecting Android Phones](https://www.europol.europa.eu/media-press/newsroom/news/takedown-of-sms-based-flubot-spyware-infecting-android-phones)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] FluBot_iQIYI_DHLSlash_a959108e]] — 真机 UTG 实测 FluBot 快递蠕虫样本，包名盗用爱奇艺国际版 `com.iqiyi.i18n` 却冒充 `DHL` 快递，在 `attachBaseContext` 借 `MultidexPacker` 静默解密载荷，并将无障碍描述写成 `'/ DHL /'` 占位符弱化系统安全提示。
