# [事件] Nexus MaaS 仿冒 YouTube Vanced 与 450 家金融覆盖层及钱包助记词木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2023–2024 · 美国、荷兰、土耳其、西班牙、意大利等全球多国（严格排除俄/乌/白俄等 11 国）
* **涉事软件与样本**：`Nexus`（3,000 美元/月 MaaS 租售，伪装 `Youtube Vanced` `com.toss.soda` `3dcd8e0cf7403ede8d56df9d53df26266176c3c9255a5979da08f5e8bb60ee3f`，钓鱼域 `youtubeadvanced.net`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 搭建高仿第三方去广告视频工具站（`youtubeadvanced.net`）诱导侧载安装 `Youtube Vanced`；冷启动调用 `preloadCheck()` 检查国家代码及是否安装 Sberbank，命中排除国立即退出。 | **【第三方热门破解工具仿冒站】**<br>（一手报告未披露面向受害者的逐字弹窗原话） |
| **2. 诱导进入/下载** | 一次性向用户索取 50 项权限（滥用其中 14 项高危权限，含悬浮窗、未知来源安装、解锁锁屏 `DISABLE_KEYGUARD`、短信及无障碍服务），并后台异步轮询 C2 自动热更新。 | — |
| **3. 端内强迫交互** | 从 C2 下发 **450 家**银行与加密交易所 HTML 钓鱼模板，监测前台包名瞬间覆盖伪造登录框；同步响应 `get2fa`/`start2faactivator` 指令通过无障碍读取 Google Authenticator 验证码、静默拦截删除短信 OTP，并窃取 Trust/Exodus 钱包助记词与浏览器 Cookie。 | — |
| **4. 盗刷/收割** | 利用完整账密、2FA 动态码与助记词清空受害者银行卡与链上钱包资产。 | — |

### 汇聚信源与样本
* [Cleafy Labs: Nexus — A New Android Botnet Derived from SOVA](https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet)
* [Cyble: Nexus — The Latest Android Banking Trojan with SOVA Connections](https://cyble.com/blog/nexus-the-latest-android-banking-trojan-with-sova-connections/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Nexus_com.help.marine_376d13af.md`](./samples/%5Bsample%5D%20Nexus_com.help.marine_376d13af.md) — SOVA 同源分支加壳实证（与 `724a5617` 共享 `com.tapston.burgerking` 骨架、双离线 HTML 与 `npci_otp_rules.json`，以 `Android Debug` 证书与 `dynamic_dex_loader` 将明文 DEX API 从 15 项压至 2 项并附加 `GBWhatsApp` 诱饵）
