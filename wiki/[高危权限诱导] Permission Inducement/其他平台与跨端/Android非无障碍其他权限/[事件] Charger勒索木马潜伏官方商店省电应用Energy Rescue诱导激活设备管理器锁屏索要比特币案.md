# [事件] Charger勒索木马潜伏官方商店省电应用Energy Rescue诱导激活设备管理器锁屏索要比特币案

* **攻击类型**：Android 移动勒索软件（Ransomware）/ 官方应用商店潜伏诱骗激活设备管理器权限与信息窃取
* **活跃时间与地区**：2017 年 1 月（2017-01-24 Check Point 披露，2017-01-27 Enterprise Times 报道） · 全球（通过 Google Play 商店分发；样本内置地理规避逻辑，若设备本地设置位于乌克兰、俄罗斯或白俄罗斯则不运行恶意逻辑） · 勒索赎金 0.2 枚比特币（BTC，当时约合 180 美元，显著高于此前如 DataLust 约 15 美元的移动勒索软件）；Check Point 研究人员 Oren Koriat 与 Andrey Polkovnichenko 表示截至披露时尚未在指定比特币收款账户观测到赎金支付记录；事件因一名 Check Point 员工下载安装 `Energy Rescue` 而被发现，随后 Google 已将该应用从 Google Play 商店下架。
* **涉事软件与样本**：伪装应用 `Energy Rescue`（Google Play 商店电池续航优化工具）；恶意家族 `Charger`；涉事权限：Android 设备管理器权限（Admin permissions）、通讯录读取权限、短信（SMS）读取权限；原文未披露具体应用包名、签名证书、比特币钱包地址及样本 SHA-256/MD5 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店伪装上架与电池优化引流

* **行为序列与强迫交互**：
  1. 攻击者将 `Charger` 勒索木马隐藏于一款名为 `Energy Rescue` 的 Android 实用工具中并上架至 Google Play 官方应用商店，利用大量智能手机用户对电池续航下降的普遍焦虑吸引下载（据报道此次攻击利用了一项 0-day 漏洞以绕过 Google Play 安全审查）。
  2. 一名 Check Point 员工在内的受害者在 Google Play 商店浏览并下载安装了 `Energy Rescue`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Energy Rescue` 向用户宣称能够延长设备电池续航时间，并声称其原理是扫描虚弱的电池单元并尝试修复还原（"The app tells users it will make their battery work longer. It claims to do this by scanning for weak battery cells and trying to restore them."）。

#### 阶段 2：端内诱导激活设备管理器与敏感权限

* **行为序列与强迫交互**：
  1. 应用安装并启动后，利用系统工具类软件普遍申请高权限导致的用户麻痹习惯，在端内向用户请求设备管理员（Admin）权限。
  2. 同时在应用条款及权限请求中涵盖通讯录与短信访问权限；受害者未仔细阅读权限说明便盲目点击同意并授予相关高危权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗逐字文案，仅指出其以电池实用工具名义请求系统管理员（Admin）权限。

#### 阶段 3：地理规避校验与联系人、短信窃取

* **行为序列与强迫交互**：
  1. 木马在获取权限后首先检查设备本地国家/地区设置；若设备位于乌克兰（Ukraine）、俄罗斯（Russia）或白俄罗斯（Belarus），则终止执行恶意逻辑，以规避当地执法追诉或跨国引渡。
  2. 在非规避地区的受感染设备上，`Charger` 立即窃取设备通讯录联系人列表（疑似用于后续向熟人社交链发送推荐安装诱导以开展钓鱼扩散）以及短信（SMS）消息记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全屏锁机与限期售卖隐私的比特币勒索

* **行为序列与强迫交互**：
  1. `Charger` 利用获得的管理员权限锁定受害者设备，并在锁屏界面弹出勒索通告，要求向指定比特币账户支付 `0.2 BTC`（约合 180 美元）作为解锁赎金。
  2. 勒索页设定了紧迫的倒计时最后通牒，威胁每隔 30 分钟便在黑市出售受害者 10% 的个人隐私数据，迫使受害者尽快筹集或通过受感染手机直接购买比特币（此举亦使攻击者有机会进一步窃取受害者在移动端购币时的支付信息）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 锁屏勒索界面要求受害者支付 `0.2 BTC` 以解锁设备，并向用户发出最后通牒：每过 30 分钟，其 10% 的个人数据将被在黑市出售（"Every 30 minutes 10% of their personal data will be sold on the black market."）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Charger Malware in Energy Rescue on Google Play Demands 0.2 BTC to Unlock Device](https://www.enterprisetimes.co.uk/2017/01/27/charger-demands-0-2-btc-unlock-device)
