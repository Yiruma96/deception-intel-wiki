# [事件] Crocodilus 12 小时助记词重置恐吓与篡改通讯录伪造官方号码木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 土耳其、西班牙、波兰、阿根廷、巴西、美国、印尼、印度
* **涉事软件与样本**：`Crocodilus`（`Chrome` `quizzical.washbowl.calamity` `c5e3edafdfda1ca0f0554802bbe32a8b09e8cc48161ed275b8fec6d74208171f`、`IKO` `6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2`、`ETH Mining app` `fb046b7d0e385ba7ad15b766086cd48b4b099e612d8dd0a460da2385dd31e09e`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Facebook 短期领积分/奖金恶意广告、假浏览器更新或在线赌场页投放绕过 Android 13+ 受限设置的 Dropper。 | — |
| **2. 诱导进入/下载** | 诱导开启无障碍服务连回 C2 拉取银行与加密钱包覆盖层配置。 | — |
| **3. 端内强迫交互** | 针对加密钱包弹出 **12 小时倒计时资产清零恐吓弹窗**逼迫用户立刻进入设置页备份查看助记词（无障碍日志与端侧正则秒抓助记词）；同时支持 `TRU9MMRHBCRO` 指令**静默向受害者通讯录写入「Bank Support」伪造官方号码**，为后续假银行来电背书。 | **【加密钱包 12 小时重置失币恐吓原文】**<br>「Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet.」 |
| **4. 盗刷/收割** | 窃取助记词与 Google Authenticator OTP，并开启静音与黑屏遮罩远程完成资产洗劫。 | — |

### 汇聚信源与样本
* [ThreatFabric: Exposing Crocodilus — New Device Takeover Malware Targeting Android (2025-03)](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)
* [ThreatFabric: Crocodilus Mobile Malware — Evolving Fast, Going Global with Contact Injection (2025-06)](https://www.threatfabric.com/blogs/crocodilus-mobile-malware-evolving-fast-going-global)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Crocodilus_2025TripleB64Attach_01787821|[sample] Android_Crocodilus_2025TripleB64Attach_01787821（2025 Android 15 Crocodilus银行木马：字符串反转+三重Base64反射劫持Application.attach解密encroc）]]（`sha256:017878213139` · 本地APK与审计目录已落盘）
- [[[sample] Crocodilus_PlayPlus8Dex6So_c8dcf4ee]] — 2025 年高危新兴银行/钱包木马 **Crocodilus** 实测样本（`untitled.lividly.disobey`，`Play-Plus`），主包极度瘦身仅 35 个随机类与 AES 解密反射器，将真实助记词倒计时钓鱼与银行覆盖逻辑深埋于 **8 段加密 DEX 与 6 个伪装 `.so`**，静态清单仅留零说明全能力无障碍壳。
- [[[sample] Crocodilus_ChromeTwoStageCacheAPK_545fb5d5]] — 2025 年 Pool-02 实测 **Crocodilus** 两阶段释放器（外层 `stinky.massive` → 缓存释放内嵌 `sizing.catsup.thriving` APK，双层均冒充 `Chrome`），内层注册全权无障碍服务与 `StandUpAlias` 休眠别名，以加密 DEX 藏匿助记词倒计时钓鱼页面。
- [[[sample] Crocodilus_PolishIKOLokata_801f9560]] — 2025 年瞄准波兰储户的 **Crocodilus** 样本（随机词包名 `unrelated.hamburger`，桌面冒充波兰主流银行存款产品 `IKO Lokata`），全量无障碍实现与引导界面藏于伪装成 `.dex`/`.so` 的 AES 密文二阶段，清单仅露零描述高权无障碍开关。
